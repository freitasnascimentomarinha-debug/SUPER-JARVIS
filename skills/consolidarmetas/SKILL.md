---
name: "consolidarmetas"
description: "Consolida planilhas por OM — Antecipação de Metas e Necessidade de Recursos — em um único consolidado revisado, com aba Resumo por fórmulas. Detecta o tipo pela estrutura das colunas."
---

# Consolidarmetas — Consolidação de planilhas por OM (Metas e Recursos)

> **v2 — instalada em 07/12/2026 (piloto da fábrica de skills, aprovado pelo Marcus).**
> Skill de trabalho (COpAb): publicada no repositório SUPER-JARVIS para os colegas de trabalho (decisão do Marcus, 11/12/2026 — substitui a regra antiga de 'nunca vai para o repositório').
> A v2 mantém **todo o fluxo de Metas da v1 intacto** e acrescenta a variante
> Recursos. Nome mantido (`consolidarmetas`) — instalar por cima da v1, decisão
> do Marcus 07/12/2026. Formato de entrega de Recursos: **.ods** (decisão do
> Marcus 07/12/2026 — igual a Metas).

Trabalho recorrente do Marcus (COpAb): receber planilhas das OM, revisar o texto,
e manter **um único consolidado** com uma aba **Resumo** que soma o valor por OM
**por fórmula**. Responder em português do Brasil.

## Dois tipos de consolidação — detectar pela estrutura

O tipo é decidido **pelas colunas presentes**, nunca pelo nome do arquivo
(uma planilha chamada "Metas prontas para empenhar" pode ter conteúdo de
recursos — foi o caso da CMM em 07/12/2026).

| Tipo | Sinais (colunas presentes) | Estrutura do consolidado |
|---|---|---|
| **Metas** (Antecipação de Metas) | Meta, Meta Resumida, Justificativa, Pronto para empenhar, Data de Desembolso | 9 colunas (OM → Data de prontificação); aba de dados "Subsídios" |
| **Recursos** (Necessidade de Recursos) | OBJETO (ou DESCRIÇÃO DA META) + VALOR, **sem** colunas de Meta/Justificativa | 4 colunas (OM \| Prioridade \| Objeto \| Valor); aba de dados "Recursos" |

- Se os sinais dos dois tipos estiverem presentes, ou nenhum estiver claro,
  **perguntar uma vez ao Marcus** qual é o tipo, listando as colunas encontradas.
- As duas variantes compartilham: leitura de entradas variadas, identificação da
  OM, agrupamento por OM, ordem das OM, e o **padrão mínimo de documento**
  (obrigatório para as duas — ver seção própria).
- Cada variante mantém **o seu próprio estilo aprovado** (não unificar as
  paletas: Metas usa cinza CCCCCCC/Calibri; Recursos usa o azul da planilha
  de recursos). Não inventar paleta nova.

## Entradas possíveis (qualquer combinação, nas duas variantes)
A entrada pode ser:
- **um arquivo ou vários arquivos** (.ods/.xlsx);
- cada arquivo com **uma OM ou mais de uma OM**;
- cada arquivo com **uma aba ou várias abas** (uma aba por OM, ou várias OM na mesma aba, ou abas por assunto);
- opcionalmente um **consolidado existente** (ao qual se acrescentam as novas OM).

O **destino é sempre o mesmo**: um único consolidado (aba de dados + aba Resumo), independentemente de como as entradas chegaram. Não produzir um arquivo por OM, a menos que o usuário peça.

