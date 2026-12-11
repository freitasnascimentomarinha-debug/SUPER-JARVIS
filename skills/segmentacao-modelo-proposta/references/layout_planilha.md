# Layout da Planilha de Segmentação

Entregável único da skill, sempre construído por `scripts/gerar_planilha.py`.
Fonte Arial 9 em todo o arquivo, cabeçalhos em Arial 9 negrito branco sobre
`1F3864`, bordas finas `D0D0D0`, painéis congelados abaixo do cabeçalho e
autofiltro nas abas tabulares.

## Aba RESUMO (primeira aba, sem linhas de grade)

Painel de abertura: OM, número do pregão, total de itens e de fontes.

Tabela de categorias com quatro colunas — CATEGORIA · ITENS · QT. TOTAL · % DOS
ITENS. A coluna ITENS usa `=COUNTIF(ITENS!$H:$H,B<linha>)`; QT. TOTAL soma a
quantidade licitada da categoria com `=SUMIF(ITENS!$H:$H,B<linha>,ITENS!$G:$G)`;
o percentual usa `=IFERROR(C<linha>/$C$<total>,0)` no formato `0.0%`. As duas
grandezas dizem coisas diferentes e ambas importam: FIXADORES são 37% dos itens
do PE 90043/2026 mas 72% das unidades — um item de parafuso pede 300 peças, um
item de válvula pede 1. **Nunca gravar o número
calculado em Python** — a planilha precisa se refazer sozinha quando o usuário
reclassificar um item na mão.

Abaixo, a tabela de criticidade de mercado, também por `COUNTIF`, e uma nota
final explicando como ler o arquivo.

O nome da categoria em cada linha vai em negrito na cor forte da categoria,
sobre preenchimento na versão clara dela — é o que serve de legenda de cores
para a aba ITENS.

## Aba ITENS

Uma linha por item, ordenada pela ordem da taxonomia e, dentro da categoria,
pelo número do item. **A linha inteira recebe o preenchimento claro da cor da
categoria**, e a célula da coluna CATEGORIA vai em negrito na cor forte.

| Col. | Cabeçalho | Observação |
|---|---|---|
| A | ITEM | número do item no pregão |
| B | N. ESTOQUE | NIIN de 9 dígitos, como consta no modelo |
| C | NCB | 2 primeiros dígitos — país codificador |
| D | NOMENCLATURA | português, como consta no modelo |
| E | ITEM NAME (INC) | vazio quando o item não tem tabela FIIG |
| F | U.F. | unidade de fornecimento |
| G | QT. | quantidade licitada |
| H | CATEGORIA | **coluna referenciada pelos COUNTIF do RESUMO** |
| I | CRITICIDADE | MONOFONTE / RESTRITO (2-3) / MERCADO (4+) / SEM FONTE COMERCIAL |
| J | N. EMPRESAS | contagem de empresas distintas, sem OM |
| K | EMPRESAS APTAS | uma razão social por linha da célula; `SEM FONTE COMERCIAL` quando não há nenhuma |
| L | CODEMP | mesma ordem da coluna K |
| M | E-MAIL | mesma ordem da coluna K; `—` quando o cadastro não traz e-mail |
| N | REFERENCIA / PN POR EMPRESA | o PN **daquela** empresa, mesma ordem da coluna K |
| O | OM CADASTRADAS | OM em coluna própria — nunca misturada às empresas |
| P | ORIGEM CLASSIF. | CORRECAO / FSC / INC / NOMENCLATURA_PT / NENHUMA |
| Q | OBSERVACAO | PN, aplicação, CODEQ, meio |

**As colunas K, L, M e N são lidas em conjunto, linha a linha**: a n-ésima
empresa da coluna K corresponde ao n-ésimo CODEMP, ao n-ésimo e-mail e ao
n-ésimo PN. Nunca ordenar ou deduplicar uma dessas colunas isoladamente — isso
quebra o alinhamento e passa a atribuir e-mail de uma empresa a outra. Por isso
a coluna de PN deixou de ser a lista de part numbers distintos do item.

Quebra de linha automática nas colunas D, E, K, L, M, N, O e Q; centralização em
A, C, F, G e J.

