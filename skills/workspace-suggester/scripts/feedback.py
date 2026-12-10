#!/usr/bin/env python3
"""Registra o feedback da pessoa sobre uma proposta (o que faz a skill aprender).

Uso:
    python3 feedback.py aceitar|editar|adiar|dispensar|ignorar --proposal-id <id>
        --state-dir ~/workspace/workspace-suggester-state [--days N] [--note "texto"]

Sem --template/--pattern-key, resolve sozinho a partir da proposta ativa
(active.json) — o aceite alimenta o dedup mesmo quando o agente não passa
os flags (correção 10/12/2026: antes o aceite sem --template não entrava
em spaces.json e o aprendizado se perdia).

Efeitos (desenho juntado, 09/12/2026):
- aceitar:   a proposta sai de ativa; o template entra na lista de espaços
              existentes (dedup futuro); a aceitação reforça o padrão.
- editar:    o ajuste vira "memória de correção" (preferences.json) e a
              proposta volta para a fila para ser regenerada.
- adiar:     reagenda com cooldown (padrão: 7 dias) para o padrão da proposta.
- dispensar: marca o padrão como ruído ignorado; baixa a confiança de
              padrões parecidos; 3 dispensas do mesmo padrão = pausa de 30 dias.
- ignorar:   sem resposta em 48h — ruído fraco, sem penalidade forte
              (só registra; o cooldown curto de 7 dias se aplica).

Estado (tudo local, em <state-dir>):
- feedback.json   — histórico de feedback por proposta
- cooldowns.json  — {chave-do-padrão: ISO-8601 até quando pausado}
- active.json     — sugestão ativa (limpa ao aceitar/dispensar)
- spaces.json     — espaços existentes (aceitar adiciona o template)
- preferences.json — memória de correção (edições)
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DISMISS_PAUSE_DAYS = 30
DISMISS_LIMIT = 3


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError):
        return default


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def read_template_topics(text):
    topics = []
    in_topics = False
    for line in text.splitlines():
        if line.startswith("topics:"):
            in_topics = True
            continue
        if in_topics:
            stripped = line.strip()
            if stripped.startswith("- "):
                topics.append(stripped[2:].strip().strip('"').strip("'"))
            elif stripped and not stripped.startswith("#"):
                break
    return topics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["aceitar", "editar", "adiar", "dispensar", "ignorar"])
    parser.add_argument("--proposal-id", required=True)
    parser.add_argument("--state-dir", required=True)
    parser.add_argument("--days", type=int, default=7, help="Dias de cooldown p/ adiar (padrão: 7)")
    parser.add_argument("--note", default="", help="Nota da edição (só p/ editar)")
    parser.add_argument("--pattern-key", default="", help="Chave do padrão (p/ adiar/dispensar)")
    parser.add_argument("--template", default="", help="Template aceito (p/ aceitar)")
    parser.add_argument("--templates", default="",
                        help="Pasta de templates (p/ aceitar: lê os tópicos do template)")
    parser.add_argument("--now", help="Data/hora ISO de referência (testes); padrão: agora")
    args = parser.parse_args()

    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now \
        else datetime.now(timezone.utc)
    state = Path(args.state_dir)
    state.mkdir(parents=True, exist_ok=True)

    feedback = load_json(state / "feedback.json", {"feedback": []})
    cooldowns = load_json(state / "cooldowns.json", {"cooldowns": {}})["cooldowns"]
    active = load_json(state / "active.json", {"active": None})
    spaces = load_json(state / "spaces.json", {"spaces": []})
    preferences = load_json(state / "preferences.json", {"corrections": []})

    # Auto-resolução a partir da proposta ativa: o agente nem sempre passa
    # --template/--pattern-key, e sem eles o aceite não alimentava o dedup
    # (spaces.json) nem os cooldowns. A ativa guarda template e pattern_key.
    current_active = load_json(state / "active.json", {"active": None}).get("active") or {}
    template = args.template or current_active.get("template", "")
    key = args.pattern_key or current_active.get("pattern_key", "")
    templates_dir = (Path(args.templates) if args.templates else
                     Path(__file__).resolve().parent.parent / "templates")

    record = {"proposal_id": args.proposal_id, "action": args.action,
              "at": now.isoformat(), "note": args.note,
              "pattern_key": key, "template": template}
    feedback["feedback"].append(record)
    save_json(state / "feedback.json", feedback)
    if args.action == "aceitar":
        active = {"active": None}
        save_json(state / "active.json", active)
        if template and not any(s.get("template") == template
                                for s in spaces["spaces"]):
            topics = []
            template_path = templates_dir / f"{template}.yaml"
            if template_path.exists():
                topics = read_template_topics(
                    template_path.read_text(encoding="utf-8"))
            spaces["spaces"].append({"template": template,
                                     "name": template, "topics": topics})
            save_json(state / "spaces.json", spaces)
        print(f"aceito: {args.proposal_id} — espaço entra na lista de existentes.")
    elif args.action == "editar":
        if args.note:
            preferences["corrections"].append({"proposal_id": args.proposal_id,
                                              "note": args.note, "at": now.isoformat()})
            save_json(state / "preferences.json", preferences)
        print(f"editado: {args.proposal_id} — ajuste registrado como memória de correção.")
    elif args.action == "adiar":
        if key:
            until = now + timedelta(days=args.days)
            cooldowns[key] = until.isoformat()
            save_json(state / "cooldowns.json", {"cooldowns": cooldowns})
        print(f"adiado: {args.proposal_id} — volta em {args.days} dias.")
    elif args.action == "dispensar":
        active = {"active": None}
        save_json(state / "active.json", active)
        dismissals = [f for f in feedback["feedback"]
                      if f["action"] == "dispensar"
                      and f.get("pattern_key") == key] if key else []
        if key:
            if len(dismissals) >= DISMISS_LIMIT:
                until = now + timedelta(days=DISMISS_PAUSE_DAYS)
                cooldowns[key] = until.isoformat()
                save_json(state / "cooldowns.json", {"cooldowns": cooldowns})
                print(f"dispensado: {args.proposal_id} — 3ª dispensa: pausa de 30 dias p/ '{key}'.")
            else:
                print(f"dispensado: {args.proposal_id} — padrão marcado como ruído "
                      f"({len(dismissals)}/3).")
        else:
            print(f"dispensado: {args.proposal_id}.")
    elif args.action == "ignorar":
        if key:
            until = now + timedelta(days=7)
            cooldowns[key] = until.isoformat()
            save_json(state / "cooldowns.json", {"cooldowns": cooldowns})
        print(f"ignorado (48h sem resposta): {args.proposal_id} — ruído fraco, pausa de 7 dias.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
