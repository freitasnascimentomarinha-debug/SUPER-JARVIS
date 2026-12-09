#!/usr/bin/env python3
"""Formatador de notas de um agente para o Obsidian (obsidian-note-formatter).

Le arquivos .md do outbox do agente (NOTE_FORMATTER_IN_DIR, padrao
~/outbox), injeta frontmatter Obsidian (title, date, source, type, tags,
related, formatted_by, formatted_at, original_file) e grava na area de
staging (NOTE_FORMATTER_OUT_DIR, padrao ~/obsidian-staging/<tipo>/), de
onde o agente principal importa para o cofre de notas. O arquivo original
NUNCA e alterado, movido ou apagado.

Regras duras:
- stdlib-only (sem PyYAML, sem rede, sem dependencias).
- NUNCA escreve no cofre de notas nem no espelho (se houver um).
- NUNCA formata urgent-*.md nem arquivo ja formatado (marcador
  formatted_by ou registro .formatted.json com mesmo sha256).
- Corpo original preservado byte a byte; so adiciona frontmatter no topo
  e, quando houver related, uma secao "## Links relacionados" no fim.

Uso:
    python3 format_note.py <arquivo.md> [--out-dir DIR] [--dry-run]
    python3 format_note.py --batch [--in-dir DIR] [--out-dir DIR] [--dry-run]
"""

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

MARKER_KEY = "formatted_by"
# Nome do agente que gerou as notas (usado em `source` e nas tags).
# Configure com a variavel NOTE_FORMATTER_AGENT; padrao: "agente".
AGENT_NAME = os.environ.get("NOTE_FORMATTER_AGENT", "agente")
MARKER_VALUE = "obsidian-note-formatter"
REGISTRY_NAME = ".formatted.json"
BRT = timezone(timedelta(hours=-3))

# Topico (minusculo, como aparece no corpo) -> pagina wiki no cofre.
# Lista generica (ferramentas/IA). Adicione os topicos do SEU dominio
# aqui e na tabela de references/frontmatter-schema.md, na mesma mudanca.
TOPIC_LINKS = {
    "anthropic": "Anthropic",
    "claude": "Claude",
    "antigravity": "Antigravity",
    "codex": "Codex",
    "deepseek": "DeepSeek",
    "obsidian": "Obsidian",
    "skills": "Skills",
    "openrouter": "OpenRouter",
    "oracle": "Oracle Cloud",
    "whatsapp": "WhatsApp",
    "telegram": "Telegram",
    "nemotron": "Nemotron",
    "nvidia": "NVIDIA",
}

DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
TIME_RE = re.compile(r"(\d{2})(\d{2})(?!\d)")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def yaml_quote(value):
    """Cita uma string para YAML de forma segura (sem depender de PyYAML)."""
    s = str(value)
    needs_quote = (
        s == ""
        or s != s.strip()
        or s[0] in "-?:,[]{}#&*!|>'\"%@`"
        or re.search(r"[:#\[\]{}&*!|>'\"%@`,\n\r\t]", s)
        or s.lower() in ("true", "false", "null", "~", "yes", "no", "on", "off")
        or re.fullmatch(r"[-+]?\d+(\.\d+)?", s) is not None
    )
    if needs_quote:
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return s


