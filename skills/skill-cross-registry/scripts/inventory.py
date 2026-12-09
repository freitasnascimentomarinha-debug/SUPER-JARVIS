#!/usr/bin/env python3
"""Cross-Registry inventory — conta skills ao vivo, cruza nomes, amostra md5
das duplicatas homonimas e testa os casos do usuario (arquivo de casos).

Uso:
  python3 inventory.py [--muse-list F] [--claude-list F] [--remote-list F]
    [--antigravity-list F] [--fetch-remote] [--cases CASOS.json]
    [--out RELATORIO.md]

Sem --*-list, Muse e Claude sao listados dos diretorios locais desta VM
(~/workspace/custom-skills e ~/.claude/skills). A lista do agente remoto
vem de arquivo (--remote-list) ou de SSH na hora (--fetch-remote; configure
CROSS_REGISTRY_SSH_HOST, CROSS_REGISTRY_SSH_KEY e CROSS_REGISTRY_SSH_PROXY).
Antigravity so entra com arquivo manual (--antigravity-list); sem ele, fica
como nao contabilizado no relatorio. Os casos do usuario vem de
--cases (padrao: references/user-cases.json). Stdlib only.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# SSH para o agente remoto (configure com variaveis de ambiente; sem elas,
# --fetch-remote nao funciona e a lista remota deve vir por arquivo).
SSH_HOST = os.environ.get("CROSS_REGISTRY_SSH_HOST", "")
SSH_KEY = os.environ.get("CROSS_REGISTRY_SSH_KEY", "")
SSH_PROXY = os.environ.get("CROSS_REGISTRY_SSH_PROXY", "")
REMOTE_SKILLS_DIR = os.environ.get("CROSS_REGISTRY_REMOTE_SKILLS_DIR", "~/skills")


def ssh_base():
    cmd = ["ssh", "-o", "ConnectTimeout=20",
           "-o", "StrictHostKeyChecking=accept-new"]
    if SSH_PROXY:
        cmd += ["-o", "ProxyCommand=" + SSH_PROXY]
    if SSH_KEY:
        cmd += ["-i", SSH_KEY]
    cmd.append(SSH_HOST)
    return cmd

# Casos do usuario: lidos de um JSON (--cases; padrao references/user-cases.json).
# Formato: [{"area": "...", "caso": "...", "keywords": ["..."],
#            "parcial": "nota opcional quando ha cobertura generica parcial"}]
# "keywords" sao substrings testados contra o nome da skill (minusculo).
DEFAULT_CASES = Path(__file__).resolve().parent.parent / "references" / "user-cases.json"


def load_cases(path):
    """Devolve (cases, partial, erro). cases = [(area, caso, keywords)]."""
    try:
        data = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [], {}, f"nao consegui ler os casos em {path}: {e}"
    cases, partial = [], {}
    for item in data if isinstance(data, list) else data.get("cases", []):
        area = item.get("area", "?")
        caso = item.get("caso", "?")
        kws = [str(k).lower() for k in item.get("keywords", [])]
        cases.append((area, caso, kws))
        if item.get("parcial"):
            partial[caso] = item["parcial"]
    return cases, partial, None


def list_local(skills_dir):
    d = Path(skills_dir).expanduser()
    if not d.is_dir():
        return [], f"diretorio inexistente: {d}"
    names = sorted(p.parent.name for p in d.glob("*/SKILL.md"))
    return names, None


def read_list(path):
    p = Path(path).expanduser()
    if not p.is_file():
        return [], f"arquivo inexistente: {p}"
    return sorted({ln.strip() for ln in p.read_text().splitlines() if ln.strip()}), None


def fetch_remote_list():
    if not SSH_HOST:
        return [], ("SSH nao configurado: defina CROSS_REGISTRY_SSH_HOST "
                    "(e CROSS_REGISTRY_SSH_KEY) ou passe --remote-list")
    cmd = ssh_base() + ["find %s -name SKILL.md | "
                      "sed \"s|$HOME/%s/||;s|/SKILL.md||\" | sort"
                      % (REMOTE_SKILLS_DIR, REMOTE_SKILLS_DIR.lstrip("~/"))]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return [], f"SSH falhou (rc={r.returncode}): {r.stderr.strip()[:200]}"
    return sorted({ln.strip() for ln in r.stdout.splitlines() if ln.strip()}), None


def md5_file(path):
    try:
        return hashlib.md5(Path(path).read_bytes()).hexdigest()
    except OSError:
        return None


def remote_md5(name):
    if not SSH_HOST:
        return None
    cmd = ssh_base() + [f"md5sum {REMOTE_SKILLS_DIR}/{name}/SKILL.md 2>/dev/null | cut -d' ' -f1"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return r.stdout.strip() or None


def main():
    ap = argparse.ArgumentParser(description="Cross-Registry inventory")
    ap.add_argument("--muse-list")
    ap.add_argument("--claude-list")
    ap.add_argument("--remote-list")
    ap.add_argument("--antigravity-list")
    ap.add_argument("--cases", default=str(DEFAULT_CASES),
                    help="JSON com os casos do usuário (padrão: %(default)s)")
    ap.add_argument("--fetch-remote", action="store_true")
    ap.add_argument("--muse-dir", default="~/workspace/custom-skills")
    ap.add_argument("--claude-dir", default="~/.claude/skills")
    ap.add_argument("--out", default="relatorio-cross-registry.md")
    args = ap.parse_args()

    now = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z")
    notes, problems = [], []
    CASES, PARTIAL, cases_err = load_cases(args.cases)
    if cases_err:
        problems.append(f"Casos: {cases_err}")

    muse, err = (read_list(args.muse_list) if args.muse_list
                 else list_local(args.muse_dir))
    if err:
        problems.append(f"Muse: {err}")
    claude, err = (read_list(args.claude_list) if args.claude_list
                   else list_local(args.claude_dir))
    if err:
        problems.append(f"Claude Code: {err}")
    if args.remote_list:
        remote, err = read_list(args.remote_list)
        remote_src = f"arquivo {args.remote_list}"
    elif args.fetch_remote:
        remote, err = fetch_remote_list()
        remote_src = "SSH na hora (agente remoto)"
    else:
        remote, err, remote_src = [], None, "nao coletado nesta rodada"
    if err:
        problems.append(f"Agente remoto: {err}")
    antigravity, err = ([], None)
    if args.antigravity_list:
        antigravity, err = read_list(args.antigravity_list)
        if err:
            problems.append(f"Antigravity: {err}")

    mset, cset, hset = set(muse), set(claude), set(remote)
    union = mset | cset | hset
    mc, mh, ch = mset & cset, mset & hset, cset & hset
    all_three = mset & cset & hset

    # md5 sampling: homonym duplicates Muse x Claude (local, cheap)
    md5_rows, n_ident, n_div = [], 0, 0
    for name in sorted(mc):
        a = md5_file(Path(args.muse_dir).expanduser() / name / "SKILL.md")
        b = md5_file(Path(args.claude_dir).expanduser() / name / "SKILL.md")
        if a and b:
            same = (a == b)
            n_ident += same
            n_div += (not same)
            md5_rows.append((name, "sim" if same else "NAO",
                             "replica" if same else "DIVERGENTE"))
    # md5 para homonimos agente-remoto x Muse
    remote_md5_rows = []
    for name in sorted(mh):
        a = md5_file(Path(args.muse_dir).expanduser() / name / "SKILL.md")
        b = remote_md5(name)
        if a and b:
            same = (a == b)
            remote_md5_rows.append((name, "sim" if same else "NAO",
                                    "replica" if same else "DIVERGENTE"))
        else:
            remote_md5_rows.append((name, "nao verificado",
                                    "md5 do agente remoto indisponivel"))

    # gap check against the union of counted registries
    gaps, partial, covered = [], [], []
    for area, case, kws in CASES:
        hits = sorted(n for n in union
                      if any(k in n.lower() for k in kws))
        if hits:
            covered.append((area, case, hits))
        elif case in PARTIAL:
            partial.append((area, case, PARTIAL[case]))
        else:
            gaps.append((area, case, hits))

    out = []
    out.append(f"# Relatorio Cross-Registry — {now[:10]}")
    out.append("")
    out.append(f"Coleta: {now}. Contagens ao vivo (um `SKILL.md` = uma skill).")
    out.append("")
    out.append("## Contagens")
    out.append("")
    out.append("| Modelo | Skills | Fonte | Observacoes |")
    out.append("|---|---|---|---|")
    out.append(f"| Muse | {len(muse)} | ~/workspace/custom-skills/ | |")
    out.append(f"| Claude Code | {len(claude)} | ~/.claude/skills/ | |")
    out.append(f"| Agente remoto | {len(remote) if remote else '—'} | {REMOTE_SKILLS_DIR} ({remote_src}) | biblioteca empacotada do agente NAO contada |")
    if antigravity:
        out.append(f"| Antigravity | {len(antigravity)} | manual ({args.antigravity_list}) | lista manual, parcial |")
    else:
        out.append("| Antigravity | — | manual | **nao contabilizado**: `agy` nao tem comando de listar skills e nao ha diretorio de skills no disco |")
    out.append("")
    out.append(f"Total unico por nome (3 registros contaveis): **{len(union)}**.")
    out.append("")
    out.append("## Duplicatas por nome")
    out.append("")
    out.append(f"- Muse x Claude Code: **{len(mc)}** nomes em comum.")
    out.append(f"- Muse x Agente remoto: **{len(mh)}** nomes em comum: "
               + (", ".join(f"`{n}`" for n in sorted(mh)) or "nenhum") + ".")
    out.append(f"- Claude Code x Agente remoto: **{len(ch)}** nomes em comum: "
               + (", ".join(f"`{n}`" for n in sorted(ch)) or "nenhum") + ".")
    out.append(f"- Nos 3 modelos: **{len(all_three)}**.")
    out.append("")
    out.append(f"Amostra md5 Muse x Claude ({len(md5_rows)} nomes verificados): "
               f"{n_ident} identicos (replica), {n_div} divergentes.")
    if n_div:
        out.append("")
        out.append("Divergentes (mesmo nome, conteudo diferente):")
        out.append("")
        for name, _same, cls in md5_rows:
            if cls == "DIVERGENTE":
                out.append(f"- `{name}`")
    if remote_md5_rows:
        out.append("")
        out.append("Agente remoto x Muse (md5 verificado via SSH):")
        out.append("")
        for name, same, cls in remote_md5_rows:
            out.append(f"- `{name}`: md5 iguais? {same} ({cls})")
    out.append("")
    out.append("## Duplicatas por funcao (nome diferente, mesmo caso)")
    out.append("")
    out.append("Nao detectadas nesta rodada por BM25 (requer consulta ao "
               "indice do skill-retrieval no agente remoto ou comparacao manual "
               "de descricoes). Ver `references/sources.md`.")
    out.append("")
    out.append("## Lacunas (casos do usuário sem cobertura)")
    out.append("")
    out.append("| Area | Caso | Status | Skill que cobre |")
    out.append("|---|---|---|---|")
    for area, case, hits in covered:
        out.append(f"| {area} | {case} | coberto | {', '.join(f'`{h}`' for h in hits)} |")
    for area, case, note in partial:
        out.append(f"| {area} | {case} | **parcial** | {note} |")
    for area, case, hits in gaps:
        out.append(f"| {area} | {case} | **lacuna** | — |")
    out.append("")
    out.append("## Candidatas a fabrica (lacunas, por dor)")
    out.append("")
    for i, (area, case, _) in enumerate(gaps, 1):
        out.append(f"{i}. **{case}** ({area}) — skill que cubra o fluxo do "
                   "usuário de ponta a ponta.")
    if not gaps:
        out.append("Nenhuma lacuna nesta rodada.")
    out.append("")
    out.append("## Fontes inacessiveis / limitacoes da rodada")
    out.append("")
    if antigravity:
        out.append("- Antigravity: lista manual entregue via arquivo "
                   f"({args.antigravity_list}) — parcial, sem garantia de completude.")
    else:
        out.append("- Antigravity: **nao contabilizado** — o CLI `agy` nao "
                   "tem subcomando de listar skills (`agy skills`/`agy list` "
                   "inexistentes; `agy plugin list` devolve 'No plugins "
                   "installed') e nao ha diretorio de skills no disco.")
    for p in problems:
        out.append(f"- {p}")
    if not antigravity and not problems:
        out.append("- (nenhuma outra limitacao)")
    out.append("")
    out.append("## Observacoes")
    out.append("")
    muse_dirs = len([d for d in Path(args.muse_dir).expanduser().iterdir()
                      if d.is_dir() and not d.name.startswith(".")])
    claude_dirs = len([d for d in Path(args.claude_dir).expanduser().iterdir()
                       if d.is_dir() and not d.name.startswith(".")])
    out.append(f"- Diretorios vs SKILL.md: Muse {muse_dirs} dirs / "
               f"{len(muse)} SKILL.md; Claude {claude_dirs} dirs / "
               f"{len(claude)} SKILL.md (dirs sem SKILL.md nao contam).")
    out.append("- Duplicatas por nome com md5 igual sao replicas saudaveis: "
               "entram no skill-map.yaml como `replicas`. Md5 diferente "
               "com o mesmo nome e divergencia, nao replica.")
    Path(args.out).write_text("\n".join(out) + "\n")
    print(f"relatorio escrito em {args.out}")
    print(f"Muse={len(muse)} Claude={len(claude)} AgenteRemoto={len(remote)} "
          f"Antigravity={'-' if not antigravity else len(antigravity)} "
          f"unicos={len(union)} overlap_MC={len(mc)} overlap_MH={len(mh)} "
          f"lacunas={len(gaps)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
