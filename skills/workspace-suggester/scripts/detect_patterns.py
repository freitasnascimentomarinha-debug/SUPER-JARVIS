#!/usr/bin/env python3
"""Detecta padrões de repetição a partir de sinais JSON (heurísticas, sem LLM).

Uso:
    python3 detect_patterns.py --signals sinais.json [--out padroes.json]
    [--window-days 14] [--seasonal-month 12]

Entrada (sinais JSON):
    {"user_id": "marcus", "window_days": 14,
     "occurrences": [
       {"kind": "topic|service|intent|app", "key": "clima-chuva",
        "provider": "Light",            # só para service
        "keywords": ["chuva", "vai chover"],
        "timestamps": ["2026-12-06T07:05:00-03:00", ...],
        "examples": ["vai chover hoje?"]},
       ...
     ],
     "context": {"city": "Rio de Janeiro", "neighborhood": "Penha"}}

Gatilhos (desenho juntado, 09/12/2026):
    topic   >= 3x em 14 dias
    service >= 2x em 14 dias
    intent  >= 2x em 14 dias
    app     identificado 1x (a camada de apps vale como sinal sozinha)
    seasonal: tópico da lista sazonal no mês certo (janela anual)

Saída: lista de padrões detectados (JSON), cada um com kind, key, provider,
frequency, first, last, examples e seasonal (bool). Nada abaixo do gatilho sai.
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone

# Tópicos que voltam 1x por ano — janela anual, não 14 dias.
SEASONAL_TOPICS = {
    "ipva": 1, "iptu": 2, "matricula": 1, "matricula-escolar": 1,
    "ipva-iptu": 1, "renovacao-cnh": 5, "declaracao-ir": 4,
}

TRIGGERS = {"topic": 3, "service": 2, "intent": 2, "app": 1}


def parse_ts(value):
    """Aceita ISO 8601 com ou sem fuso; sem fuso, assume -03:00."""
    text = value.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone(timedelta(hours=-3)))
    return parsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--signals", required=True, help="JSON de sinais de entrada")
    parser.add_argument("--out", help="Arquivo de saída (padrão: stdout)")
    parser.add_argument("--window-days", type=int, default=14,
                        help="Janela de contagem em dias (padrão: 14)")
    parser.add_argument("--seasonal-month", type=int, default=None,
                        help="Mês (1-12) para avaliar padrões sazonais; padrão: mês atual")
    parser.add_argument("--now", help="Data/hora ISO de referência (testes); padrão: agora")
    args = parser.parse_args()

    try:
        with open(args.signals, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"erro ao ler sinais: {exc}", file=sys.stderr)
        return 2

    now = parse_ts(args.now) if args.now else datetime.now(timezone.utc)
    if now is None:
        print("erro: --now inválido", file=sys.stderr)
        return 2
    window_start = now - timedelta(days=args.window_days)
    seasonal_month = args.seasonal_month or now.month

    patterns = []
    for occ in data.get("occurrences", []):
        kind = occ.get("kind", "topic")
        key = occ.get("key", "")
        if kind not in TRIGGERS or not key:
            continue
        stamps = [parse_ts(t) for t in occ.get("timestamps", [])]
        stamps = [t for t in stamps if t is not None]
        in_window = sorted(t for t in stamps if t >= window_start)
        frequency = len(in_window)
        if frequency < TRIGGERS[kind]:
            continue
        seasonal = key in SEASONAL_TOPICS and seasonal_month == SEASONAL_TOPICS[key]
        patterns.append({
            "kind": kind,
            "key": key,
            "provider": occ.get("provider"),
            "frequency": frequency,
            "first": in_window[0].isoformat(),
            "last": in_window[-1].isoformat(),
            "examples": occ.get("examples", [])[:3],
            "keywords": occ.get("keywords", []),
            "seasonal": seasonal,
        })

    patterns.sort(key=lambda p: (-p["frequency"], p["key"]))
    result = {"user_id": data.get("user_id"), "window_days": args.window_days,
              "generated_at": now.isoformat(), "patterns": patterns}
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