def split_frontmatter(text):
    """Separa (frontmatter_dict_simples, corpo). frontmatter None se ausente."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text
    lines = text.split("\n")
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            fm_lines = lines[1:i]
            body = "\n".join(lines[i + 1:])
            fm = {}
            for line in fm_lines:
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
                if m:
                    fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
            return fm, body
    return None, text


def classify(filename):
    """Devolve (tipo, source, tags_base) pelo nome do arquivo."""
    base = os.path.basename(filename)
    if base.startswith("resumo-pesquisa-dia-"):
        return "pesquisa", AGENT_NAME + "-pesquisa-dia", ["pesquisa", "resumo", AGENT_NAME]
    if base.startswith("pesquisa-dia-"):
        return "pesquisa", AGENT_NAME + "-pesquisa-dia", ["pesquisa", AGENT_NAME]
    if base.startswith("estudo-"):
        return "estudo", AGENT_NAME + "-estudo", ["estudo", AGENT_NAME]
    return "outros", AGENT_NAME + "-outbox", [AGENT_NAME]


def extract_title(body, filename):
    for line in body.split("\n"):
        m = re.match(r"^#\s+(.+?)\s*$", line)
        if m:
            return re.sub(r"[*_`]", "", m.group(1)).strip()
    stem = os.path.splitext(os.path.basename(filename))[0]
    return stem.replace("-", " ").replace("_", " ").strip()


def extract_date(body, filename):
    m = DATE_RE.search(os.path.basename(filename))
    if m:
        return "%s-%s-%s" % m.groups()
    m = DATE_RE.search(body)
    if m:
        return "%s-%s-%s" % m.groups()
    mtime = datetime.fromtimestamp(os.path.getmtime(filename), tz=BRT)
    return mtime.strftime("%Y-%m-%d")


def extract_related(body):
    """Tópicos detectados no corpo, ordenados por RELEVÂNCIA.

    Relevância = nº de ocorrências do termo no corpo (mais citado primeiro);
    empate resolve em ordem alfabética. Teto de 8 (decisão 09/12/2026:
    manter o teto, ordenar por relevância em vez de alfabeticamente).
    Só entra o tópico que aparece de fato no corpo — nunca inventar."""
    low = body.lower()
    counts = {}
    for keyword, page in TOPIC_LINKS.items():
        n = len(re.findall(r"\b" + re.escape(keyword) + r"\b", low))
        if n:
            counts[page] = n
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [page for page, _n in ranked[:8]]


def build_frontmatter(title, date, source, ntype, tags, related, original_file):
    now = datetime.now(BRT).strftime("%Y-%m-%dT%H:%M:%S-03:00")
    lines = ["---"]
    lines.append("title: %s" % yaml_quote(title))
    lines.append("date: %s" % date)
    lines.append("source: %s" % source)
    lines.append("type: %s" % ntype)
    lines.append("tags:")
    for tag in tags:
        lines.append("  - %s" % tag)
    if related:
        lines.append("related:")
        for page in related:
            lines.append("  - %s" % yaml_quote(page))
    else:
        lines.append("related: []")
    lines.append("%s: %s" % (MARKER_KEY, MARKER_VALUE))
    lines.append("formatted_at: %s" % now)
    lines.append("original_file: %s" % yaml_quote(original_file))
    lines.append("---")
    return "\n".join(lines) + "\n"


def load_registry(staging_dir):
    path = os.path.join(staging_dir, REGISTRY_NAME)
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                return data, path
        except (json.JSONDecodeError, OSError):
            pass
    return {}, path


def save_registry(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def format_file(src_path, staging_dir, dry_run=False):
    """Formata um arquivo. Devolve (status, detalhe, out_path ou None).
    status: OK | SKIP | FAIL."""
    filename = os.path.basename(src_path)
    if filename.startswith("urgent-"):
        return "SKIP", "urgent-*.md nao e nota", None
    if not filename.endswith(".md"):
        return "SKIP", "nao e .md", None
    if not os.path.isfile(src_path):
        return "FAIL", "arquivo nao existe", None

    try:
        with open(src_path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        return "FAIL", "nao foi possivel ler (%s)" % e, None

    # Trava 1: marcador de ja-formatado (no frontmatter de origem).
    fm, body = split_frontmatter(text)
    if fm and fm.get(MARKER_KEY) == MARKER_VALUE:
        return "SKIP", "already-formatted (marcador no frontmatter)", None

    digest = sha256_file(src_path)
    registry, reg_path = load_registry(staging_dir)

    # Trava 2: registro de ja-processados com mesmo conteudo.
    if digest in registry:
        return "SKIP", "already-processed (%s)" % registry[digest].get("output", "?"), None

    ntype, source, tags = classify(filename)
    title = extract_title(body, src_path)
    date = extract_date(body, src_path)
    related = extract_related(body)
    frontmatter = build_frontmatter(title, date, source, ntype, tags,
                                    related, filename)

    # Se a origem ja tem frontmatter manual, preserva-o e so acrescenta os
    # campos do formatador que faltarem (nunca apaga campo existente).
    if fm is not None:
        extra = []
        have = set(fm.keys())
        if "title" not in have:
            extra.append("title: %s" % yaml_quote(title))
        if "date" not in have:
            extra.append("date: %s" % date)
        if "source" not in have:
            extra.append("source: %s" % source)
        if "type" not in have:
            extra.append("type: %s" % ntype)
        if "tags" not in have:
            extra.append("tags: [%s]" % ", ".join(tags))
        if "related" not in have:
            extra.append("related: [%s]"
                         % ", ".join(yaml_quote(p) for p in related))
        if MARKER_KEY not in have:
            extra.append("%s: %s" % (MARKER_KEY, MARKER_VALUE))
        if "formatted_at" not in have:
            extra.append("formatted_at: %s"
                         % datetime.now(BRT).strftime("%Y-%m-%dT%H:%M:%S-03:00"))
        if "original_file" not in have:
            extra.append("original_file: %s" % yaml_quote(filename))
        if extra:
            head, sep, rest = text.partition("\n---")
            text = head + "\n" + "\n".join(extra) + sep + rest
        out_text = text
        if related and "## Links relacionados" not in body:
            out_text = out_text.rstrip("\n") + "\n\n## Links relacionados\n" + \
                "".join("- [[%s]]\n" % p for p in related)
    else:
        out_text = frontmatter + "\n" + body.lstrip("\n")
        if related and "## Links relacionados" not in body:
            out_text = out_text.rstrip("\n") + "\n\n## Links relacionados\n" + \
                "".join("- [[%s]]\n" % p for p in related)

    out_dir = os.path.join(staging_dir, ntype)
    out_path = os.path.join(out_dir, filename)
    # Original mudou desde a ultima formatacao: nao sobrescrever a versao
    # anterior; gravar com sufixo de data-hora.
    if os.path.isfile(out_path):
        stamp = datetime.now(BRT).strftime("%Y%m%d-%H%M")
        stem, ext = os.path.splitext(filename)
        out_path = os.path.join(out_dir, "%s-%s%s" % (stem, stamp, ext))

    if dry_run:
        return "OK", "dry-run -> %s" % out_path, out_path

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(out_text)
    registry[digest] = {
        "source": filename,
        "output": os.path.relpath(out_path, staging_dir),
        "formatted_at": datetime.now(BRT).strftime("%Y-%m-%dT%H:%M:%S-03:00"),
    }
    save_registry(reg_path, registry)
    return "OK", "-> %s" % out_path, out_path


def default_outbox():
    # Pasta de origem das notas: NOTE_FORMATTER_IN_DIR ou ~/outbox.
    return os.path.expanduser(
        os.environ.get("NOTE_FORMATTER_IN_DIR", "~/outbox"))


def default_staging():
    # Pasta de staging: NOTE_FORMATTER_OUT_DIR ou ~/obsidian-staging.
    return os.path.expanduser(
        os.environ.get("NOTE_FORMATTER_OUT_DIR", "~/obsidian-staging"))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Formata notas de um agente para o Obsidian (staging).")
    parser.add_argument("arquivo", nargs="?",
                        help="Arquivo .md do outbox a formatar.")
    parser.add_argument("--batch", action="store_true",
                        help="Formatar todo o outbox.")
    parser.add_argument("--in-dir", default=None,
                        help="Outbox de origem (padrao: NOTE_FORMATTER_IN_DIR ou ~/outbox).")
    parser.add_argument("--out-dir", default=None,
                        help="Staging de destino (padrao: NOTE_FORMATTER_OUT_DIR ou ~/obsidian-staging).")
    parser.add_argument("--dry-run", action="store_true",
                        help="Mostrar o que seria feito, sem gravar nada.")
    args = parser.parse_args(argv)

    in_dir = args.in_dir or default_outbox()
    staging_dir = args.out_dir or default_staging()

    targets = []
    if args.batch:
        if not os.path.isdir(in_dir):
            print("FAIL outbox nao encontrado: %s" % in_dir, file=sys.stderr)
            return 1
        targets = sorted(
            os.path.join(in_dir, name)
            for name in os.listdir(in_dir)
            if name.endswith(".md")
            and os.path.isfile(os.path.join(in_dir, name))
        )
        if not targets:
            print("nenhum .md em %s" % in_dir)
            return 0
    elif args.arquivo:
        targets = [args.arquivo]
    else:
        parser.print_usage(sys.stderr)
        return 2

    counts = {"OK": 0, "SKIP": 0, "FAIL": 0}
    for target in targets:
        status, detalhe, _ = format_file(target, staging_dir, args.dry_run)
        counts[status] += 1
        print("%s %s: %s" % (status, os.path.basename(target), detalhe))

    if args.batch:
        print("resumo: %d ok, %d pulados, %d falhas"
              % (counts["OK"], counts["SKIP"], counts["FAIL"]))
    return 0 if counts["FAIL"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
