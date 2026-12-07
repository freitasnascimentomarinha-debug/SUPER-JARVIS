# Metodologia de Segmentação — Modelo de Proposta de Pregão

**Escopo:** define a metodologia que orienta a leitura de um Modelo de Proposta
(`.xlsx`) de pregão eletrônico e sua conversão na **Planilha de Segmentação**, na
qual cada item é classificado em uma categoria de material, contado em quantidade
e cruzado com as empresas cadastradas naquele item.

Este arquivo é referência de processo. O `SKILL.md` cobre o fluxo operacional
passo a passo; aqui está o porquê de cada decisão.

---

## 1. Entradas

| Entrada | Obrigatória | Descrição |
|---|---|---|
| Modelo de Proposta `.xlsx` | Sim | Documento gerado pelo órgão comprador, com um bloco por item |
| Nº do processo | Não | Extraído do cabeçalho (`PREGÃO NNNNN/AAAA`) quando não informado |
| Tabela de NSN completo | Não | Se existir exportação do sistema de catalogação com o NSN de 13 dígitos, o nível FSC da cascata passa a resolver quase tudo — ver seção 3.1 |

---

## 2. Etapa 1 — Leitura do modelo

O arquivo é uma sequência de blocos, um por item, sempre na mesma ordem interna,
mas com **tamanho variável**: há blocos com dezenas de linhas de características
e blocos sem nenhuma. Por isso o parser navega por marcadores, nunca por posição
fixa de linha.

| Ordem | Marcador de reconhecimento | Conteúdo |
|---|---|---|
| 1 | col. A = número **e** col. B = 6–13 dígitos | ITEM · N. ESTOQUE · NOMENCLATURA (col. D) · U.F. (col. H) · QT. (col. I) · PRAZO (col. J) |
| 2 | texto solto em col. B, sem col. A | observação: PN, aplicação a equipamento, código de qualidade, meio |
| 3 | col. B = `LOCAL DE ENTREGA` | local de entrega, em col. D |
| 4 | col. F = `DESCRIÇÃO CARACTERÍSTICA` | abre a tabela de características: código (col. C) · descrição (col. F) · resposta (col. I) |
| 5 | col. C = `RAZÃO SOCIAL` | abre a lista de fontes: razão social (C) · e-mail (F) · código do fornecedor (I) · referência/PN (J) |
| 6 | col. B = `MARCA` | fecha o bloco; a linha seguinte é campo do licitante |

Linhas de `--------------------` são separadores visuais e devem ser ignoradas.

**Armadilhas conhecidas:**

- **Tudo é texto**, inclusive número do item e quantidade. `openpyxl` devolve
  strings — nunca compare com inteiros.
- O caractere `_x000D_` aparece dentro de células multilinha e precisa ser
  removido na normalização.
- O arquivo tem dezenas de milhares de células mescladas. Ler com
  `read_only=True` e por linha, nunca por coordenada.

---

## 3. Etapa 2 — Classificação em cascata

Cada item é classificado pela **primeira regra que resolver**, e a origem da
decisão fica gravada na planilha. Essa rastreabilidade é o que permite ao usuário
confiar no resultado sem reconferir todos os itens na mão.

### 3.1 Nível FSC (determinístico)

Os 4 primeiros dígitos do NSN de 13 dígitos são a **Federal Supply Class**: 3110
rolamentos, 5305 parafusos, 5330 vedação, 9150 óleos e lubrificantes. É a
classificação oficial e dispensa heurística.

**O Modelo de Proposta não traz o NSN completo.** O campo "NÚMERO DE ESTOQUE" vem
com 9 dígitos, ou seja, é o **NIIN**. Os 2 primeiros dígitos são o **NCB**, código
do país codificador (por exemplo, 00/01 para Estados Unidos, 12 para Alemanha,
14 para França, 19 para Brasil, 99 para Reino Unido).

Agrupar por esses dígitos separa por origem de codificação, não por tipo de
material — **nunca use o NCB como categoria**. Se um dia houver exportação do
sistema de catalogação com o NSN de 13 dígitos, basta gravá-lo no campo
`numero_estoque` que o nível FSC assume sozinho, sem mudar código.

### 3.2 Nível INC (a chave real disponível hoje)

O **ITEM NAME** está dentro da tabela de características, na linha cujo código é
`NAME`. É nomenclatura padronizada do Federal Catalog System, em inglês, com
vocabulário controlado. Em modelos típicos cobre mais de 90% dos itens.

### 3.3 Nível NOMENCLATURA_PT (fallback)

