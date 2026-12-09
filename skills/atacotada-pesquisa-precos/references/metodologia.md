# Metodologia da pesquisa de preços (IN SEGES/ME 65/2021)

Base legal: **Lei 14.133/2021** e **Instrução Normativa SEGES/ME nº 65, de 7 de julho de 2021** (pesquisa de preços para a formação do preço estimado).

## Cotação Rápida — passo a passo

1. **Período:** últimos **12 meses** (data de compra entre `dataCompraInicio` e `dataCompraFim`).
2. **Fonte:** Compras.gov.br, módulo de pesquisa de preços (`1_consultarMaterial` para materiais, `3_consultarServico` para serviços). Só compras da Administração Pública.
3. **Mesma unidade de fornecimento:** filtre pelos registros cuja unidade de fornecimento seja a pedida (ex.: UNIDADE, CAIXA 50, PACOTE 100). Não misture unidades — um preço por caixa não é comparável a um preço por unidade.
4. **Capacidade e palavra-chave:** quando a unidade for por capacidade (ex.: "CAIXA 50"), filtre pela capacidade; use uma palavra-chave (ex.: "AZUL") para separar variantes do mesmo item.
5. **Limpeza para a seleção do preço de referência:** remova outliers por **IQR** (quantis inclusivos: descarte o que estiver fora de Q1 − 1,5×IQR a Q3 + 1,5×IQR) e calcule a média dos limpos.
6. **Números da página de detalhe:** para o universo, os outliers e a faixa de preços válidos que aparecem no PDF, o site usa uma limpeza em dois passos — descartar inexequíveis (fora de **0,3×–3× da mediana**) e depois outliers por IQR. São os números de detalhe, não os da seleção.
7. **Selecionar até 5 preços:** entre os limpos por IQR, fique com os que estiverem a até **±30% da média** dos limpos, **mais recentes primeiro**.
8. **Preço de referência = média dos selecionados.** É ele que multiplica a quantidade no orçamento.
9. **Item com menos de 3 preços = sinalizar.** A IN 65/2021 (art. 5º) recomenda ao menos três preços; o relatório marca o item como "menos de 3 preços" em vez de escondê-lo.

## Estatísticas exibidas

Sobre os **preços selecionados** (não sobre o universo inteiro): mínimo, média, mediana, máximo, desvio padrão e coeficiente de variação (CV = desvio ÷ média × 100). Um CV alto indica preços muito dispersos — vale investigar o motivo antes de usar a referência.

## PDM x CATMAT

- **PDM** é a família do item (ex.: PDM 7592 = "FITA ISOLANTE ELÉTRICA"; PDM 99 = "CANETA ESFEROGRÁFICA"). A consulta por PDM traz **todos os itens da família** — é a consulta que devolve dados.
- **CATMAT** é o código de um item específico dentro da família (ex.: CATMAT 416146, uma fita isolante específica). A consulta por CATMAT devolve pouco ou nada para muitos códigos.
- Regra prática: **pesquise pelo PDM** (família) e use a similaridade para casar o CATMAT específico quando precisar dele.

## Limiares de similaridade (casamento descrição ↔ código)

- **Materiais:** ≥75% para aceitar o CATMAT na Cotação Rápida.
- **Serviços:** ≥65% para aceitar o CATSER.
- **Sugestão de código (fluxo 3):** ≥70% = alta confiança; 45–70% = revisar com o usuário; abaixo de 45% = descartar.
- **Cotação Direta:** ≥70% para casar o item com o fornecedor.

## Cotação por item

A mesma metodologia, aplicada a um único CATMAT: mesmos filtros, mesma limpeza, mesma seleção de até 5 preços. A diferença é só a apresentação (PDF de item único, com as estatísticas e a tabela de preços do item).

## Por que o preço pode diferir do site

O site casa CATMATs específicos por similaridade ≥75% e usa a unidade do CATMAT; a Cotação Rápida desta skill usa o PDM e a unidade pedida pelo usuário. Os dois métodos são válidos e chegam a números próximos, mas não idênticos — **a diferença é de metodologia, não de erro**. Explique isso ao usuário em vez de "corrigir" o número.
