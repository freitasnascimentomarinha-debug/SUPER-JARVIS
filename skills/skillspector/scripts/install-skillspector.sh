#!/usr/bin/env bash
# install-skillspector.sh — instala o CLI SkillSpector num venv Python.
# Uso: bash install-skillspector.sh [diretorio-do-venv]
# Padrão do venv: ~/workspace/venvs/skillspector (no agente de vigia: ~/venvs/skillspector).
# Requer Python 3.12 ou 3.13 (o yara-python não tem wheel pré-compilado p/ 3.14/3.15).
# No agente de vigia não há pip nem ensurepip: o script faz o bootstrap com get-pip.py.
# Grátis, sem credencial. Depois de instalar, confira: <venv>/bin/skillspector --version
set -euo pipefail

VENV_DIR="${1:-$HOME/workspace/venvs/skillspector}"
[ -d "$HOME/workspace" ] || VENV_DIR="$HOME/venvs/skillspector"

PY=""
for cand in python3.13 python3.12 python3; do
  if command -v "$cand" >/dev/null 2>&1; then
    ver="$("$cand" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
    case "$ver" in
      3.12|3.13) PY="$cand"; break ;;
      *) echo "aviso: $cand é Python $ver (precisa de 3.12 ou 3.13); tentando o próximo..." ;;
    esac
  fi
done
[ -n "$PY" ] || { echo "ERRO: nenhum Python 3.12/3.13 encontrado." >&2; exit 1; }
echo "Python: $PY ($("$PY" --version))"

if [ ! -d "$VENV_DIR" ]; then
  # --without-pip: o agente de vigia não tem ensurepip (python3-venv ausente) nem
  # sudo para instalar; o pip entra depois via get-pip.py (abaixo).
  "$PY" -m venv --without-pip "$VENV_DIR"
  echo "venv criado em $VENV_DIR"
fi

PIP="$VENV_DIR/bin/pip"
if [ ! -x "$PIP" ]; then
  echo "pip ausente no venv — bootstrap com get-pip.py..."
  curl -sS https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
  "$VENV_DIR/bin/python" /tmp/get-pip.py
  rm -f /tmp/get-pip.py
fi

"$PIP" install -q --upgrade pip
"$PIP" install -q --upgrade skillspector
"$VENV_DIR/bin/skillspector" --version
echo "OK: skillspector instalado em $VENV_DIR (tamanho: $(du -sh "$VENV_DIR" | cut -f1))"
echo "Uso: $VENV_DIR/bin/skillspector scan <alvo> --no-llm --format json --output relatorio.json"
