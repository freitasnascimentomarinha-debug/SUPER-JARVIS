#!/usr/bin/env python3
"""
Ajusta a altura das linhas de uma planilha .xlsx para que todo o conteúdo das
células (inclusive texto com quebra de linha / wrap) fique visível, usando o
motor de layout real do LibreOffice (não uma estimativa de caracteres).

Uso típico (detecção automática do início em "ITEM" = 1):
    python3 autofit_rows.py --input entrada.xlsx --output saida.xlsx

Uso com início/fim explícitos (linhas no sentido do Excel, 1-indexado):
    python3 autofit_rows.py --input entrada.xlsx --output saida.xlsx \
        --start-row 24 --end-row 1211 --sheet Plan1

Como funciona:
1. Abre uma instância headless do LibreOffice via UNO (soffice --headless
   --accept=socket,...) dedicada a este processo (porta e profile isolados,
   evita conflito com outras execuções).
2. Carrega o arquivo .xlsx.
3. Descobre a linha de início ("item 1") procurando, na aba escolhida, uma
   célula de cabeçalho chamada "ITEM" e, logo abaixo dela na mesma coluna,
   a primeira célula com valor 1 — a menos que --start-row seja informado.
4. Descobre a última linha com dado, a menos que --end-row seja informado.
5. Garante quebra de texto (wrap) nas células não vazias do intervalo, para
   que aumentar a altura da linha realmente revele o conteúdo (sem wrap,
   aumentar a altura da linha não muda o que aparece). Use --no-wrap para
   desativar esse passo caso o arquivo já esteja formatado como desejado.
6. Define OptimalHeight = True em cada linha do intervalo. O próprio motor
   de layout do LibreOffice calcula a altura exata necessária, considerando
   fonte, largura de coluna e células mescladas — o mesmo cálculo que ele
   usaria para exibir a planilha na tela.
7. Salva o resultado como .xlsx e encerra a instância do LibreOffice que
   este script iniciou.
"""

import argparse
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import uuid


def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("localhost", 0))
        return s.getsockname()[1]


def start_soffice(port, profile_dir):
    log_path = os.path.join(profile_dir, "soffice.log")
    log_file = open(log_path, "w")
    proc = subprocess.Popen(
        [
            "soffice",
            "--headless",
            "--invisible",
            "--nologo",
            "--nofirststartwizard",
            "--norestore",
            f"--accept=socket,host=localhost,port={port};urp;",
            f"-env:UserInstallation=file://{profile_dir}/lo_profile",
        ],
        stdout=log_file,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        start_new_session=True,
    )
    return proc


def connect_with_retry(port, attempts=30, delay=1.0):
    import uno
    from com.sun.star.connection import NoConnectException

    local_context = uno.getComponentContext()
    resolver = local_context.ServiceManager.createInstanceWithContext(
        "com.sun.star.bridge.UnoUrlResolver", local_context
    )
    last_err = None
    for _ in range(attempts):
        try:
            ctx = resolver.resolve(
                f"uno:socket,host=localhost,port={port};urp;StarOffice.ComponentContext"
            )
            return ctx
        except NoConnectException as e:
            last_err = e
            time.sleep(delay)
    raise RuntimeError(
        f"Não foi possível conectar ao LibreOffice headless na porta {port} "
        f"após {attempts} tentativas: {last_err}"
    )


def make_prop(name, value):
    from com.sun.star.beans import PropertyValue

    p = PropertyValue()
    p.Name = name
    p.Value = value
    return p


def find_item_start_row(sheet, header_label="ITEM"):
    """Procura a célula de cabeçalho (ex.: 'ITEM') e retorna a linha
    (0-indexada) da primeira célula abaixo, na mesma coluna, cujo valor é 1.
    Retorna None se não encontrar."""
    cursor = sheet.createCursor()
    cursor.gotoEndOfUsedArea(False)
    last_row = cursor.RangeAddress.EndRow
    last_col = cursor.RangeAddress.EndColumn

    header_row, header_col = None, None
    # varre um bloco razoável do topo da planilha à procura do cabeçalho
    scan_rows = min(last_row, 200)
    for r in range(0, scan_rows + 1):
        for c in range(0, last_col + 1):
            cell = sheet.getCellByPosition(c, r)
            val = cell.getString().strip().upper()
            if val == header_label.upper():
                header_row, header_col = r, c
                break
        if header_row is not None:
            break

    if header_row is None:
        return None

    for r in range(header_row + 1, last_row + 1):
        cell = sheet.getCellByPosition(header_col, r)
        s = cell.getString().strip()
        if s in ("1", "1.0"):
            return r
    return None


