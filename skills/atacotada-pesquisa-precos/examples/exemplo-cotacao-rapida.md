# Exemplo — Cotação Rápida (caso real, 09/12/2026)

## Input (o que o usuário pediu)

> "Preciso do preço de referência de 5 unidades de fita isolante elétrica e 5 caixas de caneta esferográfica azul (caixa com 50 unidades), para o orçamento."

## O que a skill fez

1. Identificou as famílias PDM: fita isolante → **PDM 7592** ("FITA ISOLANTE ELÉTRICA"); caneta esferográfica → **PDM 99** ("CANETA ESFEROGRÁFICA").
2. Montou o JSON de entrada (últimos 12 meses, unidade pedida, capacidade e palavra-chave para a caneta):
   ```json
   {
     "data_inicio": "2025-12-09",
     "data_fim": "2026-12-09",
     "itens": [
       {"descricao": "Fita isolante elétrica", "pdm": 7592, "unidade": "UNIDADE", "quantidade": 5},
       {"descricao": "Caneta esferográfica azul caixa com 50 unidades", "pdm": 99,
        "unidade": "CAIXA 50", "capacidade": "CAIXA 50", "palavra": "AZUL", "quantidade": 5}
     ]
   }
   ```
3. Rodou `scripts/buscar_precos.py` e gerou o PDF com `scripts/gerar_pdf_cotacao_rapida.py`.

## Output (o que foi entregue)

| Item | Preços no universo | Preços selecionados | Preço de referência | Qtd | Total |
|---|---|---|---|---|---|
| Fita isolante elétrica (PDM 7592, UNIDADE) | 898 (de 1.324 brutos; 177 outliers removidos; faixa válida R$ 2,36–23,32) | 5 (R$ 8,80; 8,69; 11,90; 8,67; 12,00) | **R$ 10,01/un** (média 10,06; mediana 6,75) | 5 | **R$ 50,05** |
| Caneta esferográfica azul cx 50 (PDM 99, CAIXA 50) | 711 (60 outliers removidos; faixa válida R$ 8,67–52,00) | 5 (R$ 22,02; 34,97; 34,97; 27,85; 31,68) | **R$ 30,30/cx** (média 29,98; mediana 27,81) | 5 | **R$ 151,50** |
| **Total** | | | | | **R$ 201,55** |

PDF entregue: Cotação Rápida, 5 páginas (capa/mapa, orçamento, detalhe por item, justificativa IN 65/2021 + metodologia). Ambos os itens com 3+ preços — nenhum sinalizado como insuficiente.

## Nota sobre divergência de metodologia

No site do sistema, a mesma pesquisa saiu diferente: a caneta apareceu a **R$ 0,62 por unidade** e a fita **sem preço**. Isso acontece porque o site casa CATMATs específicos por similaridade ≥75% e usa a **unidade do CATMAT** (a caneta casou com um CATMAT por unidade), enquanto a Cotação Rápida desta skill usa o **PDM e a unidade pedida pelo usuário** (caixa com 50). **A diferença é de metodologia, não de erro** — os dois números estão certos dentro do seu método. Quando o usuário comparar com o site, explique isso.
