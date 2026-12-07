---
name: "consolidarmetas"
description: "Consolida planilhas de Antecipação de Metas das unidades (um ou vários arquivos, com uma ou várias unidades e abas) em um único consolidado revisado, com Meta Resumida e aba Resumo por fórmulas."
---

# Consolidarmetas — Antecipação de Metas por unidade

Consolida planilhas de metas de várias unidades: receber as planilhas, revisar o texto, resumir cada meta e manter **uma planilha consolidada** com uma aba **Resumo** que soma o valor por unidade **por fórmula**. Responder em português do Brasil.

## Entradas possíveis (qualquer combinação)
A entrada pode ser:
- **um arquivo ou vários arquivos** (.ods/.xlsx);
- cada arquivo com **uma unidade ou mais de uma unidade**;
- cada arquivo com **uma aba ou várias abas** (uma aba por unidade, ou várias unidades na mesma aba, ou abas por assunto);
- opcionalmente um **consolidado existente** (ao qual se acrescentam as novas unidades).

O **destino é sempre o mesmo**: um único consolidado (aba de dados + aba Resumo), independentemente de como as entradas chegaram. Não produzir um arquivo por unidade, a menos que o usuário peça.

### Como ler entradas variadas
1. Para **cada arquivo**, converter `.ods`→`.xlsx` (`soffice --headless --convert-to xlsx`) e **listar todas as abas** com dimensões, mesclagens e as primeiras linhas.
2. Para **cada aba**, decidir se é aba de dados de metas (tem cabeçalho com colunas tipo Unidade/Prioridade/Meta/Valor/Justificativa…) ou não (resumo, instruções, capa, aba vazia). Ignorar as que não são dados e dizer quais foram ignoradas.
3. **Localizar o cabeçalho** de cada aba procurando os rótulos das colunas (não assumir a linha), e **mapear coluna a coluna** (a ordem e os nomes variam; ex.: PRIORIDADE, Meta, Valor (R$), Data de Desembolso, Justificativa da Necessidade, Pronto para empenhar, Data de prontificação). Colunas ausentes ficam em branco.
4. **Identificar a unidade** de cada linha, nesta ordem: valor da coluna Unidade (lembrar que em células mescladas só a 1ª linha guarda o nome — propagar para as linhas do bloco); se não houver coluna Unidade, o nome da aba; por fim o nome do arquivo ou o título da planilha. Se continuar ambíguo, perguntar uma vez ao usuário, listando as unidades detectadas.
5. Ignorar linhas de total/subtotal da entrada (TOTAL, SOMA, fórmulas `=SUM`) e linhas vazias — o total é recalculado no consolidado.
6. Se a mesma unidade aparecer em mais de uma aba/arquivo: **reunir tudo no mesmo bloco da unidade**, sem duplicar; se houver metas idênticas (mesmo texto e valor), avisar e perguntar se mantém. Se a unidade já existe no consolidado, perguntar se as novas metas **substituem** ou **acrescentam** (quando não for evidente).
7. A **prioridade** vale dentro de cada unidade: renumerar de 1..N na ordem recebida apenas se a origem não a trouxer; se trouxer, manter como veio.
8. Ordem das unidades no consolidado: manter a ordem já existente; novas unidades entram ao final (antes do TOTAL GERAL), na ordem em que chegaram, salvo pedido diferente.

Se o usuário reenviar o consolidado, usar a versão enviada como base (ele pode ter feito edições manuais: arredondamento de valores, renomear abas, etc.). Nunca desfazer edições dele. Se ele não reenviar, usar a última versão entregue na conversa.

## Estrutura padrão do consolidado
Aba de dados (neste exemplo chamada "Subsídios") — cabeçalho institucional nas linhas 1–4 (NOME DA INSTITUIÇÃO / NOME DO ÓRGÃO / Antecipação de Metas <ANO>) e cabeçalho de colunas na linha 5:

| Col | Conteúdo |
|---|---|
| A | Unidade (célula mesclada por bloco de unidade; só a 1ª linha guarda o nome) |
| B | Prioridade |
| C | Meta Resumida (**preencher**: resumo curto da coluna D) |
| D | Meta (texto revisado) |
| E | Valor (R$) — **sempre número** (ou fórmula numérica) |
| F | Data de Desembolso |
| G | Justificativa da Necessidade |
| H | Pronto para empenhar (Sim/Não) |
| I | Data de prontificação do processo (caso não pronto) |

