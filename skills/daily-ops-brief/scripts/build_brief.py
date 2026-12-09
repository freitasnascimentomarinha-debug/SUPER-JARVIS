#!/usr/bin/env python3
"""Montador deterministico do brief diario (Daily Ops Brief).

Le o cofre de notas (somente leitura) e, opcionalmente, JSONs de
e-mail e calendario ja coletados, e escreve brief-diario-AAAA-MM-DD.md
no outbox.

Uso:
  python3 build_brief.py --vault ~/cofre \
      --out ~/outbox --date 2026-12-09 \
      [--email-json /tmp/brief-email.json] \
      [--calendar-json /tmp/brief-calendar.json] \
      [--pending "Casa:~/cofre/casa.md"] \
      [--pending "Trabalho:~/cofre/trabalho.md"] \
      [--bulletin-dir ~/cofre/boletim] \
      [--bulletin-glob "boletim-*.md"] \
      [--state-dir ~/.brief-state] \
      [--utc-offset -3]

Regras:
- stdlib apenas; sem rede; sem credenciais.
- Fonte que falhar vira "FALHOU: <motivo>" na secao Fontes; o brief sai
  parcial, nunca trava.
- Nunca escreve no cofre de notas.
- O boletim vem SO de notas ja arquivadas no cofre (nunca login na fonte).
- As listas de pendencias sao configuraveis (--pending "Rotulo:caminho",
  repetivel); sem --pending, a secao de pendencias fica vazia.
"""
import argparse
import datetime
import fnmatch
import json
import os
import re
import sys

DATE_RE = re.compile(r"(\d{2})/(\d{2})/(\d{4})")
# Verbos que indicam uma pendencia com acao direta do usuario.
ACTION_VERBS = re.compile(
    r"(?i)(enviar|confirmar|contratar|devolver|agendar|ligar|pagar|revisar|responder)\b")


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def latest_bulletin(bulletin_dir, glob):
    """Retorna (arquivo, titulo, bullets) da nota de boletim mais recente,
    ou None. 'Mais recente' = maior data de modificacao do arquivo."""
    if not bulletin_dir or not os.path.isdir(bulletin_dir):
        return None
    best = None
    for name in os.listdir(bulletin_dir):
        if not fnmatch.fnmatch(name, glob):
            continue
        path = os.path.join(bulletin_dir, name)
        if not os.path.isfile(path):
            continue
        try:
            mtime = os.path.getmtime(path)
        except OSError:
            continue
        if best is None or mtime > best[0]:
            best = (mtime, path, name)
    if best is None:
        return None
    _mtime, path, name = best
    try:
        text = read_text(path)
    except OSError as e:
        return ("ERRO", name, str(e))
    title = text.splitlines()[0].lstrip("# ").strip() if text else name
    # Primeiros bullets do corpo (ate 3) como resumo.
    bullets = [l.strip("- ").strip() for l in text.splitlines()
               if l.strip().startswith("- ")][:3]
    return (name, title, bullets)


def recent_notes(vault, ref_date, hours=24):
    """Notas .md do cofre modificadas nas ultimas `hours` horas."""
    cutoff = (ref_date - datetime.timedelta(hours=hours)).timestamp()
    found = []
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(root, fn)
            try:
                if os.path.getmtime(p) >= cutoff:
                    found.append(p)
            except OSError:
                continue
    found.sort(key=lambda p: os.path.getmtime(p), reverse=True)
    return found[:5]


def section_items(path, heading):
    """Extrai bullets da secao `heading` (## ...) de um .md."""
    try:
        text = read_text(path)
    except OSError:
        return None
    lines = text.splitlines()
    in_section = False
    items = []
    for line in lines:
        if line.startswith("## "):
            in_section = line.strip("# ").strip().lower().startswith(
                heading.lower())
            continue
        if in_section:
            if line.startswith("#"):
                break
            s = line.strip()
            if s.startswith("- "):
                items.append(s[2:].strip())
    return items


def upcoming_dates(path, ref_date, days=14):
    """Datas DD/MM/AAAA citadas no arquivo dentro dos proximos `days` dias,
    com a linha de contexto."""
    try:
        text = read_text(path)
    except OSError:
        return []
    out = []
    for line in text.splitlines():
        for m in DATE_RE.finditer(line):
            try:
                d = datetime.date(int(m.group(3)), int(m.group(2)),
                                  int(m.group(1)))
            except ValueError:
                continue
            delta = (d - ref_date.date()).days
            if 0 <= delta <= days:
                out.append((d, line.strip().lstrip("- ").strip()))
    out.sort()
    return out


