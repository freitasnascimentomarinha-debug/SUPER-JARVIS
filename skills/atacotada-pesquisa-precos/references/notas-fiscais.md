# Notas Fiscais — preços reais de NF-e

## O que é

Além dos preços do Compras.gov.br, o sistema consulta os **preços reais de Notas Fiscais eletrônicas (NF-e)** — o que foi efetivamente pago por outros órgãos, e não só o que foi registrado em pregão. É a fonte complementar quando o Compras.gov.br não tem preço para o item, ou para confirmar o preço de referência.

## Fonte dos dados

Os CSVs mensais de NF-e são publicados pelo **Portal da Transparência** (dados abertos) em `https://portaldatransparencia.gov.br/download-de-dados`. Cada mês é um arquivo CSV grande — por isso o fluxo é:

1. **Baixe o CSV do mês desejado** do Portal da Transparência para uma pasta local.
2. **Busque no CSV** com o script (ele não baixa tudo sozinho — a base é grande demais para baixar por inteiro a cada pesquisa).

```bash
python3 scripts/buscar_nf.py "fita isolante" ./csvs/ --mes 2026-11 --limpar --saida nf.json
```

## Como a busca funciona

- **Regex ignorando acentos e maiúsculas/minúsculas:** o termo "fita isolante" casa com "FITA ISOLANTE ELÉTRICA", "fita isolante", etc. As palavras do termo precisam aparecer em ordem na descrição, mas pode haver texto entre elas.
- **Colunas identificadas automaticamente:** o script procura as colunas de descrição/produto, valor unitário, data e CNPJ no cabeçalho do CSV. Se o formato do CSV mudar, ele avisa quais colunas não identificou.
- **`--limpar`:** aplica a mesma limpeza de outliers da Cotação Rápida (descartar fora de 0,3×–3× da mediana + IQR) e resume os preços (n, mínimo, média, mediana, máximo).

## Quando usar NF-e

- O Compras.gov.br não tem preço para o item (0 registros no período).
- O preço de referência ficou muito disperso (CV alto) e você quer confirmar com o que foi efetivamente pago.
- O item é comprado com frequência por outros órgãos e há muitas notas no mês.

## Limites

- Os CSVs são **mensais e grandes** — baixe só os meses que precisa.
- A descrição da NF-e é a do fornecedor, não a do CATMAT — por isso a busca é por regex, não por código. Revise os resultados: um termo genérico demais traz itens diferentes.
- O preço da NF-e é o preço **pago**, que pode incluir frete ou condições diferentes do pregão — use como referência complementar, não como substituto automático do preço do Compras.gov.br.
