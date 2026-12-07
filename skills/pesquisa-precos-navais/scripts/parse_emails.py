"""
Parseia todos os .eml de um diretório e produz um JSON com metadados de cada
e-mail (remetente, assunto, data, corpo, anexos com hash) + salva os anexos
em disco para extração posterior.

Uso:
    python3 parse_emails.py <dir_com_eml> <saida.json> [--attachments-dir DIR]
"""
import email
from email.parser import BytesParser
from email import policy
import os
import glob
import json
import hashlib
import argparse


def parse_all(src_dir: str, out_json: str, attachments_dir: str):
    os.makedirs(attachments_dir, exist_ok=True)
    results = []

    for fn in sorted(glob.glob(os.path.join(src_dir, "*.eml"))):
        with open(fn, "rb") as f:
            msg = BytesParser(policy=policy.default).parse(f)

        subject = msg.get("subject", "")
        from_ = msg.get("from", "")
        to_ = msg.get("to", "")
        date_ = msg.get("date", "")
        msgid = msg.get("message-id", "")
        inreplyto = msg.get("in-reply-to", "")
        references = msg.get("references", "")

        body_text = ""
        try:
            body_part = msg.get_body(preferencelist=("plain",))
            if body_part:
                body_text = body_part.get_content()
            else:
                body_part = msg.get_body(preferencelist=("html",))
                if body_part:
                    body_text = body_part.get_content()
        except Exception as e:
            body_text = f"[ERRO AO EXTRAIR CORPO: {e}]"

        attachments = []
        for part in msg.iter_attachments():
            fname = part.get_filename() or "sem_nome"
            try:
                content = part.get_content()
                if isinstance(content, str):
                    content = content.encode("utf-8", errors="ignore")
                size = len(content)
                h = hashlib.sha256(content).hexdigest()[:16]
            except Exception:
                content = b""
                size = 0
                h = "ERRO"
            attachments.append({
                "filename": fname, "size": size, "hash": h,
                "content_type": part.get_content_type()
            })
            safe_base = os.path.basename(fn).split("-", 1)[0]
            safe_name = f"{safe_base}__{fname}".replace("/", "_")
            try:
                with open(os.path.join(attachments_dir, safe_name), "wb") as af:
                    af.write(content)
            except Exception:
                pass

        results.append({
            "file": os.path.basename(fn),
            "subject": subject, "from": from_, "to": to_, "date": date_,
            "message_id": msgid, "in_reply_to": inreplyto, "references": references,
            "body": body_text,
            "attachments": attachments,
        })

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"{len(results)} e-mails processados -> {out_json}")
    print(f"Anexos salvos em: {attachments_dir}")
    return results


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src_dir", help="Diretório contendo os .eml extraídos do .tgz")
    ap.add_argument("out_json", help="Caminho do JSON de saída")
    ap.add_argument("--attachments-dir", default="./attachments")
    args = ap.parse_args()
    parse_all(args.src_dir, args.out_json, args.attachments_dir)