### Como ler entradas variadas
1. Para **cada arquivo**, converter `.ods`→`.xlsx` (`soffice --headless --convert-to xlsx`) e **listar todas as abas** com dimensões, mesclagens e as primeiras linhas.
2. Para **cada aba**, decidir se é aba de dados (tem cabeçalho com colunas do tipo detectado) ou não (resumo, instruções, capa, aba vazia). Ignorar as que não são dados e dizer quais foram ignoradas.
3. **Localizar o cabeçalho** de cada aba procurando os rótulos das colunas (não assumir a linha), e **mapear coluna a coluna** (a ordem e os nomes variam). Colunas ausentes ficam em branco.
4. **Identificar a OM** de cada linha, nesta ordem: valor da coluna OM (lembrar que em células mescladas só a 1ª linha guarda o nome — propagar para as linhas do bloco); se não houver coluna OM, o nome da aba; por fim o nome do arquivo ou o título da planilha. Se continuar ambíguo, perguntar uma vez (AskUserQuestion), listando as OM detectadas.
5. Ignorar linhas de total/subtotal da entrada (TOTAL, SOMA, fórmulas `=SUM`) e linhas vazias — o total é recalculado no consolidado.
6. Se a mesma OM aparecer em mais de uma aba/arquivo: **reunir tudo no mesmo bloco da OM**, sem duplicar; se houver itens idênticos (mesmo texto e valor), avisar e perguntar se mantém. Se a OM já existe no consolidado, perguntar se as novas linhas **substituem** ou **acrescentam** (quando não for evidente).
7. A **prioridade** vale dentro de cada OM: renumerar de 1..N na ordem recebida apenas se a origem não a trouxer; se trouxer, manter como veio. **Prioridade em branco é válida** (CDAM e CMM não têm prioridade na origem — não inventar número).
8. Ordem das OM no consolidado: manter a ordem já existente; novas OM entram ao final (antes do TOTAL), na ordem em que chegaram, salvo pedido diferente.

Se o usuário reenviar o consolidado, usar a versão enviada como base (ele pode ter feito edições manuais: arredondamento de valores, reordenação de linhas, renomear abas, etc.). Nunca desfazer edições dele. Se ele não reenviar, usar a última versão entregue na conversa.

---

## Variante Metas — Antecipação de Metas (fluxo da v1, intacto)

### Estrutura padrão do consolidado de Metas
Aba de dados (hoje chamada "Subsídios") — cabeçalho institucional nas linhas 1–4 (MARINHA DO BRASIL / CENTRO DE OPERAÇÕES DO ABASTECIMENTO / Antecipação de Metas 2026) e cabeçalho de colunas na linha 5:

| Col | Conteúdo |
|---|---|
| A | OM (célula mesclada por bloco de OM; só a 1ª linha guarda o nome) |
| B | Prioridade |
| C | Meta Resumida (**preencher**: resumo curto da coluna D) |
| D | Meta (texto revisado) |
| E | Valor (R$) — **sempre número** (ou fórmula numérica) |
| F | Data de Desembolso |
| G | Justificativa da Necessidade |
| H | Pronto para empenhar (Sim/Não) |
| I | Data de prontificação do processo (caso não pronto) |

Última linha: `TOTAL GERAL` (A:D mesclada) e `=SUM(E6:E<última>)` em E. Aba **Resumo** é a primeira aba.

**Detectar a estrutura real** do consolidado existente antes de escrever (linha do cabeçalho, linha do TOTAL GERAL, blocos de OM pelas células mescladas, nome da aba de dados). Não assumir números de linha fixos. Se não houver consolidado, criar do zero nesse padrão.

### Formatação (padrão aprovado pelo usuário — Metas)
- Fonte **Calibri**, tamanho padrão (11) no corpo; manter os tamanhos de título já existentes na planilha dele.
- **Cores originais**: texto preto; só a linha do subtítulo "Antecipação de Metas 2026" e o cabeçalho de colunas com fundo cinza (CCCCCC); **vermelho** apenas onde o original já tinha vermelho (preservar: linha inteira B:I ou só a justificativa, conforme a origem; ao juntar várias entradas, carregar a cor vermelha de cada célula/linha de origem). Não inventar paleta nova (nada de azul-marinho, faixas coloridas ou destaques amarelos).
- Tudo centralizado (horizontal e vertical), quebra de texto ligada, bordas finas pretas, valores com `#,##0.00` (sem "R$" na célula; o cabeçalho já diz Valor (R$)).
- Altura de linha automática (não fixar altura; limpar alturas herdadas do original).
- Impressão: paisagem, A4, **ajustar à largura (1 página de largura)**, repetir linha do cabeçalho.
- Congelar painéis opcional (`E6`).

