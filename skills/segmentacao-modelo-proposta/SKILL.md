---
name: segmentacao-modelo-proposta
description: "Processa um Modelo de Proposta (.xlsx) de pregão eletrônico — centenas de itens com tabela de características e lista de fontes cadastradas — e gera a Planilha de Segmentação (.xlsx) e a Carteira de Fornecedores (carteira.json): classifica cada item em uma categoria de material (fixadores, vedação, rolamentos, óleos, elétricos etc.), colore a planilha por categoria, soma itens e unidades de cada categoria e identifica quais empresas fornecem os itens de cada categoria, com percentual de cobertura e itens sem fornecedor cadastrado. Use sempre que o usuário enviar um Modelo de Proposta (.xlsx) ou pedir para segmentar, categorizar itens, agrupar por família de material, colorir por categoria, montar carteira de fornecedores, ver a cobertura de fornecedores ou saber quais empresas fornecem cada categoria de um processo de compra. Também use para reprocessar um modelo após ajustes na taxonomia ou correções de categoria."
---

# Segmentação do Modelo de Proposta — Categorização de Itens e Carteira de Fornecedores

Pipeline para transformar o Modelo de Proposta — documento de centenas de itens,
com células mescladas, tabela de características por item e lista de fontes
cadastradas — em dois entregáveis:

1. **Planilha de Segmentação** (`.xlsx`) — itens classificados por categoria de
   material e coloridos por ela, com quantidade de itens e de unidades por
   categoria e criticidade de mercado de cada item. Na aba ITENS, cada item traz
   as empresas aptas com **código do fornecedor, e-mail e referência/PN alinhados
   linha a linha**; a aba **CARTEIRA** abre o mesmo dado em uma linha por par
   item × empresa, pronta para filtrar por código do fornecedor e montar o pedido
   de cotação. Completam o arquivo a aba de **cobertura** (categoria → empresas,
   % de cobertura e itens órfãos), a de fornecedores com os itens que cada empresa
   atende, a matriz categoria × fornecedor e a de revisão.
2. **Carteira de Fornecedores** (`carteira.json`) — o mesmo cruzamento em formato
   legível por máquina, nos dois sentidos (`por_categoria` e `por_empresa`), para
   automatizar a montagem dos pedidos de cotação. É complemento da planilha, nunca
   substituto: **toda informação da carteira também vive dentro do `.xlsx`**, na
   aba CARTEIRA.

Esta skill roda **antes** do disparo dos pedidos de cotação, e responde a uma
pergunta: quais empresas servem para quais itens deste processo de compra. O
processamento das respostas dos fornecedores é outra etapa (pesquisa de preços),
fora do escopo desta skill.

Consulte `references/metodologia.md` para o detalhamento completo (marcadores de
leitura, cascata de classificação, NCB × FSC, tratamento das fontes). Consulte
`references/correcoes_categorizacao.json` ANTES de classificar — é a memória de
correções já validadas pelo usuário. Este SKILL.md cobre o fluxo operacional.

## Entradas esperadas

| Entrada | Obrigatória | Descrição |
|---|---|---|
| Modelo de Proposta `.xlsx` | Sim | Documento do órgão comprador, um bloco por item |
| Nº do processo | Não | Extraído do cabeçalho (`PREGÃO NNNNN/AAAA`) quando não informado |
| NSN de 13 dígitos | Não | Se houver exportação do sistema de catalogação, grave no campo `numero_estoque` — o nível FSC da cascata passa a classificar oficialmente, sem heurística |

## Princípio de eficiência (leia antes de começar)

**Script determinístico primeiro, julgamento seu depois.** Os três scripts de
`scripts/` resolvem tudo que é mecânico — leitura dos blocos, cascata, contagens,
planilha. Reserve sua capacidade de julgamento para o que sobrar na aba REVISAR.
Não reescreva do zero o que os scripts já fazem, e não classifique item por item
"no olho": além de lento, reintroduz erros já resolvidos e perde a rastreabilidade
da origem da decisão.

## Passo a passo

### 1. Ler o modelo

```bash
python3 scripts/parse_modelo_proposta.py \
  --modelo Modelo_de_Proposta_<PROCESSO>.xlsx --out itens.json
```

O script informa quantos itens saíram sem ITEM NAME (INC) e quantos sem nenhuma
fonte cadastrada. Guarde esses dois números: são o tamanho do trabalho manual que
virá depois. Schema da saída em `references/exemplo_item.json`.

### 2. Classificar

```bash
python3 scripts/classificar_itens.py --itens itens.json --out itens_classificados.json
```

A cascata resolve cada item pela primeira regra que casar, gravando a origem:
`CORRECAO` (memória do usuário) → `FSC` (NSN de 13 dígitos) → `INC` (ITEM NAME
da tabela de características) → `NOMENCLATURA_PT` (nome em português) →
`NENHUMA` (vai para REVISAR).

O script imprime a distribuição por categoria com **itens e unidades**, a origem
das decisões e a criticidade de mercado. Confira antes de seguir: uma categoria
inesperadamente grande costuma ser padrão genérico demais na taxonomia.

### 3. Montar a carteira de fornecedores

```bash
python3 scripts/build_carteira.py --itens itens_classificados.json --out carteira.json
```

Responde à pergunta central da skill: **quais empresas fornecem os itens de cada
categoria**. O script imprime, por categoria, quantas empresas atendem, o
percentual de cobertura e quantos itens ficaram sem nenhuma empresa. Categoria com
cobertura abaixo de 100% é trabalho de pesquisa complementar na web, não de
disparo de e-mail — separe as duas listas antes de seguir.

Use `por_empresa` do `carteira.json` para montar uma mensagem por empresa com
exatamente os itens dela, e `por_categoria[...]["itens_sem_empresa"]` como entrada
da pesquisa complementar de fornecedores na web.