## Aba CARTEIRA

A carteira de fornecedores **dentro da planilha**, em formato longo: uma linha
por par item × empresa. É a aba que sustenta o disparo dos pedidos de cotação —
filtrando por CODEMP sai exatamente a lista de itens daquela empresa, com PN,
unidade, quantidade e e-mail ao lado, pronta para colar na mensagem.

CODEMP · RAZÃO SOCIAL · TIPO · E-MAIL · ITEM · N. ESTOQUE · NOMENCLATURA ·
ITEM NAME (INC) · CATEGORIA · U.F. · QT. · REFERENCIA / PN · CRITICIDADE ·
N. EMPRESAS DO ITEM.

Ordenada por empresa (maior número de itens primeiro) e, dentro dela, por número
de item. Linhas coloridas pela categoria do item.

**A aba cobre todos os itens do pregão, não só os que têm fornecedor.** Item cuja
única fonte é OM entra com TIPO `OM DA MB`; item sem fonte nenhuma entra com
RAZÃO SOCIAL `SEM FONTE COMERCIAL` e TIPO `SEM FONTE`. Ambos recebem fundo
`EFEBE9` e `N. EMPRESAS DO ITEM` igual a zero, para não serem confundidos com
fornecedor na hora do disparo. Logo: itens distintos na aba CARTEIRA = total de
itens da aba ITENS.

## Aba COBERTURA

Visão agregada por categoria do mesmo cruzamento da aba CARTEIRA. Uma linha por categoria, na ordem da taxonomia, com o preenchimento claro da cor
da categoria. É a visão categoria → empresas.

CATEGORIA · ITENS · QT. TOTAL · EMPRESAS · COBERTURA · ITENS SEM EMPRESA ·
EMPRESAS QUE ATENDEM (no formato `RAZAO SOCIAL (n); RAZAO SOCIAL (n)`, ordenado
por número de itens).

A célula COBERTURA usa formato percentual e fica em **negrito vermelho quando
abaixo de 100%** — é o gatilho visual que separa o que vai para disparo de e-mail
do que vai para pesquisa web. Itens órfãos são listados por número, para poderem
ser copiados direto.

## Aba FORNECEDORES

Visão agregada por empresa do mesmo cruzamento da aba CARTEIRA. Uma empresa por linha, ordenada por número de itens (decrescente). É a base do
disparo dos pedidos de cotação.

CODEMP · RAZÃO SOCIAL · TIPO · E-MAIL · N. ITENS · QT. TOTAL · CATEGORIAS
ATENDIDAS (no formato `CATEGORIA (n); CATEGORIA (n)`) · ITENS DO PREGÃO (lista de
números).

Linhas cujo TIPO não seja EMPRESA recebem fundo `EFEBE9`, para que OM e
cadastros provisórios não sejam confundidos com fornecedor na hora do disparo.

## Aba MATRIZ

Categoria (linhas) × 25 maiores fornecedores (colunas), com a quantidade de
itens na interseção. Célula vazia quando não há relação. A intensidade do
preenchimento acompanha o volume: tom mais forte acima de 9 itens. Serve para
enxergar de relance qual empresa cobre qual família inteira.

## Aba REVISAR

Todo item cuja confiança não seja ALTA, ordenado pela confiança. Cabeçalho em
`8D6E63`; itens de confiança BAIXA com fundo `FFF3E0`.

ITEM · N. ESTOQUE · NOMENCLATURA · ITEM NAME (INC) · CATEGORIA SUGERIDA ·
ORIGEM · CONFIANCA · OBSERVACAO.

Esta aba é o contrato de honestidade da skill: tudo que não foi resolvido de
forma determinística aparece aqui, mesmo já tendo recebido uma categoria
provável na aba ITENS.

## Cores

Cada categoria tem uma cor forte definida em `references/taxonomia.json`, usada
em texto e em cabeçalhos. O preenchimento das linhas é essa mesma cor clareada
em 86% (função `tint` do gerador) — o texto preto continua legível e a planilha
permanece imprimível em preto e branco sem perder informação, já que a coluna
CATEGORIA repete o dado em texto.
