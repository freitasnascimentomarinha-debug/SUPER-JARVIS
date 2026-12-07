# Armadilhas de formatação de tabelas em .docx (docx-js)

Lições aprendidas gerando o Relatório Gerencial de um processo real (exemplo anonimizado). O
módulo `scripts/report_builder.js` já resolve todas elas — leia isto antes de
escrever um gerador de docx do zero, para não reintroduzir os mesmos bugs.

## 1. Células "espremidas" (pouco espaçamento)

**Sintoma:** tabela renderiza com texto colado nas bordas da célula, difícil
de ler.

**Causa:** `margins` da `TableCell` muito pequenas (ex.: `top/bottom: 60`,
`left/right: 100` DXA).

**Correção:** usar margens generosas — `top/bottom: 160`, `left/right: 180`
DXA — e `spacing: { line: 280, lineRule: "atLeast" }` no parágrafo interno da
célula, além de altura mínima de linha (`height: { value: 420~500, rule:
"atLeast" }` na `TableRow`).

## 2. Tabela "explode" no app mobile do Google Docs (texto letra por letra)

**Sintoma:** no desktop (Word/LibreOffice) a tabela aparece normal, mas no
app do Google Docs no celular cada coluna vira larga só o suficiente pra 1
caractere, e o texto quebra verticalmente letra por letra.

**Causa raiz:** a largura das colunas só estava definida em cada `TableCell`
(`width: { size, type: WidthType.DXA }`), mas **não** no nível da tabela
(`tblGrid`). Renderizadores mais rígidos (o app mobile do Google Docs é um
deles) ignoram a largura das células quando não há uma definição de grid
consistente na tabela, e recalculam a partir do conteúdo — com resultado
quebrado em telas estreitas.

**Correção:** sempre definir `columnWidths: [...]` no construtor da `Table`,
com os mesmos valores usados nas larguras de cada célula, **e** travar
`layout: TableLayoutType.FIXED`. As duas coisas juntas — não uma ou outra.

## 3. Tabela não preenche a largura total da página

**Sintoma:** tabela visualmente menor que a área útil da página, sobrando uma
faixa em branco à direita (ou a tabela ficando levemente descentralizada).

**Causa:** a soma das larguras de coluna não bate exatamente com a largura
útil da página (largura da página menos as margens esquerda/direita). É fácil
errar isso "no olho" ao distribuir larguras manualmente (ex.: somar 9500
quando a área útil real é 9706).

**Correção:** calcular a largura útil de forma exata —
`CONTENT_WIDTH_DXA = PAGE_WIDTH_DXA - 2 * MARGIN_DXA` — e usar
`scaleWidths()` (ver `report_builder.js`) para reescalar qualquer array de
larguras "no olho" até bater exatamente com esse valor, corrigindo o
arredondamento na última coluna. Nunca escrever larguras fixas que apenas
"parecem" somar certo.

## Checklist antes de entregar um .docx com tabelas

1. `columnWidths` definido na `Table`, idêntico às larguras usadas nas células.
2. `layout: TableLayoutType.FIXED`.
3. Soma das larguras de coluna == largura útil da página (margens já descontadas).
4. Margens internas de célula generosas (não menores que ~150 DXA).
5. Renderizar com LibreOffice (`soffice.py --convert-to pdf` + `pdftoppm`) e
   **olhar** a imagem gerada antes de entregar — não confiar só na ausência de
   erros do compilador.