O nome em português existe em 100% dos itens, mas com sinonímia pesada: muitos
valores distintos para os mesmos itens, com "ANEL O" e "O-RING" convivendo e
vários rótulos diferentes para parafuso. Por isso é fallback, nunca chave
primária. Inclui termos em francês e inglês, que aparecem em itens codificados
no exterior (`RESSORT,PLAT`, `PEALABLE SHIM`, `CLAPET`, `OPERCULE`).

### 3.4 Ordem das categorias

A taxonomia é uma **lista ordenada**, não um dicionário: a primeira categoria cujo
padrão casar vence. As específicas precedem as genéricas, senão `VALVE,POPPET,ENGINE`
cairia em VÁLVULAS em vez de MOTOR, e `RING,PISTON` cairia em CALÇOS em vez de MOTOR.
Ao reordenar, reprocesse um modelo já conhecido e compare — itens migram em silêncio.

### 3.5 Critério de agrupamento

A categoria agrupa **por mercado que atende**, não por forma da peça. Por isso
`WASHER,SEAL` e `ARRUELA VEDACAO` vão para VEDAÇÃO, enquanto `WASHER,FLAT`,
`WASHER,LOCK` e `WASHER,KEY` vão para FIXADORES. Separar "arruela" como categoria
própria quebraria o agrupamento por fornecedor, que é a finalidade da skill.

---

## 4. Etapa 3 — Cruzamento com as empresas

### 4.1 Deduplicação

A mesma empresa aparece mais de uma vez no mesmo item quando há mais de um part
number. Consolidar por código do fornecedor antes de qualquer contagem.

### 4.2 Nem toda fonte é fornecedor

| Tipo | Como identificar | Papel |
|---|---|---|
| EMPRESA | demais casos | fornecedor de fato, entra no disparo |
| UNIDADE INTERNA | razão social inicia por DIRETORIA, CENTRO, BASE, ARSENAL, COMANDO, DEPOSITO | referência técnica, **não é fonte comercial** |
| EXTERIOR/S.CAD. | código do fornecedor inicia por `#` | cadastro provisório, confirmar antes do disparo |

Contar unidade interna como fornecedor mascara itens que na prática estão sem
mercado: em modelos típicos, dezenas de itens têm como única "fonte" uma unidade
interna do órgão.

### 4.3 Criticidade de mercado

Calculada só sobre EMPRESAS distintas: `MONOFONTE` (1), `RESTRITO (2-3)`,
`MERCADO (4+)`, `SEM FONTE COMERCIAL` (0, com a marca `(SÓ INTERNA)` quando há
unidade interna).

Em processos de sobressalentes, a concentração costuma ser alta — a maioria dos
itens monofonte, pouquíssimos com mercado amplo — e é o dado que sustenta análise
de risco de fracasso do certame e de direcionamento de marca.

### 4.4 Cobertura por categoria

A categorização só se justifica se responder **quais empresas fornecem os itens de
cada categoria**. Duas medidas, que não se confundem:

- **Cobertura da categoria** = itens da categoria com ao menos uma empresa ÷ total
  de itens da categoria. Mede o quanto daquela família o cadastro atual resolve.
- **Cobertura da empresa dentro da categoria** = itens que ela atende ÷ total de
  itens da categoria. Mede se vale um pedido de cotação inteiro para ela.

O padrão típico é instrutivo: a maioria das categorias tem cobertura de 100%, e o
problema se concentra em FIXADORES e VEDAÇÃO. Ou seja, itens de mercado —
parafuso, arruela, junta — são justamente os que o cadastro cobre pior, enquanto
peças proprietárias têm fonte certa. Isso inverte a intuição de que o item raro é
o problema: o item raro tem um fabricante único e conhecido; o parafuso comum é
que fica sem ninguém cadastrado.

Consequência prática: categoria com cobertura < 100% se divide em duas listas —
os itens cobertos vão para o disparo de e-mails, os órfãos vão para a pesquisa
complementar de fornecedores na web. Misturar as duas atrasa o processo.

---

## 5. Aprendizado incremental

Toda vez que o usuário corrigir uma categoria, a decisão vai para
`references/correcoes_categorizacao.json` e passa a ter **prioridade absoluta**
sobre a cascata, em todos os processos seguintes. Termos novos de vocabulário vão
para `references/taxonomia.json`, no campo `inc` ou `pt` da categoria existente.
Problemas de layout da planilha vão para `references/layout_planilha.md`.

O objetivo: o próximo modelo já nasce classificado corretamente.
