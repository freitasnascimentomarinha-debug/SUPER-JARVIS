# Metodologia de Segmentação — Modelo de Proposta de Pregão

**Escopo:** define a metodologia que orienta a leitura de um Modelo de Proposta
(`.xlsx`) de pregão eletrônico da Marinha do Brasil e sua conversão na **Planilha
de Segmentação**, na qual cada item é classificado em uma categoria de material,
contado em quantidade e cruzado com as empresas cadastradas naquele item.

Este arquivo é referência de processo. O `SKILL.md` cobre o fluxo operacional
passo a passo; aqui está o porquê de cada decisão.

---

## 1. Entradas

| Entrada | Obrigatória | Descrição |
|---|---|---|
| Modelo de Proposta `.xlsx` | Sim | Documento gerado pelo COMRJ, com um bloco por item |
| Nº do processo | Não | Extraído do cabeçalho (`PREGAO NNNNN/AAAA`) quando não informado |
| Tabela de NSN completo | Não | Se existir exportação do SISMICAT/SAbM com o NSN de 13 dígitos, o nível FSC da cascata passa a resolver quase tudo — ver seção 3.1 |

---

## 2. Etapa 1 — Leitura do modelo

O arquivo é uma sequência de blocos, um por item, sempre na mesma ordem interna,
mas com **tamanho variável**: no PE 90043/2026 havia blocos com 40 linhas de
características e blocos sem nenhuma. Por isso o parser navega por marcadores,
nunca por posição fixa de linha.

| Ordem | Marcador de reconhecimento | Conteúdo |
|---|---|---|
| 1 | col. A = número **e** col. B = 6–13 dígitos | ITEM · N. ESTOQUE · NOMENCLATURA (col. D) · U.F. (col. H) · QT. (col. I) · PRAZO (col. J) |
| 2 | texto solto em col. B, sem col. A | observação: PN, aplicação a equipamento, CODEQ, meio |
| 3 | col. B = `LOCAL DE ENTREGA` | CAM de entrega, em col. D |
| 4 | col. F = `DESCRIÇÃO CARACTERÍSTICA` | abre a tabela FIIG: MRC (col. C) · descrição (col. F) · resposta (col. I) |
| 5 | col. C = `RAZÃO SOCIAL` | abre a lista de fontes: razão social (C) · e-mail (F) · CODEMP (I) · referência/PN (J) |
| 6 | col. B = `MARCA` | fecha o bloco; a linha seguinte é campo do licitante |

Linhas de `--------------------` são separadores visuais e devem ser ignoradas.

**Armadilhas conhecidas:**

- **Tudo é texto**, inclusive número do item e quantidade. `openpyxl` devolve
  strings — nunca compare com inteiros.
- O caractere `_x000D_` aparece dentro de células multilinha e precisa ser
  removido na normalização.
- O arquivo tem dezenas de milhares de células mescladas (23.319 no PE
  90043/2026). Ler com `read_only=True` e por linha, nunca por coordenada.

---

## 3. Etapa 2 — Classificação em cascata

Cada item é classificado pela **primeira regra que resolver**, e a origem da
decisão fica gravada na planilha. Essa rastreabilidade é o que permite ao usuário
confiar no resultado sem reconferir os 494 itens na mão.

### 3.1 Nível FSC (determinístico)

Os 4 primeiros dígitos do NSN de 13 dígitos são a **Federal Supply Class**: 3110
rolamentos, 5305 parafusos, 5330 vedação, 9150 óleos e lubrificantes. É a
classificação oficial e dispensa heurística.

**O Modelo de Proposta não traz o NSN completo.** O campo "NÚMERO DE ESTOQUE" vem
com 9 dígitos, ou seja, é o **NIIN**. Os 2 primeiros dígitos são o **NCB**, código
do país codificador:

| NCB | País | Itens no PE 90043/2026 |
|---|---|---|
| 19 | Brasil | 260 |
| 14 | França | 164 |
| 12 | Alemanha | 30 |
| 01 / 00 | Estados Unidos | 21 |
| 99 | Reino Unido | 17 |
| 15 | Itália | 1 |

Agrupar por esses dígitos separa por origem de codificação, não por tipo de
material — **nunca use o NCB como categoria**. Se um dia houver exportação do
SISMICAT/SAbM com o NSN de 13 dígitos, basta gravá-lo no campo `numero_estoque`
que o nível FSC assume sozinho, sem mudar código.