def get_used_range(sheet):
    cursor = sheet.createCursor()
    cursor.gotoEndOfUsedArea(False)
    addr = cursor.RangeAddress
    return addr.EndRow, addr.EndColumn


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True, help="Caminho do .xlsx de entrada")
    ap.add_argument("--output", required=True, help="Caminho do .xlsx de saída")
    ap.add_argument("--sheet", default=None, help="Nome da aba (padrão: primeira aba)")
    ap.add_argument(
        "--start-row",
        type=int,
        default=None,
        help="Linha inicial no Excel (1-indexada). Se omitido, procura o item 1 "
        "automaticamente a partir da coluna 'ITEM'.",
    )
    ap.add_argument(
        "--end-row",
        type=int,
        default=None,
        help="Linha final no Excel (1-indexada). Se omitido, usa a última linha com dado.",
    )
    ap.add_argument(
        "--header-label",
        default="ITEM",
        help="Rótulo do cabeçalho usado para localizar a coluna do item (padrão: ITEM)",
    )
    ap.add_argument(
        "--no-wrap",
        action="store_true",
        help="Não forçar quebra de texto (wrap) nas células antes do autofit; "
        "use se a planilha já estiver formatada como desejado.",
    )
    args = ap.parse_args()

    args.input = os.path.abspath(args.input)
    args.output = os.path.abspath(args.output)

    if not os.path.isfile(args.input):
        print(f"Arquivo não encontrado: {args.input}", file=sys.stderr)
        sys.exit(1)

    port = find_free_port()
    profile_dir = os.path.join(tempfile.gettempdir(), f"lo_autofit_{uuid.uuid4().hex[:8]}")
    os.makedirs(profile_dir, exist_ok=True)

    # IMPORTANTE: o LibreOffice calcula a altura ideal da linha corretamente
    # apenas quando o arquivo está em um local com permissão de escrita.
    # Se o arquivo de entrada estiver em uma pasta somente leitura (como uma
    # pasta de uploads somente leitura), o LibreOffice o abre em um modo interno que
    # NÃO recalcula a altura das linhas — sem gerar nenhum erro, apenas
    # mantendo as alturas originais silenciosamente. Por isso, sempre
    # trabalhamos sobre uma cópia gravável em um diretório temporário.
    work_input = os.path.join(profile_dir, "entrada" + os.path.splitext(args.input)[1])
    shutil.copy(args.input, work_input)

    proc = start_soffice(port, profile_dir)
    try:
        ctx = connect_with_retry(port)
        smgr = ctx.ServiceManager
        desktop = smgr.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)

        in_url = "file://" + work_input
        load_props = [make_prop("Hidden", True)]
        doc = desktop.loadComponentFromURL(in_url, "_blank", 0, tuple(load_props))

        try:
            sheets = doc.getSheets()
            if args.sheet:
                if not sheets.hasByName(args.sheet):
                    print(f"Aba '{args.sheet}' não encontrada. Abas disponíveis: "
                          f"{list(sheets.getElementNames())}", file=sys.stderr)
                    sys.exit(1)
                sheet = sheets.getByName(args.sheet)
            else:
                sheet = sheets.getByIndex(0)

            last_row_used, last_col_used = get_used_range(sheet)

            if args.start_row is not None:
                start_idx = args.start_row - 1
            else:
                found = find_item_start_row(sheet, args.header_label)
                if found is None:
                    print(
                        "Não consegui localizar automaticamente a linha do item 1 "
                        f"(procurei o cabeçalho '{args.header_label}'). "
                        "Informe --start-row explicitamente.",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                start_idx = found

            end_idx = (args.end_row - 1) if args.end_row is not None else last_row_used

            if start_idx > end_idx:
                print(
                    f"Linha inicial ({start_idx + 1}) maior que a final ({end_idx + 1}).",
                    file=sys.stderr,
                )
                sys.exit(1)

            if not args.no_wrap:
                cell_range = sheet.getCellRangeByPosition(0, start_idx, last_col_used, end_idx)
                cell_range.IsTextWrapped = True

            rows = sheet.getRows()
            for i in range(start_idx, end_idx + 1):
                row = rows.getByIndex(i)
                row.OptimalHeight = True
                # Ler a propriedade Height força o LibreOffice a calcular e
                # armazenar o valor real agora; sem essa leitura, o cálculo
                # fica pendente (lazy) e pode não ser persistido no arquivo
                # salvo em seguida.
                _ = row.Height

            out_url = "file://" + args.output
            save_props = [make_prop("FilterName", "Calc MS Excel 2007 XML")]
            doc.storeToURL(out_url, tuple(save_props))

            print(
                f"OK: linhas {start_idx + 1} a {end_idx + 1} ajustadas na aba "
                f"'{sheet.getName()}'. Arquivo salvo em: {args.output}"
            )
        finally:
            doc.close(False)
    finally:
        try:
            proc.terminate()
            proc.wait(timeout=10)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass
        shutil.rmtree(profile_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
