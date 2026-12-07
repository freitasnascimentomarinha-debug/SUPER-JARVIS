---
name: catalogacao-pi-codemp
description: "Gera o Relatório de Catalogação (.xlsx, 8 abas) cruzando o cadastro de empresas por item (nº de estoque x código do fornecedor, extraído da aba do modelo de proposta do processo de cotação do órgão) com as propostas apresentadas. Use sempre que o usuário pedir para verificar catalogação de itens, cruzar nº de estoque com código do fornecedor, saber quais empresas cadastradas forneceram ou não forneceram um item, identificar fornecedores que cotaram sem estar cadastrados no material, apurar itens sem fornecedor ou avaliar cobertura cadastral de processo licitatório de sobressalentes. Use também para o resumo por empresa: os itens que cada cadastrada deixou de cotar e os itens que cada fornecedor cotou sem estar catalogado. Também quando mencionar 'empresa cadastrada', 'código do fornecedor', 'cadastro do item', 'catalogação', 'quem está cadastrado no item' ou divergências entre cadastro e proposta. Consome o quotes.json produzido na etapa de pesquisa de preços."
---

# Catalogação — Cadastro de Material versus Proposta Recebida

Produz um `.xlsx` de 8 abas que responde, item a item: quem está cadastrado,
quem forneceu, quem estava cadastrado e não forneceu, quem forneceu sem estar
cadastrado, e qual a situação final do item. Duas abas invertem o eixo e resumem
o mesmo cruzamento **por empresa**, com a relação dos itens em lista compacta
(`EMPRESA (CÓDIGO): 1,3,40,102`).

## Entradas

| Entrada | Obrigatória | Onde obter |
|---|---|---|
| Planilha-modelo **em branco** do órgão (`.xlsx`) | Sim | Anexo do e-mail institucional de pedido de cotação. É ela que traz o cadastro por item. |
| `quotes.json` | Sim | Saída da etapa de pesquisa de preços (passo 4). Formato: `[{item, fornecedor, valor_unitario, ...}]` |
| Mapa fornecedor → código do fornecedor (`.json`) | Sim | Montado a mão nesta skill — ver passo 3. |
| `manifestacoes.json` / `leitura.json` | Opcionais | Enriquecem a aba Resumo — ver passo 4. |

Sem `quotes.json`, rode antes a etapa de pesquisa de preços.

## Onde o cadastro mora (leia antes de programar qualquer coisa)

O cadastro **não** está na aba de resumo da cotação. A aba de resumo tem apenas uma
coluna `EMPRESA CADASTRADA` com **uma** razão social por linha e **nenhum
código de fornecedor**. O cadastro completo está na **aba do modelo de proposta**, dentro do
bloco de cada item, em uma minitabela com o cabeçalho:

```
(*) | RAZÃO SOCIAL | EMAIL | CÓDIGO DO FORNECEDOR | REFERÊNCIA
```

Um item pode ter várias empresas cadastradas, e a mesma empresa pode aparecer
duas vezes no mesmo item com referências diferentes (part numbers distintos do
mesmo fabricante) — deduplique por código do fornecedor ao contar empresas, mas preserve as
referências.

**A aba do modelo de proposta é a fonte da verdade sobre o universo de itens.** Ela costuma ter mais
itens que a aba de resumo: num processo de exemplo (fictício), o modelo tinha 120 itens e o resumo apenas 115 —
5 itens (nº de estoque 100001, 100002, 100003, 100004, 100005) existiam somente no modelo de proposta. Um fornecedor que
preenchesse apenas a aba de resumo jamais os veria. **Sempre confira essa diferença e
reporte-a ao usuário** — é achado de catalogação, não detalhe técnico.

## Passo a passo

### 1. Extrair o cadastro

A planilha-modelo pode chegar com as abas renomeadas para `Plan1`, `Plan2`, `Plan3` quando o usuário exporta somente a aba do modelo. **Não dependa do nome da aba.**

O `extract_cadastro.py` localiza a aba do MODELO DE PROPOSTA procurando o cabeçalho estrutural da linha de títulos, contendo pelo menos:

```text
ITEM | NÚMERO DE ESTOQUE | ... | NOMENCLATURA
```

O nome `MODELO DE PROPOSTA` permanece como **fallback** para versões que preservam o nome original.

```bash
python3 scripts/extract_cadastro.py <modelo_em_branco.xlsx> cadastro.json
```

Produz `[{item, n_estoque, descricao, empresas:[{razao_social, email, codigo_fornecedor, referencia}]}]`
e imprime o ranking de empresas por número de itens cadastrados.

### 2. Obter as cotações

