#!/usr/bin/env python3
"""Pontua padrões detectados e gera propostas de espaço (heurísticas, sem LLM).

Uso:
    python3 score_proposal.py --patterns padroes.json --templates templates/
        --state-dir ~/workspace/workspace-suggester-state [--out propostas.json]

Confiança (desenho juntado, 09/12/2026): base 0,5 ao disparar o gatilho
(0,55 se sazonal); +0,05 por ocorrência acima do mínimo (máx. +0,20);
+0,10 se a última ocorrência foi há <= 3 dias; +0,10 se o padrão nomeia
um provedor concreto; teto 0,95. Só propõe com confiança >= 0,6.

Dedup: lê <state-dir>/spaces.json (espaços que já existem, com tópicos).
Se um espaço já cobre >= 70% dos tópicos do template, a proposta vira
"improve" (melhorar o existente) em vez de "create" (criar novo).

Travas: respeita cooldowns (<state-dir>/cooldowns.json) e o limite de
no máximo 1 sugestão ativa (<state-dir>/active.json). Se já houver 1 ativa,
devolve a lista vazia com o motivo em "blocked".

Priorização esforço x ganho (método do Marcus): prioridade =
ganho_min_mes / max(esforco_min, 1), lida do YAML do template.
Os números dos templates são estimativas iniciais — o feedback calibra.

Saída: {"proposals": [...], "blocked": null | "motivo"} ordenada por prioridade.
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

CONFIDENCE_MIN = 0.6
CONFIDENCE_CAP = 0.95
DEDUP_OVERLAP = 0.70

# Padrão detectado -> template. A camada de apps entra aqui: um app
# identificado já vale como sinal do espaço correspondente.
PATTERN_TO_TEMPLATE = {
    "clima-chuva": "clima-chuva",
    "tempo": "clima-chuva",
    "chuva": "clima-chuva",
    "light": "contas-casa",
    "conta-luz": "contas-casa",
    "aguas-do-rio": "contas-casa",
    "conta-agua": "contas-casa",
    "telefone": "contas-casa",
    "conta-telefone": "contas-casa",
    "financas": "financas",
    "fatura": "financas",
    "transporte": "transporte-rj",
    "supervia": "transporte-rj",
    "metro": "transporte-rj",
    "brt": "transporte-rj",
    "saude": "saude",
    "email": "email-triagem",
    "documentos": "documentos-estudos",
    "boletim": "documentos-estudos",
    "condominio": "rotina-igreja-condominio",
    "igreja": "rotina-igreja-condominio",
    "rotina": "rotina-igreja-condominio",
    "app-tempo": "clima-chuva",
    "app-financas": "financas",
    "app-noticias": "espaco-do-dia",
    "app-contas": "contas-casa",
    "app-transporte": "transporte-rj",
    "app-saude": "saude",
    "ipva": "espaco-do-dia",
    "iptu": "espaco-do-dia",
    "matricula": "espaco-do-dia",
}


def parse_ts(value):
    text = value.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone(timedelta(hours=-3)))
    return parsed


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError):
        return default


def read_template_value(text, key):
    """Lê um valor escalar simples (string/número) de um YAML pequeno, sem PyYAML."""
    for line in text.splitlines():
        if line.startswith(key + ":"):
            value = line.split(":", 1)[1].strip().strip('"').strip("'")
            return value
    return None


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


def confidence(pattern, now):
    minimum = {"topic": 3, "service": 2, "intent": 2, "app": 1}[pattern["kind"]]
    score = 0.55 if pattern.get("seasonal") else 0.50
    score += min(0.20, 0.05 * max(0, pattern["frequency"] - minimum))
    last = parse_ts(pattern["last"])
    if last is not None and (now - last) <= timedelta(days=3):
        score += 0.10
    if pattern.get("provider"):
        score += 0.10
    return round(min(CONFIDENCE_CAP, score), 2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--patterns", required=True)
    parser.add_argument("--templates", required=True)
    parser.add_argument("--state-dir", required=True)
    parser.add_argument("--out", help="Arquivo de saída (padrão: stdout)")
    parser.add_argument("--now", help="Data/hora ISO de referência (testes); padrão: agora")
    args = parser.parse_args()

    patterns_doc = load_json(args.patterns, {})
    if not isinstance(patterns_doc, dict) or "patterns" not in patterns_doc:
        print("erro: arquivo de padrões inválido", file=sys.stderr)
        return 2
    now = parse_ts(args.now) if args.now else datetime.now(timezone.utc)
    if now is None:
        print("erro: --now inválido", file=sys.stderr)
        return 2

    state = Path(args.state_dir)
    spaces = load_json(state / "spaces.json", {"spaces": []}).get("spaces", [])
    cooldowns = load_json(state / "cooldowns.json", {"cooldowns": {}}).get("cooldowns", {})
    active = load_json(state / "active.json", {"active": None}).get("active")

    if active:
        result = {"proposals": [], "blocked": "já existe 1 sugestão ativa aguardando resposta"}
        text = json.dumps(result, ensure_ascii=False, indent=2)
        if args.out:
            Path(args.out).write_text(text + "\n", encoding="utf-8")
        else:
            print(text)
        return 0

    proposals = []
    seen_templates = set()
    for pattern in patterns_doc["patterns"]:
        key = pattern["key"]
        if key in cooldowns:
            until = parse_ts(cooldowns[key])
            if until is not None and until > now:
                continue
        template_id = PATTERN_TO_TEMPLATE.get(key)
        if template_id is None or template_id in seen_templates:
            continue
        template_path = Path(args.templates) / f"{template_id}.yaml"
        if not template_path.exists():
            continue
        template_text = template_path.read_text(encoding="utf-8")
        score = confidence(pattern, now)
        if score < CONFIDENCE_MIN:
            continue
        seen_templates.add(template_id)

        title = read_template_value(template_text, "title") or template_id
        ganho = float(read_template_value(template_text, "ganho_min_mes") or 0)
        esforco = float(read_template_value(template_text, "esforco_min") or 1)
        topics = read_template_topics(template_text)

        # Dedup: espaço existente cobre >= 70% dos tópicos -> melhorar, não criar.
        proposal_type = "create"
        existing = None
        for space in spaces:
            covered = set(topics) & set(space.get("topics", []))
            if topics and len(covered) / len(topics) >= DEDUP_OVERLAP:
                proposal_type = "improve"
                existing = space.get("name")
                break

        proposals.append({
            "id": f"{template_id}-{now.strftime('%Y%m%d')}",
            "template": template_id,
            "type": proposal_type,
            "existing_space": existing,
            "title": title,
            "pattern_key": key,
            "pattern_kind": pattern["kind"],
            "frequency": pattern["frequency"],
            "confidence": score,
            "priority": round(ganho / max(esforco, 1), 2),
            "ganho_min_mes": ganho,
            "esforco_min": esforco,
            "why": (f"Você pediu sobre '{key}' {pattern['frequency']}x nos últimos "
                    f"{patterns_doc.get('window_days', 14)} dias."),
            "evidence": pattern.get("examples", []),
        })

    proposals.sort(key=lambda p: (-p["priority"], -p["confidence"]))
    result = {"proposals": proposals, "blocked": None}
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