def load_json_opt(path, label, fontes):
    if not path:
        fontes.append((label, "NAO COLETADO (sem JSON de entrada)"))
        return None
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        fontes.append((label, "OK"))
        return data
    except (OSError, json.JSONDecodeError) as e:
        fontes.append((label, f"FALHOU: {e}"))
        return None


def parse_pending(spec):
    """'Rotulo:caminho' -> (rotulo, caminho). Sem ':', o rotulo e o nome do arquivo."""
    if ":" in spec:
        label, path = spec.split(":", 1)
        return label.strip() or "Pendências", os.path.expanduser(path.strip())
    return os.path.splitext(os.path.basename(spec))[0], os.path.expanduser(spec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", required=True,
                    help="cofre de notas (somente leitura)")
    ap.add_argument("--out", required=True,
                    help="diretório de saída do brief")
    ap.add_argument("--date", required=True,
                    help="AAAA-MM-DD (data do brief)")
    ap.add_argument("--email-json")
    ap.add_argument("--calendar-json")
    ap.add_argument("--pending", action="append", default=[],
                    help='lista de pendências "Rótulo:caminho" (repetível)')
    ap.add_argument("--bulletin-dir",
                    help="pasta com as notas de boletim (opcional)")
    ap.add_argument("--bulletin-glob", default="*.md",
                    help="padrão dos arquivos de boletim (padrão: *.md)")
    ap.add_argument("--state-dir")
    ap.add_argument("--utc-offset", type=int, default=-3,
                    help="offset UTC da hora local (padrão: -3)")
    args = ap.parse_args()

    tz = datetime.timezone(datetime.timedelta(hours=args.utc_offset))
    ref = datetime.datetime.strptime(args.date, "%Y-%m-%d").replace(tzinfo=tz)
    fontes = []
    acoes = []   # (texto, origem)
    lines = []
    lines.append(f"# Brief diário — {args.date}")
    lines.append("")
    lines.append(f"Gerado às 07:00 de {args.date} (skill daily-ops-brief v1).")
    lines.append("")

    # --- Boletim (só via notas já arquivadas; NUNCA login na fonte) ---
    lines.append("## Boletim")
    if not args.bulletin_dir:
        lines.append("- Boletim não configurado (ver --bulletin-dir).")
        fontes.append(("Boletim (via notas de estudo no cofre)",
                       "NAO COLETADO (não configurado)"))
    else:
        bulletin = latest_bulletin(args.bulletin_dir, args.bulletin_glob)
        if bulletin is None:
            lines.append("- Sem nota de boletim arquivada no cofre.")
            fontes.append(("Boletim (via notas de estudo no cofre)",
                           "FALHOU: nenhuma nota no diretório configurado"))
        elif bulletin[0] == "ERRO":
            lines.append(f"- Nota mais recente ({bulletin[1]}) não pôde ser lida.")
            fontes.append(("Boletim (via notas de estudo no cofre)",
                           f"FALHOU: {bulletin[2]}"))
        else:
            _arq, titulo, bullets = bulletin
            lines.append(f"- Última nota de boletim arquivada: **{_arq}** — {titulo}")
            for b in bullets:
                lines.append(f"  - {b[:180]}")
            fontes.append(("Boletim (via notas de estudo no cofre)", "OK"))

    # --- E-mail ---
    lines.append("")
    lines.append("## E-mail")
    emails = load_json_opt(args.email_json, "E-mail (Gmail)", fontes)
    if emails:
        items = emails if isinstance(emails, list) else emails.get("items", [])
        if not items:
            lines.append("- Nenhum e-mail não lido nas últimas 24h.")
        for it in items[:5]:
            if isinstance(it, dict):
                lines.append(f"- **{it.get('from', '?')}** — "
                             f"{it.get('subject', '(sem assunto)')}")
                if it.get("needs_action"):
                    acoes.append((f"Responder e-mail: {it.get('subject', '')} "
                                  f"({it.get('from', '?')})", "E-mail"))
            else:
                lines.append(f"- {it}")
    else:
        lines.append("- E-mail não coletado nesta rodada (ver seção Fontes).")

    # --- Calendário ---
    lines.append("")
    lines.append("## Hoje — compromissos")
    cal = load_json_opt(args.calendar_json, "Calendário (Google Agenda)",
                        fontes)
    if cal:
        items = cal if isinstance(cal, list) else cal.get("events", [])
        if not items:
            lines.append("- Nenhum compromisso hoje.")
        for ev in items[:8]:
            if isinstance(ev, dict):
                lines.append(f"- {ev.get('time', '')} — {ev.get('title', '')}"
                             f"{(' (' + ev.get('where', '') + ')') if ev.get('where') else ''}")
            else:
                lines.append(f"- {ev}")
    else:
        lines.append("- Agenda não coletada nesta rodada (ver seção Fontes).")

    # --- Notas recentes do cofre ---
    lines.append("")
    lines.append("## Notas recentes")
    try:
        rec = recent_notes(args.vault, ref)
        if rec:
            for p in rec:
                rel = os.path.relpath(p, args.vault)
                try:
                    first = read_text(p).splitlines()
                    head = next((l.lstrip("# ").strip() for l in first
                                 if l.strip()), rel)
                except OSError:
                    head = rel
                lines.append(f"- {rel} — {head[:120]}")
            fontes.append(("Notas recentes (só leitura)", "OK"))
        else:
            lines.append("- Nenhuma nota modificada nas últimas 24h.")
            fontes.append(("Notas recentes (só leitura)", "OK"))
    except OSError as e:
        lines.append("- Não foi possível listar as notas recentes.")
        fontes.append(("Notas recentes (só leitura)", f"FALHOU: {e}"))

    # --- Pendências (listas configuráveis) ---
    lines.append("")
    lines.append("## Pendências em aberto")
    if not args.pending:
        lines.append("- Nenhuma lista de pendências configurada (ver --pending).")
        fontes.append(("Pendências", "NAO COLETADO (não configurado)"))
    else:
        pend_ok = False
        for spec in args.pending:
            nome, path = parse_pending(spec)
            items = section_items(path, "Pendências")
            if items is None:
                lines.append(f"- {nome}: lista não encontrada no cofre.")
                fontes.append((f"Pendências ({nome})",
                               "FALHOU: arquivo ausente no cofre"))
                continue
            pend_ok = True
            fontes.append((f"Pendências ({nome})", "OK"))
            for it in items[:8]:
                lines.append(f"- [{nome}] {it[:200]}")
                # Pendencia com verbo de acao direto vira acao do usuario.
                if ACTION_VERBS.match(it.strip()):
                    acoes.append((it[:160], nome))
            # Datas próximas citadas na lista
            for d, ctx in upcoming_dates(path, ref)[:4]:
                wd = d.strftime("%d/%m")
                lines.append(f"- [{nome}] {wd}: {ctx[:160]}")
                if (d - ref.date()).days <= 7:
                    acoes.append((f"{wd}: {ctx[:120]}", nome))
        if not pend_ok:
            lines.append("- Nenhuma pendência carregada (ver seção Fontes).")

    # --- Precisa da sua ação (inserir após o cabeçalho) ---
    # Itens com data (proximos 7 dias) tem prioridade sobre pendencias
    # genericas; o limite de 5 corta o resto.
    acoes.sort(key=lambda a: 0 if re.match(r"\d{2}/\d{2}:", a[0]) else 1)
    acao_block = ["", "## Precisa da sua ação"]
    if acoes:
        for texto, _orig in acoes[:5]:
            acao_block.append(f"- ⚠️ {texto[:200]}")
    else:
        acao_block.append("- Nada urgente hoje.")
    # Inserir logo após o cabeçalho (índice 3 = linha em branco após
    # "Gerado às...").
    lines[3:3] = acao_block

    # --- Fontes ---
    lines.append("")
    lines.append("## Fontes")
    for nome, status in fontes:
        lines.append(f"- {nome}: {status}")

    os.makedirs(args.out, exist_ok=True)
    out_path = os.path.join(args.out, f"brief-diario-{args.date}.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    if args.state_dir:
        os.makedirs(args.state_dir, exist_ok=True)
        state = {"last_brief": args.date,
                 "fontes": dict(fontes)}
        with open(os.path.join(args.state_dir, "last-brief.json"),
                  "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)

    print(f"OK: {out_path} ({len(lines)} linhas)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
