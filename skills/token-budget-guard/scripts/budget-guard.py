#!/usr/bin/env python3
"""Token/Request Budget Guard — guarda do orçamento diário de requisições
de um modelo LLM gratuito (teto configurável; padrão 1.000 req/dia UTC).

Conta as requisições do dia UTC corrente somando `api_calls=` das linhas
`response ready` do log do gateway do seu agente (padrao: o formato do
log de gateway de um agente; adapte com --line-pattern se o seu log for diferente),
persiste o contador num JSON de estado e alerta (via comando de alerta
configuravel, ex.: ops_feed.py) ao cruzar 50/80/95/100% do teto.

Regra de ouro: ao bater no teto, parar e esperar o reset (00:00 UTC).
NUNCA trocar por modelo pago, NUNCA recarregar.

Uso:
    budget-guard.py check [--dry-run]   # conta, atualiza estado, alerta
    budget-guard.py status              # mostra o último estado guardado
    budget-guard.py note --skill N --calls K   # anota gasto no ledger manual

Opcoes globais: --cap N (teto diario; padrao 1000), --model NOME,
--reset-label TEXTO (ex.: "21:00 BRT"), --log, --state, --ops-feed,
--assignee, --line-pattern. Tambem le as variaveis BUDGET_GUARD_CAP,
BUDGET_GUARD_MODEL, BUDGET_GUARD_RESET_LABEL, BUDGET_GUARD_LOG,
BUDGET_GUARD_STATE, BUDGET_GUARD_OPS_FEED, BUDGET_GUARD_ASSIGNEE.

Códigos de saída do `check`: 0 = dentro do orçamento; 2 = STOP (teto
atingido); 3 = erro (log ausente/ilegível).

Só biblioteca padrão. Sem credenciais, sem rede, sem chamadas ao provedor.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

# Teto e limiares: configuraveis por --cap ou BUDGET_GUARD_CAP.
# Padrao: 1.000 req/dia (teto de uma conta gratuita tipica). Os limiares
# sao porcentagens do teto: 50% aviso, 80% alerta, 95% critico, 30% por skill.
DEFAULT_CAP = int(os.environ.get("BUDGET_GUARD_CAP", "1000"))
MODEL_NAME = os.environ.get("BUDGET_GUARD_MODEL", "seu modelo")
RESET_LABEL = os.environ.get("BUDGET_GUARD_RESET_LABEL", "00:00 UTC")
ASSIGNEE = os.environ.get("BUDGET_GUARD_ASSIGNEE", "agente")

HOME = os.environ.get("HOME", "/home/usuario")
DEFAULT_LOG = os.environ.get(
    "BUDGET_GUARD_LOG", os.path.join(HOME, "budget-guard", "gateway.log"))
DEFAULT_STATE = os.environ.get(
    "BUDGET_GUARD_STATE",
    os.path.join(HOME, "budget-guard", "budget-state.json"))
DEFAULT_OPS_FEED = os.environ.get(
    "BUDGET_GUARD_OPS_FEED",
    os.path.join(HOME, "budget-guard", "ops_feed.py"))

DEFAULT_LINE_RE = r"^(\d{4}-\d{2}-\d{2}) .*response ready:.*api_calls=(\d+)"
LINE_RE = re.compile(DEFAULT_LINE_RE)


def thresholds(cap):
    """Limiares derivados do teto: (aviso 50%, alerta 80%, critico 95%, por skill 30%)."""
    return (cap // 2, cap * 80 // 100, cap * 95 // 100, cap * 30 // 100)


def utc_today():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def next_reset_label(today_utc, reset_label):
    """Próximo reset: 00:00 UTC do dia seguinte (rótulo local configurável)."""
    return "%s (00:00 UTC %s)" % (reset_label, _next_day(today_utc))


def _next_day(date_str):
    y, m, d = (int(p) for p in date_str.split("-"))
    from datetime import date, timedelta
    return (date(y, m, d) + timedelta(days=1)).isoformat()


def count_day(log_path, day, line_re=None):
    """Soma api_calls= das linhas `response ready` do dia UTC dado.

    `line_re` é o padrão compilado (grupo 1 = data AAAA-MM-DD, grupo 2 =
    nº de chamadas). Padrão: o formato de exemplo (uma linha por turno, com data e api_calls).
    Retorna (total_api_calls, turnos). Levanta FileNotFoundError / OSError
    se o log não existir ou não puder ser lido.
    """
    total = 0
    turns = 0
    pattern = line_re or LINE_RE
    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            m = pattern.match(line)
            if m and m.group(1) == day:
                total += int(m.group(2))
                turns += 1
    return total, turns


def load_state(state_path, day, cap, alert_80, reset_label):
    """Lê o estado; se for de outro dia (ou inexistente/corrompido), zera."""
    fresh = {
        "date_utc": day,
        "api_calls_total": 0,
        "turns": 0,
        "cap": cap,
        "alert_80": alert_80,
        "pct_used": 0.0,
        "remaining": cap,
        "reset_label": reset_label,
        "alerts_sent": {"50": False, "80": False, "95": False, "100": False},
        "per_skill": {},
        "last_check_utc": None,
    }
    try:
        with open(state_path, "r", encoding="utf-8") as f:
            st = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return fresh
    if not isinstance(st, dict) or st.get("date_utc") != day:
        # Dia novo (ou estado inválido): preserva só o ledger do dia anterior
        # zerado — o gasto por skill também é diário.
        fresh["per_skill"] = {}
        return fresh
    st.setdefault("alerts_sent", {"50": False, "80": False, "95": False, "100": False})
    st.setdefault("per_skill", {})
    return st


def save_state(state_path, state):
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    tmp = state_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, state_path)


def emit_feed_alert(ops_feed, level, used, pct, remaining, dry_run,
                    cap, model, reset_label, assignee):
    """Emite o alerta no feed existente via comando de alerta (ops_feed.py).

    80% -> evento `waiting` (só feed/status, sem push ao canal de alerta).
    95%/100% -> evento `blocked` (feed + push ao canal de alerta).
    Retorna True se o alerta foi emitido (ou seria, em dry-run).
    Se o comando de alerta não existir/falhar, não quebra o check: imprime o
    comando que deveria ter rodado e retorna False.
    """
    if level == "80":
        title = "Alerta: orçamento %s em 80%%" % model
        status = "waiting"
        message = (
            "Orçamento diário do %s em %d%% (%d de %d requisições, "
            "restam %d). Reset às %s. Segurar tarefas pesadas."
            % (model, pct, used, cap, remaining, reset_label)
        )
    elif level == "95":
        title = "Crítico: orçamento %s em 95%%" % model
        status = "blocked"
        message = (
            "Orçamento diário do %s em %d%% (%d de %d requisições, "
            "restam %d). Reset às %s. Só gasto essencial até o reset."
            % (model, pct, used, cap, remaining, reset_label)
        )
    else:  # "100"
        title = "TETO ATINGIDO: orçamento %s em 100%%" % model
        status = "blocked"
        message = (
            "Teto diário do %s atingido (%d de %d requisições). "
            "PARAR todo gasto e esperar o reset às %s. "
            "Nunca usar modelo pago."
            % (model, cap, cap, reset_label)
        )
    # O `create` gera o id e o imprime na stdout; o `event` usa esse id.
    create_cmd = [ops_feed, "create", "--title", title, "--assignee", assignee,
                  "--objective", message]
    event_cmd = [ops_feed, "event", "--id", "<id-gerado-pelo-create>",
                 "--status", status, "--message", message]
    if dry_run:
        print("[dry-run] alertaria %s%% via: %s ; %s"
              % (level, " ".join(create_cmd), " ".join(event_cmd)))
        return True
    if not os.path.isfile(ops_feed):
        print("AVISO: ops_feed.py não encontrado em %s — alerta %s%% NÃO "
              "emitido. Comando que deveria rodar: %s ; %s"
              % (ops_feed, level, " ".join(create_cmd), " ".join(event_cmd)))
        return False
    try:
        r1 = subprocess.run(create_cmd, capture_output=True, text=True, timeout=60)
        if r1.returncode != 0:
            print("AVISO: ops_feed.py create falhou no alerta %s%% (%d): %s"
                  % (level, r1.returncode, (r1.stderr or "").strip()))
            return False
        task_id = (r1.stdout or "").strip().splitlines()[0].strip()
        event_cmd = [ops_feed, "event", "--id", task_id, "--status", status,
                     "--message", message]
        r2 = subprocess.run(event_cmd, capture_output=True, text=True, timeout=60)
        if r2.returncode == 0:
            print("ALERTA %s%% emitido no feed (ops_feed.py, tarefa %s, status=%s)."
                  % (level, task_id, status))
            return True
        print("AVISO: ops_feed.py event falhou no alerta %s%% (%d): %s"
              % (level, r2.returncode, (r2.stderr or "").strip()))
        return False
    except (OSError, subprocess.SubprocessError) as e:
        print("AVISO: falha ao chamar ops_feed.py para o alerta %s%%: %s" % (level, e))
        return False


def cmd_check(args):
    day = utc_today()
    cap = args.cap
    warn_50, alert_80, critical_95, per_skill_cap = thresholds(cap)
    try:
        line_re = (re.compile(args.line_pattern) if args.line_pattern
                   else None)
    except re.error as e:
        print("ERRO: --line-pattern inválido: %s" % e)
        return 3
    try:
        total, turns = count_day(args.log, day, line_re)
    except FileNotFoundError:
        print("ERRO: log do gateway não encontrado em %s — sem log, sem "
              "contagem. Não assumir número nenhum." % args.log)
        return 3
    except OSError as e:
        print("ERRO: não consegui ler %s: %s" % (args.log, e))
        return 3

    pct = round(total * 100.0 / cap, 1) if cap else 0.0
    remaining = max(0, cap - total)
    state = load_state(args.state, day, cap, alert_80, args.reset_label)
    state.update({
        "date_utc": day,
        "api_calls_total": total,
        "turns": turns,
        "cap": cap,
        "alert_80": alert_80,
        "pct_used": pct,
        "remaining": remaining,
        "reset_label": args.reset_label,
        "last_check_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    })

    # Limiares cruzados, cada um no máximo 1x/dia (flag no estado).
    crossed = []
    if total >= warn_50 and not state["alerts_sent"].get("50"):
        state["alerts_sent"]["50"] = True
        crossed.append("50")
    if total >= alert_80 and not state["alerts_sent"].get("80"):
        state["alerts_sent"]["80"] = True
        crossed.append("80")
    if total >= critical_95 and not state["alerts_sent"].get("95"):
        state["alerts_sent"]["95"] = True
        crossed.append("95")
    if total >= cap and not state["alerts_sent"].get("100"):
        state["alerts_sent"]["100"] = True
        crossed.append("100")

    print("USED=%d TURNS=%d PCT=%.1f%% REMAINING=%d RESET=%s"
          % (total, turns, pct, remaining,
             next_reset_label(day, args.reset_label)))

    for level in crossed:
        if level == "50":
            print("AVISO 50%% atingido (%d req) — registrado, sem alerta." % total)
            continue
        emit_feed_alert(args.ops_feed, level, total, pct, remaining,
                        args.dry_run, cap, args.model, args.reset_label,
                        args.assignee)

    # Aviso do teto por skill (ledger manual).
    over = {s: v for s, v in state.get("per_skill", {}).items()
            if isinstance(v, dict) and v.get("calls", 0) > per_skill_cap}
    for skill, v in over.items():
        print("AVISO: skill '%s' com %d req no ledger (teto por skill: %d/dia) "
              "— pausar essa skill até o reset." % (skill, v["calls"], per_skill_cap))

    if not args.dry_run:
        try:
            save_state(args.state, state)
        except OSError as e:
            print("AVISO: não consegui gravar o estado em %s: %s" % (args.state, e))

    if total >= cap:
        print("STOP — teto diário de %d requisições atingido. Parar todo "
              "gasto e esperar o reset às %s. Nunca usar modelo pago."
              % (cap, args.reset_label))
        return 2
    return 0


def cmd_status(args):
    day = utc_today()
    cap = args.cap
    _w, _a, _c, per_skill_cap = thresholds(cap)
    state = load_state(args.state, day, cap, _a, args.reset_label)
    if state.get("last_check_utc") is None:
        print("Sem estado guardado para hoje (%s). Rode `check` primeiro." % day)
        return 0
    print("Dia UTC %s — USED=%d TURNS=%d PCT=%.1f%% REMAINING=%d RESET=%s "
          "(última checagem %s)"
          % (day, state["api_calls_total"], state["turns"], state["pct_used"],
             state["remaining"], state.get("reset_label", args.reset_label),
             state["last_check_utc"]))
    if state.get("per_skill"):
        for skill, v in sorted(state["per_skill"].items()):
            print("  skill %-20s %d req (teto %d/dia)" % (skill, v.get("calls", 0), per_skill_cap))
    return 0


def cmd_note(args):
    day = utc_today()
    cap = args.cap
    _w, alert_80, _c, per_skill_cap = thresholds(cap)
    state = load_state(args.state, day, cap, alert_80, args.reset_label)
    entry = state["per_skill"].get(args.skill, {"calls": 0, "updated_utc": None})
    entry["calls"] = entry.get("calls", 0) + args.calls
    entry["updated_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    state["per_skill"][args.skill] = entry
    state["last_check_utc"] = entry["updated_utc"]
    if not args.dry_run:
        try:
            save_state(args.state, state)
        except OSError as e:
            print("ERRO: não consegui gravar o estado em %s: %s" % (args.state, e))
            return 3
    print("Ledger: skill '%s' agora com %d req hoje (teto %d/dia)."
          % (args.skill, entry["calls"], per_skill_cap))
    if entry["calls"] > per_skill_cap:
        print("AVISO: skill '%s' PASSOU do teto por skill (%d/dia) — pausar "
              "essa skill até o reset às %s." % (args.skill, per_skill_cap, args.reset_label))
        return 2
    return 0


def _add_common_options(parser):
    """As mesmas opções globais, aceitas também DEPOIS do subcomando.

    Sem isto, `check --state X` falha (argparse só aceita as opções globais
    antes do subcomando). Com default=SUPPRESS, o valor do subcomando só
    sobrescreve o global quando realmente passado.
    """
    parser.add_argument("--log", default=argparse.SUPPRESS,
                        help="log do gateway")
    parser.add_argument("--state", default=argparse.SUPPRESS,
                        help="budget-state.json")
    parser.add_argument("--ops-feed", default=argparse.SUPPRESS,
                        help="comando de alerta (ops_feed.py)")
    parser.add_argument("--cap", type=int, default=argparse.SUPPRESS,
                        help="teto diário de requisições (padrão: %(default)s)")
    parser.add_argument("--model", default=argparse.SUPPRESS,
                        help="nome do modelo (só para as mensagens)")
    parser.add_argument("--reset-label", default=argparse.SUPPRESS,
                        help="rótulo local do reset (ex.: 21:00 BRT)")
    parser.add_argument("--assignee", default=argparse.SUPPRESS,
                        help="responsável do alerta (padrão: agente)")
    parser.add_argument("--line-pattern", default=argparse.SUPPRESS,
                        help="regex do log (grupo 1 = data, grupo 2 = chamadas)")


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Guarda do orçamento diário de requisições de um modelo "
                    "LLM gratuito (teto configurável; padrão 1000 req/dia UTC).")
    p.add_argument("--log", default=DEFAULT_LOG, help="log do gateway (padrão: %(default)s)")
    p.add_argument("--state", default=DEFAULT_STATE, help="budget-state.json (padrão: %(default)s)")
    p.add_argument("--ops-feed", default=DEFAULT_OPS_FEED, help="comando de alerta (padrão: %(default)s)")
    p.add_argument("--cap", type=int, default=DEFAULT_CAP,
                   help="teto diário de requisições (padrão: %(default)s)")
    p.add_argument("--model", default=MODEL_NAME,
                   help="nome do modelo, só para as mensagens (padrão: %(default)s)")
    p.add_argument("--reset-label", default=RESET_LABEL,
                   help="rótulo local do reset (padrão: %(default)s)")
    p.add_argument("--assignee", default=ASSIGNEE,
                   help="responsável do alerta (padrão: %(default)s)")
    p.add_argument("--line-pattern", default=None,
                   help="regex do log (grupo 1 = data AAAA-MM-DD, grupo 2 = chamadas)")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="conta o dia, atualiza o estado, alerta se preciso")
    c.add_argument("--dry-run", action="store_true", help="não escreve estado nem alerta")
    _add_common_options(c)
    c.set_defaults(fn=cmd_check)
    s = sub.add_parser("status", help="mostra o último estado guardado")
    _add_common_options(s)
    s.set_defaults(fn=cmd_status)
    n = sub.add_parser("note", help="anota gasto de uma skill no ledger manual")
    n.add_argument("--skill", required=True)
    n.add_argument("--calls", required=True, type=int)
    n.add_argument("--dry-run", action="store_true", help="não escreve estado")
    _add_common_options(n)
    n.set_defaults(fn=cmd_note)
    args = p.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
