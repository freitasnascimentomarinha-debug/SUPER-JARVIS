#!/usr/bin/env python3
"""Gera o preview em texto de uma proposta (o que a pessoa vê antes de aceitar).

Uso:
    python3 generate_preview.py --proposal propostas.json --index 0 --templates templates/

A proposta tem sempre: título, porquê, evidência (as perguntas exatas),
preview do espaço (widgets e fontes, lidos do YAML do template) e as ações
[Aceitar] [Editar] [Adiar 7d] [Dispensar]. O formato segue
examples/proposta-exemplo.md — não invente outro.
"""

import argparse
import json
import sys
from pathlib import Path


def load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def template_field(text, key):
    for line in text.splitlines():
        if line.startswith(key + ":"):
            return line.split(":", 1)[1].strip().strip('"').strip("'")
    return ""


def template_widgets(text):
    widgets = []
    current = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- id:"):
            current = {"id": stripped[5:].strip()}
            widgets.append(current)
        elif current is not None and stripped.startswith("type:"):
            current["type"] = stripped[5:].strip()
        elif current is not None and stripped.startswith("source:"):
            current["source"] = stripped[7:].strip().strip('"').strip("'")
        elif current is not None and stripped.startswith("title:"):
            current["title"] = stripped[6:].strip().strip('"')
    return widgets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal", required=True, help="JSON de propostas (score_proposal.py)")
    parser.add_argument("--index", type=int, default=0, help="Índice da proposta (padrão: 0)")
    parser.add_argument("--templates", required=True)
    args = parser.parse_args()

    try:
        doc = load_json(args.proposal)
        proposal = doc["proposals"][args.index]
    except (OSError, json.JSONDecodeError, KeyError, IndexError) as exc:
        print(f"erro ao ler proposta: {exc}", file=sys.stderr)
        return 2

    template_path = Path(args.templates) / f"{proposal['template']}.yaml"
    if not template_path.exists():
        print(f"erro: template não encontrado: {template_path}", file=sys.stderr)
        return 2
    template_text = template_path.read_text(encoding="utf-8")
    title = template_field(template_text, "title") or proposal["title"]
    privacy = template_field(template_text, "privacy_note")

    lines = [f"# {title}", ""]
    action = "Melhorar o espaço existente" if proposal["type"] == "improve" \
        else "Criar um espaço novo"
    lines.append(f"**Ação:** {action}" +
                 (f" — {proposal['existing_space']}" if proposal.get("existing_space") else ""))
    lines.append("")
    lines.append(f"**Por quê:** {proposal['why']}")
    lines.append(f"**Confiança:** {proposal['confidence']:.2f} "
                 f"(mínimo para propor: 0,60) | "
                 f"**Prioridade (ganho/esforço):** {proposal['priority']}")
    lines.append("")
    lines.append("**Evidência (o que você perguntou):**")
    for example in proposal.get("evidence", []):
        lines.append(f"- “{example}”")
    if not proposal.get("evidence"):
        lines.append("- (sem exemplos registrados)")
    lines.append("")
    lines.append("**O espaço teria:**")
    for widget in template_widgets(template_text):
        source = f" — fonte: {widget['source']}" if widget.get("source") else ""
        lines.append(f"- {widget.get('title', widget['id'])} "
                     f"({widget.get('type', '?')}){source}")
    if privacy:
        lines.append("")
        lines.append(f"**Privacidade:** {privacy}")
    lines.append("")
    lines.append("**Responder:** [Aceitar] [Editar] [Adiar 7d] [Dispensar]")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