### 4. Gerar a Planilha de Segmentação

```bash
python3 scripts/build_planilha_segmentacao.py \
  --itens itens_classificados.json --out Segmentacao_<PROCESSO>.xlsx
```

Recalcule as fórmulas do arquivo gerado (por exemplo, com o script de recálculo
de fórmulas da sua skill de planilhas) e confirme que não houve erros. Sem o
recálculo, as fórmulas da aba RESUMO voltam vazias em alguns leitores.

### 5. Autoverificação (obrigatória, antes de entregar)

Checklist — rode sobre a planilha pronta e corrija ou sinalize antes de seguir:

- [ ] O TOTAL da aba RESUMO é igual ao número de linhas da aba ITENS
- [ ] Nenhuma unidade interna do órgão aparece com TIPO `EMPRESA` na aba FORNECEDORES
- [ ] Todo item com ORIGEM CLASSIF. diferente de `CORRECAO`/`FSC`/`INC` aparece também na aba REVISAR
- [ ] Nenhuma categoria concentra mais de ~40% dos itens sem explicação (sinal de padrão genérico demais na taxonomia)
- [ ] Nenhum item com fornecedor listado e `N. EMPRESAS` igual a zero (só é legítimo quando a única fonte é unidade interna)
- [ ] A soma de QT. TOTAL bate com a soma da coluna G da aba ITENS
- [ ] Na aba COBERTURA, toda categoria com cobertura < 100% tem os itens órfãos listados
- [ ] O total de itens órfãos da aba COBERTURA é igual ao de itens SEM FONTE COMERCIAL do RESUMO
- [ ] O arquivo `.xlsx` existe, tem as 7 abas e as linhas da aba ITENS estão coloridas por categoria
- [ ] Na aba ITENS, toda linha com empresa tem código do fornecedor, E-MAIL e PN com a mesma quantidade de linhas dentro da célula (alinhamento K/L/M/N)
- [ ] A aba CARTEIRA cobre todos os itens do processo: itens distintos nela = linhas da aba ITENS
- [ ] Toda linha da aba CARTEIRA com TIPO `EMPRESA` tem código do fornecedor e razão social preenchidos

### 6. Entregar

Copie a planilha e a carteira para a pasta de saída do usuário. Nomeie como
`Segmentacao_<PROCESSO>.xlsx` e `Carteira_<PROCESSO>.json`; sem número de
processo, use `Segmentacao_Modelo_Proposta.xlsx` e `Carteira_Fornecedores.json`.

Relate ao usuário, nesta ordem: total de itens e distribuição por categoria
(itens e unidades); as categorias com cobertura incompleta e quantos itens órfãos
cada uma tem; quantos ficaram em REVISAR; quantos estão **sem fonte
comercial** — são os que exigirão pesquisa complementar na web; e quantos são
monofonte, por ser o dado que sustenta análise de risco de fracasso do certame e
de direcionamento de marca.

## Regras fixas (não alterar sem o usuário pedir)

- **O entregável obrigatório é a planilha `.xlsx`.** Toda execução termina com o
  arquivo gerado, recalculado e apresentado. Nunca encerrar entregando apenas o
  `carteira.json`, apenas um resumo em texto ou apenas os números impressos pelos
  scripts — o JSON é insumo de máquina e complemento da planilha, jamais
  substituto dela.
- **A planilha sai sempre colorida por categoria**, com as 7 abas do
  `references/layout_planilha.md`: RESUMO, ITENS, CARTEIRA, COBERTURA,
  FORNECEDORES, MATRIZ e REVISAR. Planilha sem cor ou com abas faltando é
  execução incompleta, mesmo que os números estejam certos.
- **Nenhum dado de empresa fica só no JSON.** Razão social, código do fornecedor,
  e-mail e referência/PN de cada empresa apta aparecem na planilha, no item a que
  pertencem — na aba ITENS (colunas alinhadas) e na aba CARTEIRA (uma linha por
  par). Entregar a planilha sem esses campos é execução incompleta.
- Nunca alterar o Modelo de Proposta original — a skill apenas lê o arquivo.
- Nunca inventar empresa, e-mail, código de fornecedor ou referência/PN que não
  conste do modelo. Item sem fonte sai como `SEM FONTE COMERCIAL`, e isso é uma
  informação útil, não uma falha a ser preenchida.
- Nunca classificar por adivinhação silenciosa: item resolvido por nomenclatura em
  português ou por julgamento seu **sempre** vai para a aba REVISAR, com a origem
  gravada.
- Nunca tratar unidades internas do órgão comprador como fornecedor, nem no cálculo
  de criticidade nem na aba FORNECEDORES.
- Sempre gravar fórmulas de Excel (`COUNTIF`, `SUMIF`, `SUM`) nas contagens do
  RESUMO, nunca valores calculados em Python.
- Os 2 primeiros dígitos do número de estoque são o NCB (país codificador), não a
  categoria. Nunca agrupe itens por eles.

## Aprendizado incremental

Cada vez que o usuário corrigir a categoria de um item, registre a decisão em
`references/correcoes_categorizacao.json` (formato descrito lá) — ela passa a ter
prioridade absoluta sobre a cascata, em todos os processos futuros. Vocabulário
novo (um sinônimo de material, um termo em francês) vai para o campo `inc` ou
`pt` da categoria já existente em `references/taxonomia.json`; criar categoria
nova é exceção, e **reordenar a lista exige reprocessar um modelo conhecido**,
porque a primeira categoria que casa vence e itens migram em silêncio. Problemas
de layout da planilha vão para `references/layout_planilha.md`. O objetivo: o
próximo modelo já nasce classificado corretamente.