Use o `quotes.json` da etapa de pesquisa de preços. Cada registro precisa de
`item` e `fornecedor` (o nome exatamente como está lá).

### 3. Montar o mapa fornecedor → código do fornecedor (feito à mão, sempre)

```json
{
  "EXEMPLO ENGENHARIA S.A.": "AAA00",
  "FICTÍCIA MOTORES IND. E COM. LTDA": "BBB11",
  "EMPRESA SEM CADASTRO COMERCIAL LTDA": null
}
```

`null` significa: apresentou proposta e **não tem código de fornecedor em nenhum item** do
processo. **Nunca case por similaridade automática de razão social.** Razões
sociais divergem entre o cadastro e a assinatura do e-mail ("FICTÍCIA MOTORES
INDUSTRIA E COMERCIO LTDA" no cadastro, "Fictícia Motores" no e-mail). Confirme por **e-mail do cadastro, CNPJ ou domínio** e, na dúvida real,
pergunte ao usuário antes de mapear — um código errado inverte a conclusão do
item. Ver `references/mapeamento_fornecedores.md`.

Inclua no mapa também as empresas que responderam sem cotar, se quiser
registrá-las na aba de empresas via `manifestacoes.json`.

### 4. Cruzar e gerar

```bash
python3 scripts/cruzamento.py cadastro.json quotes.json map.json cruzamento.json
python3 scripts/build_catalogacao.py cadastro.json quotes.json map.json \
    cruzamento.json Relatorio_Catalogacao_<PROCESSO>.xlsx "<PROCESSO>"
python3 recalc.py Relatorio_Catalogacao_*.xlsx  # script de recálculo de fórmulas da planilha
```

Dois arquivos opcionais são lidos do diretório de trabalho:

- `manifestacoes.json` — `{"CÓDIGO": "Sim — apresentou proposta (dd/mm/aaaa)"}`.
  Use para registrar quem respondeu sem cotar (dúvida, recusa), que de outro
  modo apareceria como "não se manifestou".
- `leitura.json` — lista de frases que você escreve para a seção LEITURA do
  Resumo. **Escreva-as você, com os números deste processo**; não reaproveite
  as de um processo anterior.

### 5. Situação final — as sete categorias

A classificação é hierárquica e deterministicamente calculada em
`cruzamento.py`. A ordem importa:

1. `SEM EMPRESA CADASTRADA` (com ou sem proposta)
2. `NENHUMA CADASTRADA FORNECEU — item sem proposta`
3. `NENHUMA CADASTRADA FORNECEU — atendido somente por fornecedor não cadastrado`
4. `COBERTURA PARCIAL — parte das cadastradas forneceu` (+ fornecedor não cadastrado)
5. `COBERTURA TOTAL das cadastradas + fornecedor não cadastrado`
6. `COBERTURA TOTAL — todas as cadastradas forneceram`

**Armadilha já cometida:** ao decidir se houve "cobertura parcial", compare
apenas os códigos que **estão no cadastro daquele item**
(`forn_cad = forn_cods & cad_cods`). Um fornecedor cadastrado em outros itens
mas não naquele não conta como cobertura — sem essa interseção, itens atendidos
só por quem não está cadastrado no item aparecem indevidamente como cobertura
parcial.

### 6. As duas visões resumidas por empresa

As abas `Catalogação por Item`, `Fornecedores sem Código` e `Itens Cadastrados
sem Proposta` são **orientadas ao item** — uma linha por item. Elas respondem
"o que aconteceu neste item". As duas abas de resumo invertem o eixo e
respondem **"o que aconteceu com esta empresa"**, uma linha por empresa, com a
lista dos números de item separados por vírgula:

```
EXEMPLO ENGENHARIA S.A. (AAA00): 1,3,8,9,13,17,23,24,25,26,29,32,36,37,38,44,45,50
```

- **Itens Não Cotados por Empresa** — a empresa está no cadastro do item e não
  apresentou proposta. Serve para consulta dirigida: um único e-mail por
  empresa, já com a relação dos itens dela que ficaram descobertos, em vez de
  varrer o relatório item a item. Empresas que cotaram **todos** os seus itens
  não aparecem (a lista ficaria vazia). Linha em vermelho = a empresa não cotou
  nenhum item seu; amarelo = cotou parte.
- **Cotados sem Catalogação** — a empresa apresentou proposta para itens em que
  **não** consta do cadastro. Serve para instruir a atualização cadastral no
  sistema de cadastro de material: é a prova documental de que o mercado fornece o material sem que
  o cadastro registre. A coluna "Destes, em itens sem qualquer cadastro" separa
  os itens órfãos (ninguém cadastrado) dos itens em que há cadastro, só que de outras
  empresas — o primeiro caso é inclusão inicial, o segundo é complementação.

Regras de contagem (não improvise outras):

- Os itens listados são o **número do item** da aba do modelo (coluna ITEM), não o nº de estoque.
  Ordenados em ordem crescente, separados por vírgula sem espaço.
- "Não cotou" se apura por interseção: `itens_cadastrados − (itens_cotados ∩
  itens_cadastrados)`. Um item que a empresa cotou mas em que não é cadastrada
  **não** abate a lista de não cotados — ele pertence à outra tabela.
- Empresas sem código em nenhum item aparecem apenas em `Cotados sem
  Catalogação`, com o rótulo `SEM CÓDIGO`, e todos os seus itens cotados entram
  na lista.
- O agrupamento é por código do fornecedor quando existe; nomes diferentes na assinatura do
  e-mail que mapeiam para o mesmo código viram uma linha só, com os nomes
  concatenados por ` / `.
- A última coluna de cada aba já traz a linha pronta no formato
  `EMPRESA (CÓDIGO): itens`, para copiar direto em ofício ou despacho.

### 7. Autoverificação antes de entregar

- [ ] Soma das categorias de situação == total de itens da Aba2
- [ ] Toda empresa do `quotes.json` está no mapa (nenhuma caindo em `None` por esquecimento)
- [ ] Empresas que cotaram e são cadastradas: conferir item a item se cotaram todos os seus itens cadastrados; um "cadastrada que não forneceu" é um achado que merece destaque no texto
- [ ] Recalc com `total_errors: 0`
- [ ] Diferença aba de resumo x aba do modelo apurada e relatada
- [ ] Em `Itens Não Cotados por Empresa`: para cada linha, `Itens Cadastrados − Itens Cotados == Itens NÃO Cotados`, e a lista tem exatamente esse número de elementos
- [ ] Em `Cotados sem Catalogação`: nenhum item da lista de uma empresa com código consta do cadastro daquele item para aquele código (se constar, o mapa fornecedor→código está errado)
- [ ] Toda empresa da aba `Fornecedores sem Código` aparece em `Cotados sem Catalogação`, e vice-versa — são a mesma população em eixos diferentes

## Abas do relatório

| Aba | Conteúdo |
|---|---|
| Resumo | Números gerais, distribuição das situações com cores, e a LEITURA que você escreveu |
| Catalogação por Item | Uma linha por item com as sete colunas pedidas; filtro automático ligado |
| Empresas Cadastradas | Por código do fornecedor: itens cadastrados, itens cotados, % cotado, manifestação, situação |
| **Itens Não Cotados por Empresa** | Resumo invertido: uma linha por empresa cadastrada com a lista compacta dos itens dela que ficaram sem proposta |
| **Cotados sem Catalogação** | Resumo invertido: uma linha por fornecedor com a lista compacta dos itens que ele cotou sem constar do cadastro do item |
| Fornecedores sem Código | Itens em que alguém cotou sem estar cadastrado — base para atualização cadastral no sistema de cadastro de material |
| Itens Cadastrados sem Proposta | Empresas com código que não responderam — base para consulta dirigida na próxima rodada |
| Itens sem Empresa Cadastrada | Itens órfãos de cadastro |

## Como interpretar o resultado

A pergunta que o relatório responde de verdade não é "quem falhou", e sim **onde
o cadastro do material diverge da realidade do mercado**. Três padrões
costumam aparecer:

- **Cadastrada ausente.** Empresa com código em muitos itens que não responde a
  nenhuma rodada. Se concentra grande parte do processo (num exemplo fictício, uma única empresa
  cobria cerca de 40% dos itens), é o maior risco isolado — vale consulta
  dirigida antes de concluir que não há mercado.
- **Fornecedor de fato sem código.** Empresa que cota dezenas de itens sem
  constar de nenhum cadastro. É candidata natural a inclusão cadastral, e
  enquanto isso não ocorre a pesquisa fica dependente de quem o sistema não
  reconhece.
- **Cadastro desatualizado no item.** Empresa cadastrada em alguns itens que cota
  outros correlatos em que não figura. Indica que o cadastro do material ficou
  para trás em relação à linha de produtos dela.

Relacione o resultado ao art. 23 da Lei nº 14.133/2021 (demonstração do esforço
de pesquisa) e à IN SEGES/ME nº 65/2021 quando o usuário for instruir processo.

## Aprendizado incremental

Casos novos de casamento fornecedor ↔ código do fornecedor vão para
`references/mapeamento_fornecedores.md`. Peculiaridades de layout da planilha do
órgão vão neste SKILL.md.
