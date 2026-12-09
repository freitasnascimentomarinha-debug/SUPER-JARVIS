#!/usr/bin/env bash
# scan-skill.sh — roda o scan estático do SkillSpector numa skill e mostra o veredito.
# Uso: bash scan-skill.sh <alvo> [diretorio-dos-relatorios]
#   <alvo>: diretório, SKILL.md, .zip ou URL de repo Git.
#   Relatórios: <dir>/scan-<nome>-<data>.json e .md (padrão: ./relatorios-skillspector).
# Sempre usa --no-llm (estático, sem credencial). Exit code = o do skillspector
# (0 = score <= 50; 1 = score > 50; 2 = erro). Requer a ferramenta instalada
# (ver scripts/install-skillspector.sh); o binário pode ser apontado por
# SKILLSPECTOR_BIN.
set -uo pipefail

[ $# -ge 1 ] || { echo "Uso: bash scan-skill.sh <alvo> [diretorio-dos-relatorios]" >&2; exit 2; }
TARGET="$1"
OUTDIR="${2:-./relatorios-skillspector}"
BIN="${SKILLSPECTOR_BIN:-$HOME/workspace/venvs/skillspector/bin/skillspector}"
[ -x "$BIN" ] || BIN="${SKILLSPECTOR_BIN:-$HOME/venvs/skillspector/bin/skillspector}"
[ -x "$BIN" ] || { echo "ERRO: skillspector não encontrado. Rode scripts/install-skillspector.sh primeiro." >&2; exit 2; }

mkdir -p "$OUTDIR"
NAME="$(basename "$TARGET" | tr -c 'A-Za-z0-9._-' '_')"
STAMP="$(date +%Y%m%d-%H%M%S)"
JSON="$OUTDIR/scan-${NAME}-${STAMP}.json"
MD="$OUTDIR/scan-${NAME}-${STAMP}.md"

"$BIN" scan "$TARGET" --no-llm --format json --output "$JSON"
RC=$?
# A v2.13.8 do PyPI não tem a opção --report (só no main do GitHub):
# o relatório Markdown exige um segundo scan com o mesmo alvo.
# (Exit 1 é esperado quando o score > 50 — o relatório ainda é gerado.)
"$BIN" scan "$TARGET" --no-llm --format markdown --output "$MD" >/dev/null 2>&1
[ -f "$MD" ] || echo "aviso: não consegui gerar o relatório Markdown." >&2

python3 - "$JSON" <<'PYEOF'
import json, sys
r = json.load(open(sys.argv[1]))
ra = r.get("risk_assessment", {})
print(f"Skill: {r.get('skill', {}).get('name', '?')}")
print(f"Score: {ra.get('score')}/100 | Severidade: {ra.get('severity')} | Recomendação: {ra.get('recommendation')}")
print(f"Achados: {len(r.get('issues', []))} | Scan completo: {r.get('analysis_completeness', {}).get('is_complete')}")
for i in r.get("issues", []):
    loc = i.get("location", {}) or {}
    print(f"  - {i.get('severity')} {i.get('id')}: {i.get('pattern')} ({loc.get('file')}:{loc.get('start_line')})")
PYEOF
echo "Relatórios: $JSON e $MD"
exit "$RC"