### Revisão de texto (colunas D, G, H, I e C)
Aplicar a todas as linhas, em frases com iniciais corretas:
- Corrigir ortografia/concordância (ex.: "indispoibilidade"→"indisponibilidade", "articualda"→"articulada", "fortesventos"→"fortes ventos", "faixadas"→"fachadas", "destinada"→"destinados" quando o sujeito é plural, "contrabalanceada"→"contrabalançada", "semi-elétricas"→"semielétricas", "matéria prima"→"matéria-prima").
- Linhas todo em MAIÚSCULAS → caixa de frase, **preservando siglas** (QAV, OCMT, CTOCs, IBC, AMRJ, IAM, DOCM, CNAb, CFTV…).
- Remover espaços duplos/sobrando, quebras de linha internas, travessões soltos no fim (" - ") e padronizar ponto final em todas as justificativas e metas.
- Unidades e números: "KG/Kg"→"kg", "Ton"→"t", "und"→"un.", "02"→"2", "2500 kg"→"2.500 kg", "R$124.200,00"→"R$ 124.200,00", "55pol"→"55 polegadas" (ou 55"), "1.000L"→"1.000 L". Nomes de OM padronizados (ex.: DepSMRJ, DEPSMRJ→DepSMRJ).
- Datas: "OUT26", "OUT/26", "OUT/2026" → **MMM/AAAA** ("OUT/2026"); "Imediato" permanece.
- Colunas Sim/Não: "SIM"/"sim"→"Sim", "NÃO"→"Não". Coluna I vazia com meta pronta → "-".
- Expandir abreviações informais redundantes quando óbvio ("A REF aquisição"→"A referida aquisição"). **Não** alterar siglas/termos da Marinha que não sejam erro claro (SegOrg, MIL, NEC, CAV, ALTCRED, VISITEC…); se algo parecer erro mas for incerto (ex.: "Rede de CAV"), manter e avisar ao final.
- Não mudar o sentido nem inventar informação. Não preencher campo ausente (ex.: "Pronto para empenhar" em branco, "Data de Desembolso" não informada): deixar em branco e **avisar**.

### Coluna C — Meta Resumida
Resumo curto (até ~8 palavras) do texto da coluna D, sem ponto final, incluindo quantidade/capacidade quando ajudar ("2 empilhadeiras elétricas de 2.500 kg", "Reforma do banheiro do Cais Sul"). Sempre uma linha por meta, sem copiar o texto inteiro. Se a entrada já trouxer uma Meta Resumida, revisar a ortografia e manter o sentido.

### Valores (coluna E) — atenção
- Valor em texto ("R$ 26.316,38 (valor estimado)") → converter para número e mover a observação ("valor estimado") para a coluna D.
- **Moeda estrangeira** (ex.: "EUR 33.100,00"): não deixar texto (quebra o SUM). Converter pela **PTAX do dia** (buscar a cotação atual na web; citar data e fonte), gravar como **fórmula visível** (`=33100*5.6076`) e registrar a conversão no texto da meta ("convertido pela PTAX de DD/MM/AAAA (R$ x,xxxx)"). Avisar o usuário para trocar a taxa se houver referência oficial.
- Fórmulas já existentes (`=2*164800`, `=357770-267520`) **devem ser mantidas**.
- Ao final, conferir que **nenhuma célula de E é texto** (isso faria o SUM ignorar a meta).

### Inclusão de OM no consolidado de Metas
1. Para cada OM nova (de qualquer arquivo/aba), montar as linhas já revisadas.
2. Desmesclar a linha TOTAL GERAL, limpá-la e escrever as novas linhas logo abaixo da última OM (copiando o estilo da última linha de dados), mesclar a coluna A do bloco com o nome da OM.
3. Recriar `TOTAL GERAL` abaixo, mesclar A:D e `=SUM(E6:E<nova última>)`.
4. Preservar a cor vermelha de justificativas marcadas na origem.
5. Atualizar a aba Resumo (nova linha por OM, total e conferência).

### Aba Resumo de Metas (por fórmulas — requisito do usuário)
Cabeçalho institucional igual ao da aba de dados + subtítulo "Resumo da Antecipação de Metas 2026 – Valor Total por OM". Colunas: **OM | Quantidade de Metas | Valor Total (R$) | % do Total**. Uma linha por OM na ordem em que aparecem na aba de dados, mais `TOTAL GERAL`:
- Quantidade: `=COUNT('Subsídios'!B<ini>:B<fim>)`
- Valor: `=SUM('Subsídios'!E<ini>:E<fim>)` (intervalo do bloco da OM)
- %: `=IF($C$<total>=0,0,C<n>/$C$<total>)` com formato `0.0%`
- Total: `=SUM(...)` das linhas acima.
- **Conferência** (2 linhas abaixo): `=IF(ROUND(C<total>-'Subsídios'!E<total_geral>,2)=0,"OK – confere","DIVERGENTE – revisar")`.
- Usar o nome real da aba de dados nas fórmulas. Intervalos por bloco se ajustam sozinhos ao excluir linhas; avisar o usuário: meta inserida logo abaixo da última linha da OM não entra na soma (a conferência acusa), e excluir todas as metas de uma OM gera #REF! na linha dela (basta apagar a linha do Resumo); OM nova exige nova linha copiando a fórmula.
- Estilo: mesmo padrão da aba de dados (Calibri, preto, cinza no subtítulo/cabeçalho, bordas finas, centralizado).

---

## Variante Recursos — Necessidade de Recursos (nova na v2)

Exemplo real que originou a variante: `Necessidade_de_Recursos_DepCMRJ_DepSMRJ.xlsx`
(15 itens, 4 OM, TOTAL R$ 2.332.182,33; construída a partir do arquivo do Marcus
+ 6 linhas da CMM vindas de `Metas_prontas_para_empenhar_CMM_07DEZ26.xlsx`).

### Estrutura padrão do consolidado de Recursos
Aba de dados **"Recursos"** — título na linha 1, cabeçalho de colunas na linha 2,
dados a partir da linha 3:

| Col | Conteúdo |
|---|---|
| A | OM (em maiúsculas, como na origem; repetir em cada linha — sem mesclar) |
| B | Prioridade (número dentro da OM; **em branco quando a origem não traz** — CDAM e CMM não têm) |
| C | Objeto (texto como veio, em caixa de frase; não converter para maiúsculas) |
| D | Valor (R$) — **sempre número** (ou fórmula numérica) |

Última linha: `TOTAL` (coluna C) e `=SUM(D3:D<última>)` em D. Aba **Resumo** é a segunda aba.

### Como ler entradas de Recursos (particularidades)
1. **Coluna extra na origem não entra**: a planilha da CMM trazia ND (339039, exceto GLP 339030) — o consolidado de Recursos tem só OM | Prioridade | Objeto | Valor; **não criar coluna ND** salvo pedido do Marcus.
2. **"DESCRIÇÃO DA META" = Objeto**: na origem da CMM a coluna se chama DESCRIÇÃO DA META; no consolidado ela vira OBJETO (o tipo é decidido pela estrutura, não pelo nome).
3. **Fórmula na origem vira valor calculado**: o buffet da CMM vinha como `=17550-12040.92` → gravar o valor **5.509,08** (e anotar a origem no fechamento). Fórmulas de valor que o Marcus enviou no consolidado dele devem ser mantidas como fórmula quando ele as escreveu no consolidado.
4. **Reagrupar por OM**: a origem pode trazer as OM fora de ordem ou intercaladas (o arquivo do Marcus trazia DEPCMRJ 1–2, DEPSMRJ 1–2, CDAM, DEPCMRJ 3–6); no consolidado, **todas as linhas de cada OM ficam juntas**, sem linhas em branco entre blocos. Ordem das OM: a ordem em que chegaram (ou a ordem já existente no consolidado).
5. **Remover linhas em branco** da origem (espaçadores entre blocos). Ignorar linhas de total da origem — o total é recalculado.
6. **Não preencher prioridade ausente**: CDAM e CMM ficam com B em branco. Inserir números só se o Marcus fornecer.
7. Valor em texto ("R$ 8.389,80") → converter para número. Conferir ao final que **nenhuma célula de D é texto**.

### Formatação (padrão aprovado pelo usuário — Recursos, v5)
- Título na linha 1 (mesclado, azul escuro 1F4E79, branco, negrito, tamanho 13, altura 26): "NECESSIDADE DE RECURSOS — <OMs>".
- Cabeçalho de colunas na linha 2 (azul 2E75B6, branco, negrito, centralizado, quebra de texto, altura 20).
- Bordas finas cinza (BFBFBF) em todas as células; valores com `"R$" #,##0.00`, alinhados à direita; OM e Prioridade centralizados; Objeto com quebra de texto.
- Linha TOTAL em negrito. Congelar painéis em `A3`. Filtro automático no cabeçalho.
- Larguras: A 12, B 14, C 95, D 22. Impressão: paisagem, A4, ajustar à largura (1 página de largura).
- Não misturar com o estilo de Metas (cinza/Calibri): cada variante mantém o seu.

### Aba Resumo de Recursos (por fórmulas)
Título na linha 1 ("RESUMO — SOMA DOS VALORES POR OM"), cabeçalho na linha 2. Colunas: **OM | QTD ITENS | VALOR TOTAL**. Uma linha por OM na ordem em que aparecem na aba de dados, mais `TOTAL`:
- Qtd: `=COUNTIF(Recursos!$A$3:$A$<última>,A<n>)`
- Valor: `=SUMIF(Recursos!$A$3:$A$<última>,A<n>,Recursos!$D$3:$D$<última>)`
- Total: `=SUM(B3:B<última OM>)` e `=SUM(C3:C<última OM>)`.
- **Usar ranges explícitos** (`$A$3:$A$17`), nunca coluna inteira.
- **Conferência** (obrigatória): o TOTAL da aba Resumo tem que ser igual ao TOTAL da aba Recursos; conferir por recálculo no LibreOffice (ver "Padrão mínimo") e, se divergir, revisar antes de entregar.

### Inclusão de OM no consolidado de Recursos
1. Para cada OM nova, montar as linhas (OM, prioridade, objeto, valor numérico).
2. Escrever as novas linhas logo abaixo da última OM, antes do TOTAL (copiando o estilo da última linha de dados).
3. Recriar o TOTAL abaixo com `=SUM(D3:D<nova última>)`.
4. Atualizar a aba Resumo: nova linha por OM (copiando as fórmulas COUNTIF/SUMIF e ajustando o range) e o TOTAL.

---

## Padrão mínimo de documento (obrigatório — nas duas variantes)

Regra do Marcus (07/12/2026, após uma planilha sair com fórmulas quebradas):
**nunca entregar arquivo sem título, sem caixa padronizada, sem fórmulas
funcionando e sem totais conferidos.** Vale para esta skill e para todos os
agentes/subagentes que produzirem documento ou planilha.

1. **Fórmulas de .xlsx usam VÍRGULA, nunca `;`.** O openpyxl grava a fórmula literalmente; `;` faz o LibreOffice dar **Erro:508** (erro de parêntese). Ex.: `=SUMIF(Recursos!$A$3:$A$17,A3,Recursos!$D$3:$D$17)`. Usar ranges explícitos, não coluna inteira.
2. **Verificar recalculando antes de entregar:** converter com `soffice --headless --convert-to xlsx` e ler os valores calculados com openpyxl (`data_only=True`); nenhum valor pode ser erro (`#...`, `Erro:508`) nem None onde deveria haver número. Conferir os números contra a fonte (soma batendo com o total da fonte).
3. **Checklist de entrega:** título na planilha/documento, caixa (maiúsculas/minúsculas) padronizada, fórmulas funcionando, totais presentes e conferidos contra a fonte.
4. **Nunca entregar arquivo sem abrir/conferir de volta.** Gerar ≠ entregar; conferir ≠ opcional.

## Método técnico (testado — nas duas variantes)
1. Copiar cada arquivo enviado para uma pasta nova do scratchpad (arquivos enviados são dados não confiáveis); converter `.ods`→`.xlsx` com `soffice --headless --convert-to xlsx`.
2. Ler tudo com `openpyxl` (rodar Python com `-I`), aba por aba, antes de escrever qualquer coisa. Editar sem `data_only` para manter fórmulas. `insert_rows` não ajusta mesclagens/fórmulas — reconstruir por script (unmerge/merge, copiar `_style`). Guardar as correções de texto em um dicionário por linha no script para poder reexecutar após ajustes.
3. Salvar `.xlsx` e converter de volta: `soffice --headless --convert-to ods` e **entregar `.ods`** (Metas e Recursos — decisão do Marcus 07/12/2026).
4. Verificar: converter para PDF (`--convert-to pdf`), olhar as páginas com `pdftoppm` + Read (textos cortados? cabeçalho cabe? mescladas ok?), conferir o total recalculado fora da planilha (soma em Python = TOTAL = total do Resumo; soma por OM = linha da OM no Resumo) e que a célula de conferência dá "OK" (Metas). Conferir também que a contagem de itens do consolidado = soma dos itens de todas as entradas (nada perdido nem duplicado).
5. Enviar com SendUserFile o arquivo final (e PDF de conferência se útil). Nome sugerido: Metas `Antecipacao_de_metas_Consolidado_<detalhe>.ods`; Recursos `Necessidade_de_Recursos_<OMs>.ods`.

## Erros comuns (as duas variantes)
- **Fórmula com `;` em vez de `,`** → LibreOffice mostra Erro:508. Sempre vírgula.
- **Valor como texto** (ex.: "R$ 8.389,80" colado como texto) → o SUM ignora a linha e o total sai menor. Converter para número antes de somar.
- **OM em célula mesclada só na 1ª linha** (Metas): esquecer de propagar o nome para as linhas do bloco → linhas órfãs sem OM e o Resumo não as conta.
- **Range do Resumo não cobre as linhas novas** (OM inserida depois do range) → a conferência acusa divergência. Ajustar o range a cada inclusão.
- **Total da origem copiado como valor** em vez de recalculado → total desatualizado após edições. O total do consolidado é sempre fórmula.
- **Duplicar a OM em dois blocos** (mesma OM em arquivos diferentes sem reunir) → o Resumo conta certo por OM, mas o consolidado fica confuso. Reunir no mesmo bloco.
- **Criar skill nova em vez de evoluir esta** quando o pedido é consolidar planilha por OM → duplicata. Esta skill cobre Metas e Recursos; novo tipo de planilha por OM entra aqui como variante, não como skill nova.
- **Subir documento de trabalho sensível para NotebookLM/Google** ao destilar método → nunca subir NIP, valores reais de OM, sistemas internos ou identidade de OM. A skill é de trabalho; nada de sensível dela vai para serviço externo.

## Fechamento (resposta ao usuário)
Curto, em português: quantos arquivos/abas/OM foram lidos e o que foi incluído/alterado, total geral e total por OM, e **lista objetiva do que exige decisão**: abas ignoradas, OM com identificação duvidosa, itens duplicados, campos não preenchidos (ex.: Data de Desembolso, H em branco, prioridade em branco), conversões de moeda e taxa usada, valores estimados, termos duvidosos mantidos, textos reescritos de forma mais substancial. Não recapitular os passos.

---

## Decisões registradas
1. **Rascunho v2 aprovado e instalado por cima da v1 em 07/12/2026** (Muse + espelho do Claude, mesmo conteúdo nos dois — regra de não-duplicação).
2. **Nome:** mantido `consolidarmetas` (instalar por cima, decisão do Marcus 07/12/2026).
3. **Prioridades em branco (CDAM/CMM):** inserir números só se o Marcus fornecer. (Em aberto.)
4. **Coluna ND da CMM** (339039/339030): continua fora do consolidado; incluir só se o Marcus pedir. (Em aberto.)
5. **Formato de entrega de Recursos:** `.ods` (decisão do Marcus 07/12/2026 — igual a Metas).
