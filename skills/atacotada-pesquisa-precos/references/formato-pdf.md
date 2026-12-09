# Formato dos PDFs e o JSON de entrada

Os dois geradores de PDF desta skill leem o **mesmo JSON de resultados** (o que `scripts/buscar_precos.py` produz). O PDF é gerado com `fpdf2` (A4 paisagem, cabeçalho azul-escuro `#001a4d` com filete dourado `#d4af37`).

## JSON de entrada (`resultados`)

```json
{
  "titulo": "Cotação Rápida",
  "orgao": "Nome do órgão (opcional; vazio = só 'AtaCotada' no cabeçalho)",
  "nota": "Nota opcional no fim do PDF (ex.: divergência de metodologia)",
  "resultados": [
    {
      "descricao": "Fita isolante elétrica",
      "tipo": "MATERIAL",
      "status": "ok",
      "catmats": [
        {"codigo": "416146", "correspondencia": 98.5, "registros": 95, "descricao": "FITA ISOLANTE ELÉTRICA, MATERIAL BÁSICO: PVC..."}
      ],
      "precos": [
        {"preco": 8.80, "id_compra": "12345", "data": "2026-12-01", "uasg": "380109",
         "sigla": "UN", "quantidade": 40, "cnpj": "12345678000199",
         "fornecedor": "Nome do Fornecedor Ltda", "uf": "SP", "catmat": "416146",
         "nome_uasg": "Nome da Unidade", "descricao": "FITA ISOLANTE ELÉTRICA..."}
      ],
      "stats": {"min": 8.67, "media": 10.01, "mediana": 8.80, "max": 12.00, "desvio": 1.64, "cv": 16.4},
      "unidade": "UNIDADE",
      "unidade_curta": "UN",
      "unidade_pedida": "UNIDADE",
      "quantidade_pedida": 5,
      "brutos": 1324,
      "universo": 898,
      "outliers": 177,
      "faixa_validos": "R$ 2,36 a R$ 23,32",
      "nota_extra": ""
    }
  ]
}
```

- `status`: `ok` (3+ preços), `insuficiente` (1–2 preços) ou `sem_precos` (0 preços).
- `stats` são calculados sobre os **preços selecionados** (os que aparecem na tabela).
- `brutos`: registros brutos da família PDM no período. `universo`: após o filtro de unidade. `outliers`: removidos pela limpeza.
- Os totais do PDF usam o **preço de referência arredondado** (o que aparece na tabela) × quantidade, para a conta fechar: ex.: 10,01 × 5 = 50,05.

## PDF da Cotação Rápida — 5 páginas (`gerar_pdf_cotacao_rapida.py`)

1. **Capa / mapa comparativo:** 4 cartões de resumo (itens pesquisados / com 3+ preços / menos de 3 preços / sem preço válido) e a tabela comparativa com Preço 1–5 por item (verde ≤ média, âmbar > média, coluna da média em amarelo) + nota da fonte.
2. **Orçamento:** preço de referência × quantidade por item e o **VALOR TOTAL ESTIMADO DO ORÇAMENTO**.
3. **Detalhe por item (1ª parte):** faixa "ITEM N (MATERIAL) — PREÇOS SUFICIENTES", tabela de PDMs, 6 cartões de estatísticas (mínimo, médio, mediana, máximo, desvio padrão, CV) e a tabela de preços com 11 colunas (ID Compra, Data, UASG, Unid., Qtd, V. Unitário, CNPJ, Fornecedor, UF, Código, Órgão).
4. **Detalhe por item (continuação):** os demais itens no mesmo formato.
5. **Justificativa IN 65/2021** (texto exato do sistema) + **Metodologia da Cotação Rápida** (5 pontos, texto exato) + nota opcional.

## PDF de item único (`gerar_pdf_item.py`)

- **Uma página por item:** cabeçalho com o código e a descrição do item, 6 caixas de estatísticas (Mínimo, Médio, Mediana, Máximo, Desvio Padrão, CV) e a tabela de preços com 10 colunas (ID Compra, Data, UASG, Unid., Qtd, V. Unitário, CNPJ, Fornecedor, UF, Órgão).
- **Página final:** resumo (quando há quantidades: item, descrição, unidade, quantidade, preço de referência, total e **TOTAL GERAL**) + justificativa da IN 65/2021 (texto exato do sistema).
- Rodapé em todas as páginas: "AtaCotada — Gerado em DD/MM/AAAA HH:MM:SS" + "página N/M".

## Regras de texto (para não quebrar o PDF)

- Todo texto passa por `seguro()`: codifica em latin-1 e substitui o que não cabe (aspas curvas, emojis e caracteres especiais viram `?`). Se o PDF sair com "?", o caractere problemático está no JSON de entrada — remova-o lá.
- Números em formato brasileiro: `10,01` (vírgula decimal, ponto de milhar).
- O nome do órgão é **opcional** e nunca é fixo: passe com `--orgao` ou no campo `orgao` do JSON. Sem ele, o cabeçalho sai só com "AtaCotada".
