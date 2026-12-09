# Formato do relatório em PDF — Pesquisa de Preços na Internet

> Sumário: o PDF segue o layout do relatório web do sistema (relatorio_web.py). A4 paisagem, cabeçalho azul-marinho/dourado, rodapé com data/hora e numeração. Estrutura: capa/mapa, uma página por item, anexo de páginas consultadas, anexo de prints (uma página por print), justificativa e metodologia. O gerador está em `scripts/gerar_pdf_web.py` — use-o; não reconstrua o layout à mão.

## Estrutura (nesta ordem)

### 1. Capa / mapa comparativo (1ª página)

- **Cabeçalho:** faixa azul-marinho com o título "Pesquisa de Preços" (dourado) e o subtítulo "Pesquisa de Preços na Internet - Mapa Comparativo de Preços" (branco). Sem marca de órgão.
- **4 cartões de resumo:** ITENS PESQUISADOS | COM 3+ PREÇOS | MENOS DE 3 PREÇOS | SEM PREÇO VÁLIDO.
- **Título da seção:** "MAPA COMPARATIVO DE PREÇOS - preços unitários de venda (R$), com a média unitária de cada item".
- **Legenda:** "Verde: preço igual ou abaixo da média do item | Âmbar: acima da média | Cada preço fica a até 30% da média do item."
- **Tabela do mapa** — colunas: `#` | Item pesquisado | Páginas / lojas | Unid. | Preço 1 | Preço 2 | Preço 3 | Média unitária | N. preços | CV. Se houver quantidades pedidas, acrescentar Qtd., Un. e Valor total por item (média × quantidade) e o total geral do orçamento.
- **Nota de fonte:** "Fonte: páginas de lojas na internet (preço de venda no momento do acesso), outliers e preços inexequíveis removidos. Detalhamento de cada item e endereços das páginas nas páginas seguintes."

### 2. Uma página por item

- **Faixa:** "ITEM N (INTERNET) - SITUAÇÃO" (ex.: PREÇOS SUFICIENTES, MENOS DE 3 PREÇOS, SEM PÁGINAS COM PREÇO).
- **Descrição** do item (e o aviso de embalagem diferente, quando houver).
- **Linha de contexto:** "X páginas com preço, Y lojas."
- **6 cartões de estatísticas:** MÍNIMO | MÉDIA UNITÁRIA | MEDIANA | MÁXIMO | DESVIO PADRÃO | CV — calculados sobre os preços **selecionados** (os que aparecem na tabela).
- **Tabela de preços** — colunas: Loja / site | Acesso em | Preço | Origem do preço | Título da página.
- **Notas:** páginas com preço analisadas; outliers removidos e faixa válida; "os N preços listados ficam a até 30% da média (faixa de R$ ... a R$ ...)"; "Preços de página de loja: confira o anúncio (marca, embalagem, frete) pelo endereço indicado na relação de páginas consultadas." Se insuficiente: "ATENÇÃO: menos de 3 preços - complementar com outras fontes (IN 65/2021)."
- Se o item não tiver preços: texto em vermelho explicando (nenhuma página encontrada, ou preços sem conjunto coerente) — sem tabela, sem estatísticas.

### 3. Anexo "Páginas consultadas"

- **Faixa:** "PÁGINAS CONSULTADAS - endereço e data/hora do acesso de cada preço do mapa".
- **Tabela** — colunas: Item | Descrição pesquisada | Loja / site | Acesso em | Preço | Origem do preço | Endereço da página (com link clicável).
- Uma linha por preço do mapa. Se nenhum item tiver preço válido: "Nenhuma página listada: nenhum item atingiu preços válidos."

### 4. Anexo de prints (uma página por print)

- **Faixa:** "PRINT N - ITEM i - domínio - R$ preço".
- **Descrição** do item abaixo da faixa.
- **Endereço** da página (link clicável).
- **Linha de captura:** "Captura da página em dd/mm/aaaa hh:mm:ss (data e hora do acesso)."
- **A imagem** da página, centralizada, escalada para caber na página (mantendo a proporção). O print deve mostrar o preço legível; se a imagem original já trouxer rodapé com data/hora e endereço, melhor ainda.
- Só entram prints dos preços que estão no mapa. Preço sem print não ganha página — e o relatório anota a falta no item correspondente.

### 5. Justificativa (IN 65/2021) e Metodologia

- **Justificativa:** o texto padrão da IN SEGES/ME nº 65/2021 (o mesmo do relatório de cotação): pesquisa em observância à IN, dados de aquisições similares, economicidade, transparência e rastreabilidade.
- **Metodologia da Pesquisa de Preços na Internet** (4 pontos):
  1. Buscas na internet e acesso às páginas de lojas; extração do preço nesta ordem de confiança: dados estruturados (schema.org), metadados e, por último, leitura do texto. Parcelas e preços riscados não entram; ofertas sem estoque são ignoradas.
  2. Descarte de preços inexequíveis/extremos (abaixo de 30% ou acima de 300% da mediana) e outliers por IQR.
  3. Até 3 preços por item, de lojas distintas, a até 30% da média. Itens com menos de 3 preços são sinalizados (IN 65/2021, art. 5º).
  4. O preço é o de venda ao público na data/hora do acesso, para a unidade/embalagem anunciada, e pode variar. O nome do produto foi conferido com a descrição (incluindo nomes usuais de mercado) e a medida/embalagem; a conferência não dispensa a verificação do requisitante (abrir o endereço, conferir especificação, quantidade por embalagem, frete e condições, e anexar a captura ao processo).

## Cores e tipografia

- Azul-marinho do cabeçalho/faixas: RGB (0, 26, 77). Azul dos cartões: (10, 37, 64). Dourado: (212, 175, 55). Texto: (51, 51, 51). Linhas zebradas: (245, 248, 255).
- Fonte: Helvetica (núcleo do fpdf2). Títulos de seção em negrito. Tamanhos: título do relatório 20, subtítulo 11, faixas 8, tabelas 6–7, notas 7, textos 10.
- Margens: 10 mm. Rodapé: faixa azul com "Pesquisa de Preços na Internet - Gerado em dd/mm/aaaa hh:mm:ss" e "N/M" à direita.

## Dados de entrada do gerador

`scripts/gerar_pdf_web.py` — função `gerar_pdf_web(resultados, info, prints)`:
- `resultados`: lista de dicts, um por item: `descricao`, `quantidade_pedida`, `unidade_pedida`, `unidade_curta`, `status` (`ok`/`insuficiente`/`sem_paginas`/`sem_precos`), `paginas`, `lojas`, `universo`, `outliers`, `faixa_validos` (tupla ou None), `precos` (lista de dicts: `dominio`, `url`, `data_coleta` "dd/mm/aaaa hh:mm:ss", `preco` float, `origem_preco`, `titulo`).
- `prints`: `{url: {"imagem": caminho ou bytes, "capturado_em": "dd/mm/aaaa hh:mm:ss"}}`.
- `info`: dict opcional (motores usados, data de geração).
- O script calcula as estatísticas sozinho a partir dos preços selecionados.
- Teste: `python3 scripts/gerar_pdf_web.py --teste` (usa imagens de exemplo; valida o layout).