### 3.2 Nível INC (a chave real disponível hoje)

O **ITEM NAME** está dentro da tabela FIIG, na linha cujo MRC é `NAME`. É
nomenclatura padronizada do Federal Catalog System, em inglês, com vocabulário
controlado. No PE 90043/2026 cobria 92% dos itens: 127 valores distintos para 494
itens.

### 3.3 Nível NOMENCLATURA_PT (fallback)

O nome em português existe em 100% dos itens, mas com sinonímia pesada: 207
valores distintos para os mesmos 494 itens, com "ANEL O" e "O-RING" convivendo e
cinco rótulos diferentes para parafuso. Por isso é fallback, nunca chave primária.
Inclui termos em francês e inglês, que aparecem em itens codificados no exterior
(`RESSORT,PLAT`, `PEALABLE SHIM`, `CLAPET`, `OPERCULE`).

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
number (no PE 90043/2026, a Rolls-Royce constava duas vezes no item 3, com duas
referências). Consolidar por CODEMP antes de qualquer contagem.

### 4.2 Nem toda fonte é fornecedor

| Tipo | Como identificar | Papel |
|---|---|---|
| EMPRESA | demais casos | fornecedor de fato, entra no disparo |
| OM DA MB | razão social inicia por DIRETORIA, CENTRO, BASE, ARSENAL, COMANDO, DEPOSITO | referência técnica, **não é fonte comercial** |
| EXTERIOR/S.CAD. | CODEMP inicia por `#` | cadastro provisório, confirmar antes do disparo |

Contar OM como fornecedor mascara itens que na prática estão sem mercado: no PE
90043/2026 eram 52 itens cuja única "fonte" era a DEN ou a DSAM.

### 4.3 Criticidade de mercado

Calculada só sobre EMPRESAS distintas: `MONOFONTE` (1), `RESTRITO (2-3)`,
`MERCADO (4+)`, `SEM FONTE COMERCIAL` (0, com a marca `(SO OM)` quando há OM).

No PE 90043/2026: 408 monofonte, 31 restrito, 2 mercado, 53 sem fonte comercial;
83 fontes distintas, das quais as 10 maiores cobriam 446 dos 494 itens.
Concentração dessa ordem é o padrão em sobressalentes navais, não exceção — e é o
dado que sustenta análise de risco de fracasso do certame e de direcionamento de
marca.

### 4.4 Cobertura por categoria

A categorização só se justifica se responder **quais empresas fornecem os itens de
cada categoria**. Duas medidas, que não se confundem:

- **Cobertura da categoria** = itens da categoria com ao menos uma empresa ÷ total
  de itens da categoria. Mede o quanto daquela família o cadastro atual resolve.
- **Cobertura da empresa dentro da categoria** = itens que ela atende ÷ total de
  itens da categoria. Mede se vale um pedido de cotação inteiro para ela.

O padrão observado no PE 90043/2026 é instrutivo: 12 das 14 categorias tinham
cobertura de 100%, e o problema inteiro estava concentrado em FIXADORES (73%, com
49 itens órfãos) e VEDAÇÃO (97%, 4 órfãos). Ou seja, itens de mercado — parafuso,
arruela, junta — são justamente os que o cadastro cobre pior, enquanto peças de
motor proprietárias têm fonte certa. Isso inverte a intuição de que o item raro é
o problema: o item raro tem um fabricante único e conhecido; o parafuso comum é
que fica sem ninguém cadastrado.

Consequência prática: categoria com cobertura < 100% se divide em duas listas —
os itens cobertos vão para o disparo de e-mails, os órfãos vão para a skill
`pesquisa-web-orcamentos`. Misturar as duas atrasa o processo.

---

## 5. Aprendizado incremental

Toda vez que o usuário corrigir uma categoria, a decisão vai para
`references/correcoes_categorizacao.json` e passa a ter **prioridade absoluta**
sobre a cascata, em todos os pregões seguintes. Termos novos de vocabulário vão
para `references/taxonomia.json`, no campo `inc` ou `pt` da categoria existente.
Problemas de layout da planilha vão para `references/layout_planilha.md`.

O objetivo: o próximo modelo já nasce classificado corretamente.