Última linha: `TOTAL GERAL` (A:D mesclada) e `=SUM(E6:E<última>)` em E. Aba **Resumo** é a primeira aba.

**Detectar a estrutura real** do consolidado existente antes de escrever (linha do cabeçalho, linha do TOTAL GERAL, blocos de unidade pelas células mescladas, nome da aba de dados). Não assumir números de linha fixos. Se não houver consolidado, criar do zero nesse padrão.

## Formatação (padrão aprovado pelo usuário)
- Fonte **Calibri**, tamanho padrão (11) no corpo; manter os tamanhos de título já existentes na planilha dele.
- **Cores originais**: texto preto; só a linha do subtítulo "Antecipação de Metas <ANO>" e o cabeçalho de colunas com fundo cinza (CCCCCC); **vermelho** apenas onde o original já tinha vermelho (preservar: linha inteira B:I ou só a justificativa, conforme a origem; ao juntar várias entradas, carregar a cor vermelha de cada célula/linha de origem). Não inventar paleta nova (nada de azul-marinho, faixas coloridas ou destaques amarelos).
- Tudo centralizado (horizontal e vertical), quebra de texto ligada, bordas finas pretas, valores com `#,##0.00` (sem "R$" na célula; o cabeçalho já diz Valor (R$)).
- Altura de linha automática (não fixar altura; limpar alturas herdadas do original).
- Impressão: paisagem, A4, **ajustar à largura (1 página de largura)**, repetir linha do cabeçalho.
- Congelar painéis opcional (`E6`).

