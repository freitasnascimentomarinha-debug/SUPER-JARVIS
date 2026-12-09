#!/usr/bin/env python3
"""gate-install.py — portão de instalação de skills (SkillSpector, estático).

Uso: python3 gate-install.py <alvo>
  <alvo>: diretório, SKILL.md, .zip ou URL de repo Git.

Política (a do README do SkillSpector, adaptada a uma política de instalação cautelosa):
  SAFE         -> ALLOW (exit 0): pode instalar.
  CAUTION      -> WARN  (exit 2): só instala com decisão explícita do usuário.
  DO_NOT_INSTALL -> BLOCK (exit 1): não instalar.
  Erro de scan / scan incompleto / JSON inválido -> exit 2 (não liberar no escuro).

Só libera quando: o scan executou, está completo (--fail-on-incomplete),
foi estático (llm_requested == False) e a recomendação é SAFE.
DO_NOT_INSTALL bloqueia mesmo com scan parcial; SAFE exige scan completo.
O binário é resolvido por SKILLSPECTOR_BIN ou pelo venv padrão do Muse
(~/workspace/venvs/skillspector/bin/skillspector).
"""
import json
import os
import subprocess
import sys

BIN = os.environ.get(
    "SKILLSPECTOR_BIN",
    os.path.expanduser("~/workspace/venvs/skillspector/bin/skillspector"),
)
if not os.path.isfile(BIN):
    BIN = os.path.expanduser("~/venvs/skillspector/bin/skillspector")


def die(msg, code=2):
    print(f"GATE: {msg}", file=sys.stderr)
    raise SystemExit(code)


def main():
    if len(sys.argv) != 2:
        die("uso: python3 gate-install.py <alvo>", 2)
    target = sys.argv[1]
    if not os.path.isfile(BIN):
        die(f"skillspector não encontrado em {BIN}; rode scripts/install-skillspector.sh", 2)

    scan = subprocess.run(
        [BIN, "scan", "--no-llm", "--format", "json", "--fail-on-incomplete", "--", target],
        capture_output=True,
        text=True,
    )
    if scan.returncode not in (0, 1):
        die(f"scan falhou (exit {scan.returncode}): {(scan.stderr or '').strip()[:500]}", 2)
    try:
        report = json.loads(scan.stdout)
    except json.JSONDecodeError:
        die("skillspector não retornou um JSON válido", 2)

    if report.get("execution_successful") is not True:
        die("scan não completou a execução", 2)
    if report.get("metadata", {}).get("llm_requested") is not False:
        die("scan não foi estático (llm_requested != False)", 2)

    ra = report.get("risk_assessment", {})
    score, severity, rec = ra.get("score"), ra.get("severity"), ra.get("recommendation")
    issues = report.get("issues", [])
    print(f"GATE: score {score}/100 | severidade {severity} | recomendação {rec} | achados {len(issues)}")
    for i in issues:
        loc = i.get("location", {}) or {}
        print(f"  - {i.get('severity')} {i.get('id')}: {i.get('pattern')} ({loc.get('file')}:{loc.get('start_line')})")

    # DO_NOT_INSTALL bloqueia mesmo com scan parcial: o veredito já é claro.
    if rec == "DO_NOT_INSTALL":
        print("GATE: BLOCK — não instalar.")
        return 1
    # Para liberar (SAFE) o scan precisa estar completo; parcial vira WARN.
    if report.get("analysis_completeness", {}).get("is_complete") is not True:
        print("GATE: WARN — análise incompleta; só instalar com decisão explícita do usuário.")
        return 2
    if rec == "SAFE":
        print("GATE: ALLOW — pode instalar.")
        return 0
    if rec == "CAUTION":
        print("GATE: WARN — só instalar com decisão explícita do usuário.")
        return 2
    die(f"recomendação desconhecida: {rec!r}", 2)


if __name__ == "__main__":
    raise SystemExit(main())
