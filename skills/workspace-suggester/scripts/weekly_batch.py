#!/usr/bin/env python3
"""Monta o lote semanal de sugestões (não interromper na hora).

Uso:
    python3 weekly_batch.py --proposals propostas.json
        --state-dir ~/workspace/workspace-suggester-state [--out lote-semanal.md]

Regras (desenho juntado, 09/12/2026):
- As propostas se juntam e são apresentadas de uma vez, no lote da semana.
- O lote ordena por esforço x ganho (prioridade) e ativa NO MÁXIMO
  1 sugestão por vez. Se já houver 1 ativa, o lote espera.
- A apresentação usa o mecanismo de sugestões do Painel dos Jarvis
  (que já existe) — não cria um canal novo.
- Horário de apresentação: 06:30–21:30. Fora disso, o lote espera
  (o script avisa, não apresenta).

Saída: Markdown do lote (stdout ou --out) + registro da sugestão ativa
em <state-dir>/active.json (só quando ativa uma).
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError):
        return default


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposals", required=True)
    parser.add_argument("--state-dir", required=True)
    parser.add_argument("--out", help="Arquivo de saída (padrão: stdout)")
    parser.add_argument("--now", help="Data/hora ISO de referência (testes); padrão: agora")
    args = parser.parse_args()

    doc = load_json(args.proposals, {})
    if not isinstance(doc, dict) or "proposals" not in doc:
        print("erro: arquivo de propostas inválido", file=sys.stderr)
        return 2
    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now \
        else datetime.now(timezone.utc)
    state = Path(args.state_dir)
    state.mkdir(parents=True, exist_ok=True)

    active = load_json(state / "active.json", {"active": None}).get("active")
    proposals = sorted(doc["proposals"],
                       key=lambda p: (-p.get("priority", 0), -p.get("confidence", 0)))

    lines = [f"# Lote semanal de sugestões — {now.strftime('%d/%m/%Y')}", ""]
    if active:
        lines.append(f"Sugestão ativa aguardando resposta: **{active.get('title')}** "
                     f"(id `{active.get('id')}`).")
        lines.append("O lote espera o feedback dela antes de ativar outra.")
        lines.append("")
    elif not proposals:
        lines.append("Nenhuma proposta com confiança >= 0,6 nesta semana. Nada a apresentar.")
        lines.append("")
    else:
        top = proposals[0]
        # Horário de apresentação 06:30–21:30 (hora local aproximada por UTC-3).
        local_hour = (now.hour - 3) % 24
        if local_hour < 6 or (local_hour == 21 and now.minute > 30) or local_hour >= 22:
            lines.append("Fora do horário de apresentação (06:30–21:30). O lote espera.")
            lines.append("")
        else:
            active_record = {"id": top["id"], "title": top["title"],
                             "template": top["template"],
                             "pattern_key": top.get("pattern_key", ""),
                             "activated_at": now.isoformat()}
            (state / "active.json").write_text(
                json.dumps({"active": active_record}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8")
            action = "Melhorar o espaço existente" if top["type"] == "improve" \
                else "Criar um espaço novo"
            lines.append(f"## Sugestão ativa: {top['title']}")
            lines.append("")
            lines.append(f"- **Ação:** {action}" +
                         (f" — {top['existing_space']}" if top.get("existing_space") else ""))
            lines.append(f"- **Por quê:** {top['why']}")
            lines.append(f"- **Confiança:** {top['confidence']:.2f} | "
                         f"**Prioridade (ganho/esforço):** {top['priority']}")
            lines.append(f"- **Evidência:** {', '.join(top.get('evidence', [])) or '—'}")
            lines.append("- **Responder:** [Aceitar] [Editar] [Adiar 7d] [Dispensar]")
            lines.append("")

    if len(proposals) > 1:
        lines.append("## Na fila (próximas semanas, por prioridade)")
        lines.append("")
        for item in proposals[1:]:
            lines.append(f"- {item['title']} — confiança {item['confidence']:.2f}, "
                         f"prioridade {item['priority']}")
        lines.append("")

    text = "\n".join(lines)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