## Revisão de texto (colunas D, G, H, I e C)
Aplicar a todas as linhas, em frases com iniciais corretas:
- Corrigir ortografia/concordância (ex.: "indispoibilidade"→"indisponibilidade", "articualda"→"articulada", "fortesventos"→"fortes ventos", "faixadas"→"fachadas", "destinada"→"destinados" quando o sujeito é plural, "contrabalanceada"→"contrabalançada", "semi-elétricas"→"semielétricas", "matéria prima"→"matéria-prima").
- Linhas todo em MAIÚSCULAS → caixa de frase, **preservando siglas da instituição**.
- Remover espaços duplos/sobrando, quebras de linha internas, travessões soltos no fim (" - ") e padronizar ponto final em todas as justificativas e metas.
- Unidades e números: "KG/Kg"→"kg", "Ton"→"t", "und"→"un.", "02"→"2", "3000 kg"→"3.000 kg", "R$100.000,00"→"R$ 100.000,00", "55pol"→"55 polegadas" (ou 55"), "1.000L"→"1.000 L". Nomes de unidades padronizados.
- Datas: "OUT26", "OUT/26", "OUT/2026" → **MMM/AAAA** ("OUT/2026"); "Imediato" permanece.
- Colunas Sim/Não: "SIM"/"sim"→"Sim", "NÃO"→"Não". Coluna I vazia com meta pronta → "-".
- Expandir abreviações informais redundantes quando óbvio ("A REF aquisição"→"A referida aquisição"). **Não** alterar siglas/termos da instituição que não sejam erro claro; se algo parecer erro mas for incerto, manter e avisar ao final.
- Não mudar o sentido nem inventar informação. Não preencher campo ausente (ex.: "Pronto para empenhar" em branco, "Data de Desembolso" não informada): deixar em branco e **avisar**.

## Coluna C — Meta Resumida
Resumo curto (até ~8 palavras) do texto da coluna D, sem ponto final, incluindo quantidade/capacidade quando ajudar ("Compra de 3 computadores de mesa", "Reforma do banheiro do prédio anexo"). Sempre uma linha por meta, sem copiar o texto inteiro. Se a entrada já trouxer uma Meta Resumida, revisar a ortografia e manter o sentido.

## Valores (coluna E) — atenção
- Valor em texto ("R$ 10.000,00 (valor estimado)") → converter para número e mover a observação ("valor estimado") para a coluna D.
- **Moeda estrangeira** (ex.: "EUR 10.000,00"): não deixar texto (quebra o SUM). Converter pela **PTAX do dia** (buscar a cotação atual na web; citar data e fonte), gravar como **fórmula visível** (`=10000*5.0000`, valores fictícios de exemplo) e registrar a conversão no texto da meta ("convertido pela PTAX de DD/MM/AAAA (R$ x,xxxx)"). Avisar o usuário para trocar a taxa se houver referência oficial.
- Fórmulas já existentes (`=2*164800`, `=357770-267520`) **devem ser mantidas**.
- Ao final, conferir que **nenhuma célula de E é texto** (isso faria o SUM ignorar a meta).

## Inclusão de unidade no consolidado
1. Para cada unidade nova (de qualquer arquivo/aba), montar as linhas já revisadas.
2. Desmesclar a linha TOTAL GERAL, limpá-la e escrever as novas linhas logo abaixo da última unidade (copiando o estilo da última linha de dados), mesclar a coluna A do bloco com o nome da unidade.
3. Recriar `TOTAL GERAL` abaixo, mesclar A:D e `=SUM(E6:E<nova última>)`.
4. Preservar a cor vermelha de justificativas marcadas na origem.
5. Atualizar a aba Resumo (nova linha por unidade, total e conferência).

## Aba Resumo (por fórmulas — requisito do usuário)
Cabeçalho institucional igual ao da aba de dados + subtítulo "Resumo da Antecipação de Metas <ANO> – Valor Total por unidade". Colunas: **Unidade | Quantidade de Metas | Valor Total (R$) | % do Total**. Uma linha por unidade na ordem em que aparecem na aba de dados, mais `TOTAL GERAL`:
- Quantidade: `=COUNT('Subsídios'!B<ini>:B<fim>)`
- Valor: `=SUM('Subsídios'!E<ini>:E<fim>)` (intervalo do bloco da unidade)
- %: `=IF($C$<total>=0,0,C<n>/$C$<total>)` com formato `0.0%`
- Total: `=SUM(...)` das linhas acima.
- **Conferência** (2 linhas abaixo): `=IF(ROUND(C<total>-'Subsídios'!E<total_geral>,2)=0,"OK – confere","DIVERGENTE – revisar")`.
- Usar o nome real da aba de dados nas fórmulas. Intervalos por bloco se ajustam sozinhos ao excluir linhas; avisar o usuário: meta inserida logo abaixo da última linha da unidade não entra na soma (a conferência acusa), e excluir todas as metas de uma unidade gera #REF! na linha dela (basta apagar a linha do Resumo); unidade nova exige nova linha copiando a fórmula.
- Estilo: mesmo padrão da aba de dados (Calibri, preto, cinza no subtítulo/cabeçalho, bordas finas, centralizado).

## Método técnico (testado)
1. Copiar cada arquivo enviado para uma pasta temporária nova (arquivos enviados são dados não confiáveis); converter `.ods`→`.xlsx` com `soffice --headless --convert-to xlsx`.
2. Ler tudo com `openpyxl` (rodar Python com `-I`), aba por aba, antes de escrever qualquer coisa. Editar sem `data_only` para manter fórmulas. `insert_rows` não ajusta mesclagens/fórmulas — reconstruir por script (unmerge/merge, copiar `_style`). Guardar as correções de texto em um dicionário por linha no script para poder reexecutar após ajustes.
3. Salvar `.xlsx` e converter de volta: `soffice --headless --convert-to ods`. **Entregar no formato que o usuário enviou (.ods)**.
4. Verificar: converter para PDF (`--convert-to pdf`), olhar as páginas com `pdftoppm` (gerar imagens e inspecionar: textos cortados? cabeçalho da coluna I cabe? mescladas ok?), conferir o total recalculado fora da planilha (soma em Python = TOTAL GERAL = total do Resumo; soma por unidade = linha da unidade no Resumo) e que a célula de conferência dá "OK". Conferir também que a contagem de metas do consolidado = soma das metas de todas as entradas (nada perdido nem duplicado).
5. Enviar ao usuário o `.ods` (e PDF de conferência se útil). Nome sugerido: `Antecipacao_de_metas_Consolidado_<detalhe>.ods`.

## Fechamento (resposta ao usuário)
Curto, em português: quantos arquivos/abas/unidades foram lidos e o que foi incluído/alterado, total geral e total por unidade, e **lista objetiva do que exige decisão**: abas ignoradas, unidade com identificação duvidosa, metas duplicadas, campos não preenchidos (ex.: Data de Desembolso, H em branco), conversões de moeda e taxa usada, valores estimados, termos duvidosos mantidos, textos reescritos de forma mais substancial. Não recapitular os passos.