---
name: "minuta"
description: "Revisa documentos oficiais e entrega análise, minuta com controle de alterações nativo do Word (aceitar/rejeitar cada alteração) e versão limpa; também tira dúvidas de documentação pelo manual de redação da organização."
---

# Minuta – revisão de documentos oficiais

A skill tem dois modos.

- **Modo revisão**: o usuário envia um documento oficial (PDF, DOCX, ODT ou ZIP com vários) e pede para analisar, revisar, melhorar, apontar erros, contradições ou cláusulas faltantes ("analise", "o que falta", "fiz algumas alterações, veja de novo", anexos de um documento já revisado). Entrega: análise + dois .docx (minuta com controle de alterações do Word e versão limpa). Fluxo na seção "Fluxo de revisão".
- **Modo consulta**: o usuário pergunta sobre documentação sem pedir revisão ("como é a data na ordem interna?", "ofício tem fecho?", "qual documento uso para…?", "onde fica o número de protocolo?", "portaria tem local e data?"). Entrega: resposta direta, com a fonte. Regras na seção "Modo consulta".

**Entrega obrigatória em toda revisão:** a análise organizada na resposta e, no fim, **dois .docx**:
1. `<nome>_minuta_marcada.docx`: **controle de alterações nativo do Word** (`w:ins` para o que entra, `w:del` para o que sai, com autor e data). Cada retirada e cada acréscimo é uma alteração rastreável que o usuário aceita ou rejeita em Revisão (Aceitar, Rejeitar, Aceitar todas), e o arquivo já sai com o controle ligado, de modo que o que ele editar depois também fica registrado. **NÃO pintar o texto de vermelho ou azul à mão**: cor fixa no texto não é alteração, não dá para aceitar nem rejeitar e continua no documento depois de "Aceitar todas".
2. `<nome>_versao_limpa.docx`: tudo aplicado, sem marcação, pronto para seguir. Tem de ser igual ao resultado de "Aceitar todas" na minuta marcada.
3. Opcional, só se o usuário pedir uma cópia para ler ou imprimir com cor fixa (vermelho tachado `C00000` para o que sai, azul `0070C0` para o que entra): `"copiaColorida": true` no spec gera também `<nome>_minuta_cores.docx` (visual, **não rastreável**).

**Cores no Word**: o Word pinta as alterações conforme a configuração de cada leitor (por autor), não conforme o arquivo. Para ver o que sai em vermelho tachado e o que entra em azul sublinhado: Revisão > Controlar Alterações > Opções de Alteração > Opções Avançadas, em Inserções (sublinhado, azul) e Exclusões (tachado, vermelho). Dizer isso ao usuário na primeira entrega. O LibreOffice mostra por autor (laranja ou amarelo).
Os .docx abrem no LibreOffice sem perda (Calibri é trocada pela Carlito, com a mesma métrica).

## Fontes, hierarquia e honestidade (vale para os dois modos)

- **O manual de redação da organização** (ex.: manual técnico de produção de documentos) é a referência para forma gráfica e modelos. **A norma de documentação e arquivamento** da organização define os tipos de documento, quem expede cada um e para quê, classificação, gestão e arquivamento.
- **Citar sempre a fonte** no formato "Manual 1.4.5", "Manual cap. 7 (modelo)", "Norma 5.21.1" — com o nome do manual/norma da organização do usuário.
- **Separar três coisas e dizer qual é qual**: (1) o que a norma diz; (2) regra da casa da organização/preferência do usuário (seção abaixo), que não é o manual; (3) prática sem previsão expressa. Nunca apresentar (2) ou (3) como se fossem norma, e nunca estender uma regra a tipos de documento que o texto não cobre.
- **Quando a norma não trata do ponto, dizer isso** ("o manual não trata de…"; "o modelo não mostra…") e dar a opção mais coerente como sugestão, marcada como sugestão.
- Se o usuário mandar versão mais nova do manual, ela prevalece: conferir as regras abaixo contra ela.

## Regras da casa (da organização do usuário; não são do manual)

Monte esta seção com as regras da casa reais da organização do usuário, no mesmo formato. Exemplos do formato (valores fictícios — adapte):

- Órgão: **Organização Exemplo – OE**. Na primeira menção no corpo do texto, "Organização Exemplo (OE)"; depois, **OE**. "Unidade" quando a referência for genérica.
- **Responsável por setor = "Encarregado".** Não misturar dois nomes para o mesmo setor; na dúvida, usar o termo padrão da casa. Conferir o texto, os anexos e os blocos de assinatura.
- **Terminologia de pessoal da casa** (ex.: "servidor público", nunca "servidor civil"), no texto, anexos, tabelas, formulários e na própria análise.
- **O documento principal prevalece sobre os anexos.** Anexo divergente do documento principal (responsável, nome, categorias, prazos) é corrigido para alinhar ao principal, e isso é apontado.
- **Nomes das divisões (na análise e na minuta)**: **item** = número inteiro (item 5); **subitem** = 5.1, 5.2; **alínea** = a, b, c; **subalínea** = I, II, III. Nunca chamar 5.1 de "item 5.1". Na enumeração do próprio texto, a alínea é "a)" e a subalínea "I)".
- **Citação no texto**: alínea com a letra sublinhada e sem parêntese ("conforme a alínea <u>b</u> do subitem 3.2"); o mesmo para referência e anexo ("referência <u>A</u>", "anexo <u>B</u>").
- **Citação coletiva das referências**: quando o texto cita **todas** as referências de uma vez, escrever "as referências" **sem as letras** ("De acordo com as referências, transmito os documentos anexos."). Se o manual não tratar expressamente da citação coletiva, apresentar como escolha de redação, e não como regra da norma.
- **Fluxograma sempre em BPMN, colorido** (seção 5A).
- **Elemento organizacional inválido na Distribuição ou nas Cópias** (ex.: "Internas", "Todos os setores", "Diversos"): retirar na minuta, sem perguntar e sem substituir por sigla presumida; manter "Arquivo" no fim e apontar na análise que o usuário pode incluir os elementos organizacionais reais.
- Revisão entregue sempre com a minuta com controle de alterações nativo do Word e a versão limpa.

## Identificar o tipo de documento e o modelo (primeiro passo em qualquer revisão)

**1. Tipo** – pelo título e pelos sinais do cabeçalho e do texto. Tipos comuns em administração pública brasileira (adapte aos tipos da organização do usuário):

| Sinal no documento | Tipo |
|---|---|
| "ORDEM INTERNA Nº XX-XX"; itens com título (1. PROPÓSITO … VIGÊNCIA) | Ordem interna (normativo) |
| Título terminado em "INST" | Instrução permanente (normativo) |
| Título iniciado em "NOR" | Norma permanente (normativo) |
| "INSTRUÇÃO NORMATIVA Nº XX, DE …" + autoridade resolve: | Instrução normativa |
| "PORTARIA Nº XX, DE …" + "resolve:" + artigos | Portaria |
| "CIRCULAR Nº ___/ANO" com itens PROPÓSITO … VIGÊNCIA | Circular (temporária) |
| "Nº ___" sem título + "Do:"/"Ao:" + itens numerados sem título | Ofício |
| Bloco de endereço + "Ofício nº ___" + destinatário com endereço + vocativo | Ofício externo |
| Bloco de endereço + "Carta nº" + vocativo + fecho | Carta (só para fora da organização) |
| "COMUNICAÇÃO PADRONIZADA" + setor + "Do:"/"Ao:" entre setores | Comunicação padronizada |
| "Continuação do Of nº …" + "___º Despacho" | Despacho |
| "MEMORANDO" + "Do:"/"Ao:" + texto imperativo | Memorando |
| "(Requerente) requer que se digne…" + "Nestes termos, pede deferimento." | Requerimento |
| "ATESTADO" + "Atesto…" + carimbo | Atestado |
| "CERTIDÃO" + "CERTIFICO…" em texto corrido | Certidão |
| "CURRICULUM VITAE" com DADOS PESSOAIS, CARREIRA… | Curriculum Vitae |
| "ORDEM DO DIA Nº" + texto corrido exaltando data ou fato | Ordem do dia |
| "ORDEM DE SERVIÇO Nº" + "Para conhecimento desta (unidade) e devidos fins, torno público o seguinte:" | Ordem de serviço |
| "PARECER Nº" + PROPÓSITO/ANÁLISE/CONCLUSÃO + "Aprovo:" | Parecer |
| "TERMO … Nº" + "Aos … dias do mês de …" + "E, para constar, foi lavrado…" | Termo |
| "DESPACHO INTERNO" + número de protocolo + "Ao:" + texto curto | Despacho interno |

Diploma, certificado, relatório, plano, cronograma e formulário **não são tipos de documento administrativo** no sentido estrito. Quando forem anexos, seguem as regras de anexo e do documento principal; quando avulsos, aplicar o capítulo geral do manual no que couber e dizer que não há modelo próprio.

**2. Modelo** – o manual pode ter dois padrões gráficos para o mesmo tipo (ex.: modelo clássico impresso e template nato-digital). Identificar pelo próprio documento (posição do número de protocolo, presença ou não de grupo indicador, fórmula de local e data). Se não der para saber e isso mudar a correção (data, protocolo, "Do:"), **perguntar** qual modelo a organização usa, em vez de corrigir para um padrão errado.

## Padrão por tipo de documento (resumo — detalhar pelo manual da organização)

- **Normativos** (ordem interna, instrução, norma, instrução normativa, portaria, circular): itens com título; 1º item PROPÓSITO; últimos VIGÊNCIA (obrigatória) e CANCELAMENTO (quando couber). Vigência com data precisa ("entra em vigor na presente data" ou data expressa); cancelamento lista todos os documentos cancelados, sem "revogam-se as disposições em contrário". Portaria: artigos (Art. 1º a 9º, depois 10), parágrafos, incisos, alíneas; revogação em artigo próprio; vigência no último artigo. Circular: vigência explícita e limitada ao ano; sem cancelamento automático.
- **Correspondência** (ofício, ofício externo, carta, circular, comunicação padronizada, despacho, memorando): itens numerados **sem título**; item 1 expõe o fato; item 2 analisa; item 3 conclui, propõe ou solicita; item 4 (opcional) informações complementares. Documento com destinatário ("Ao:") usa "Cópias:". Ofício **não tem fecho de cortesia** no modelo; o fecho aparece na Carta e no Ofício Externo. Memorando: linguagem imperativa, ordens sucintas de cumprimento imediato.
- **Declaratórios** (atestado, certidão, curriculum, ordem do dia, ordem de serviço, parecer, termo): cada um com sua fórmula própria (ver o capítulo do tipo no manual). Parecer **não usa o campo "Referência:"**: documentos são citados no texto. Termo: data por extenso no próprio texto; encerramento com "E, para constar, foi lavrado o presente TERMO…".
- **Local e data**: regra geral = município, UF e **a data em que foi assinado, por extenso**, alinhados à direita ("Cidade, UF, 15 de março de 2021."). Dia sem zero à esquerda; primeiro dia do mês = "1º". A fórmula "na data da assinatura" só vale se o modelo nato-digital do manual a trouxer para aquele tipo — nunca generalizar. Sem linha de local e data no cabeçalho: portaria e instrução normativa (data no título) e despacho decisório. Local e data **no fim**, antes da assinatura: atestado, certidão, parecer, requerimento e curriculum.
- **Vigência e cancelamento**: só os normativos (e o memorando, quando o modelo trouxer) têm vigência/cancelamento. Ofício, ofício externo, carta, comunicação padronizada, despacho e declaratórios **não têm**.

## Padrão geral (cap. 1 do manual) – conferir em toda revisão

- **Arquivo**: formato aberto (ODF) ou PDF; entre unidades, preferir PDF; minuta para a unidade de destino alterar, ODF. Nato-digital assinado com certificado: PDF/A.
- **Letra**: fonte do manual (ex.: Carlito ou Calibri), preta; 12 no texto, 11 em citações, 10 em notas de rodapé. Sem abuso de negrito, itálico, sublinhado, maiúsculas, sombreado ou bordas. Estrangeirismos em itálico, salvo os aportuguesados.
- **Papel e margens**: A4 branco; esquerda 3,0 cm, direita 1,5 cm, superior e inferior 2,0 cm (ajustáveis ao cabeçalho e ao rodapé).
- **Timbre**: brasão/logotipo da organização; nome da organização por extenso nos documentos externos.
- **Grupo indicador**: elemento organizacional que elaborou + código de classificação de arquivamento + número de protocolo do documento anterior, só quando responde a outro. Os dois primeiros são obrigatórios. **Desvio comum: só um número de protocolo no lugar do grupo indicador.**
- **Numeração**: anual (recomeça a cada ano) ou departamental; normativos (exceto portaria) com regra lógica "10-01", reedição "30-01A". Atestado, carta, requerimento e certidão normalmente não são numerados.
- **Destinatário**: interno = cargo do titular, precedido de "Ao:"/"À:"; externo = cargo, ou tratamento + nome + cargo; vários destinatários em ordem hierárquica; sem redundância.
- **Assunto**: claro e objetivo; nunca "Remessa de Documento" sem dizer qual.
- **Referências**: só em documento interno (no externo, citar no texto); só o que é citado no texto, na ordem de citação; no texto, "referência" minúscula, indicativo grifado, sem parêntese. Quando o texto cita todas de uma vez, usar "as referências", sem letras. Não referenciar documento com prazo de arquivamento vencido.
- **Anexos**: bem identificados; no texto, "anexo" minúsculo e letra grifada, sem parêntese. Marcação "Anexo A" no canto superior direito da 1ª página. Anexos de normativos, exceto ordem interna, assinados ou rubricados pelo titular; de correspondência e declaratórios, podem ser assinados pelos setores que os elaboraram. Anexos não levam número de protocolo.
- **Vocativo**: cargo precedido de "Senhor"/"Senhora", terminado em vírgula.
- **Texto**: impessoal, culto, claro, conciso; transcrição com mais de três linhas entre aspas, recuada, fonte menor e com a fonte identificada.
- **Itemização**: normativo, correspondência e declaratório = item 1, subitem 1.1, alínea a), subalínea I); portaria = Art., §, inciso I, alínea a), item 1. Ao citar no texto, só a identificação, sem ".", ")" ou "-", e alínea sublinhada.
- **Verbos**: conforme a hierarquia (para superior: apresentar, solicitar, participar, submeter; para subordinado: determinar, remeter, recomendar, informar).
- **Tratamento**: por extenso fora da estrutura da organização, abreviado dentro; autoridade citada pelo cargo, sem forma de tratamento.
- **Número de protocolo (NUP)**: obrigatório nos tipos que o manual listar. Modelo clássico: no rodapé de todas as páginas, à direita, acima da numeração. Anexos, apêndices e adendos não levam NUP.
- **Siglas**: por extenso na 1ª menção, salvo as de uso comum em documento interno; não flexionam ("as OE").
- **Pessoal**: posto/graduação ou categoria funcional + identificador + NOME em maiúsculas, na 1ª menção; sem abreviatura indevida.
- **Datas, horas e números**: dia sem zero; "1º"; ano sem ponto; no texto de documento interno, data de uso corrente no formato curto do manual; DD/MM/AAAA só em documento externo. Número por extenso quando for uma palavra ("quinze", "trezentos"), em algarismos quando tiver mais ("25", "142%"); **nunca algarismo seguido do extenso**, exceto valor monetário ("R$ 100,00 (cem reais)"). Leis e decretos com ponto no milhar. "art. 1º" a "art. 9º", depois "art. 10".
- **Fecho de cortesia**: "Respeitosamente," para autoridade superior; "Atenciosamente," para igual ou inferior; só nos documentos cujo modelo o prevê.
- **Assinatura**: nome, posto/cargo centralizados, 4 linhas abaixo do texto; "Por ordem:" só em documento interno; várias assinaturas do mais antigo para o mais moderno. **Se "Por ordem:" parecer incoerente com o signatário indicado, apontar e perguntar; não retirar por conta própria.** Moldura "ASSINADO DIGITALMENTE" só se o manual a previr para aquele tipo de assinatura. Documento assinado digitalmente não pode ser alterado.
- **Paginação**: rodapé centralizado, "- 1 de 20 -"; documento de uma página não é numerado.
- **Divulgação**: "Cópias:" quando há destinatário ("Ao:"); "Distribuição:" nos demais. Cópias/distribuição em ordem alfabética, "Arquivo" por último; **sem expressões genéricas inválidas** ("Internas", "Todos os setores").
- **Páginas em continuação**: da 2ª página em diante, no canto superior direito: "Continuação do Of nº 2/2021, da OE." (formato conforme o tipo).
- **Documento digital**: trâmite pelo sistema da organização; nome do arquivo no padrão do manual; PDF assinado individualmente; corpo e anexos, de preferência, num arquivo só; compactar acima de 1 MB.

## Modo consulta (dúvidas de documentação)

1. Identificar o tipo de documento e, quando importar, o modelo (clássico ou nato-digital). Se a pergunta não diz o tipo e a resposta muda conforme o tipo, responder por tipo (tabela curta) ou perguntar qual é.
2. Responder primeiro com a regra, em uma ou duas frases, e depois com o detalhe, **citando a fonte** (manual item/capítulo ou norma item). Transcrever a frase-padrão do modelo quando existir ("Esta Ordem Interna entra em vigor na presente data.").
3. Dizer quando a norma **não trata** do ponto e quando algo é **regra da casa** ou prática. Não estender uma regra a tipos que o texto não cobre.
4. Se a dúvida for sobre um documento concreto, oferecer aplicar a resposta nele (modo revisão).
5. Quando o usuário mandar texto das normas mais recente que o desta skill, responder pelo texto novo e avisar a diferença.

## Fluxo de revisão

### 1. Ler de verdade o documento
```bash
mkdir -p rev && cd rev
# ZIP: unzip -o -q arquivo.zip   (os nomes dos arquivos podem não bater com o conteúdo, então verificar e apontar)
pdftotext -layout DOC.pdf -          # texto com layout
pdfinfo DOC.pdf; pdffonts DOC.pdf    # nº de páginas e fonte usada
pdfimages -list DOC.pdf; pdfimages -png -f 1 -l 1 DOC.pdf img   # brasão e outras imagens
pdftoppm -jpeg -r 60 DOC.pdf pg      # e LER as imagens das páginas (Read) para ver a formatação
# DOCX: pandoc -t plain DOC.docx
```
Olhar as páginas renderizadas é obrigatório. O usuário costuma marcar em **azul** o que já alterou e em **destaque rosa ou amarelo** o que está em dúvida. Isso mostra o que ele mexeu. Verificar também a quebra do bloco de assinatura, tabelas com linha vazia e imagens de baixa resolução.

### 1A. Identificar o tipo e o modelo
Antes de analisar, dizer qual é o tipo de documento e qual modelo o documento segue (clássico ou template nato-digital), usando a seção "Identificar o tipo de documento e o modelo". Conferir o documento contra o "Padrão por tipo" daquele tipo e contra o "Padrão geral". Se o tipo escolhido pelo usuário estiver errado para a finalidade (ex.: comunicação padronizada com o titular como destinatário, que exige ofício), apontar. Se o modelo não puder ser identificado e isso mudar as correções, perguntar antes de gerar a minuta.

### 2. Analisar em quatro eixos
1. **Contradições e inconsistências**: dentro do documento (itens que se chocam, cabeçalho × vigência, nomes diferentes para a mesma coisa, termos de cargo misturados) e entre documento e anexos (responsável que assina, título, categorias, prazos do cronograma × texto).
2. **Lacunas (cláusulas que deveriam existir)**. Checklist: casos omissos; vigência com data precisa; revogação de ato anterior; prazo que cai em dia não útil; prazos de cada etapa no cronograma (início e fim); quem é o responsável por cada etapa; critérios de elegibilidade e impedimentos; sigilo e segregação de funções; tratamento de empate, votos nulos ou brancos e caso sem candidatos suficientes; guarda e destinação de documentos; proteção de dados pessoais para foto, imagem e dados; transferência do interessado antes da conclusão.
3. **Português** (e conformidade com as regras de redação do manual): crase; regência; concordância; vírgula entre sujeito e verbo; artigo faltando; maiúscula indevida; dois-pontos antes de enumeração; "e/ou" (evitar em texto oficial); anglicismo; número por extenso só quando for uma palavra, em algarismos quando tiver mais, **nunca "90 (noventa) dias"** (exceto valor em R$); paralelismo; verbos conforme a hierarquia; autoridade citada pelo cargo, sem forma de tratamento; fecho só onde o modelo prevê; gênero neutro em modelos ("ao(à)").
4. **Estilo e formatação (conferir contra "Padrão por tipo" e "Padrão geral", citando o item do manual)**: estrutura diferente do modelo do tipo; fonte diferente da prevista; margens fora do padrão; título do documento fora do centro ou sem negrito; itens com recuo errado; número de protocolo no lugar do grupo indicador; falta da marcação do documento a partir da 2ª página; paginação ausente ou fora do formato "- 1 de 2 -"; distribuição fora de ordem, sem "Arquivo" no fim ou com expressão inválida (retirar na minuta, conforme a regra da casa); "Cópias:" onde deveria ser "Distribuição:" ou o contrário; moldura "ASSINADO DIGITALMENTE" em documento que não é assinado por aquele meio (apontar e perguntar, não retirar por conta própria); "Por ordem:" que pareça incoerente com o signatário (apontar e perguntar, não retirar por conta própria); referências no cabeçalho de documento externo ou de parecer; referência listada no cabeçalho e não citada no texto, ou texto que cita todas as referências com letras (usar "as referências"); alínea citada no texto com parêntese ou sem sublinhado; divisão chamada pelo nome errado ("item 3.4" em vez de "subitem 3.4"); subitem único numerado ("5.1" sem "5.2" deve ficar sem número); redundâncias; bloco de assinatura partido entre páginas; tabela de anexo sem linhas suficientes ou sem campos de identificação; imagem de baixa resolução para impressão (menos de 300 pontos por polegada no tamanho final); anexos listados que não vieram; **fluxograma fora do padrão BPMN** (sempre apontar e refazer, ver seção 5A).

### 3. Revisões sucessivas (quando o usuário manda nova versão)
Comparar com a rodada anterior e organizar em:
- ✅ **Resolvido**
- ⚠️ **Problemas novos criados na revisão** (redação nova com erro, inconsistência introduzida)
- ❌ **O que ainda falta**

**Respeitar as escolhas do usuário.** O que ele não adotou de propósito não volta a ser imposto na minuta. Listar em "deixei de fora da minuta" e oferecer reincluir. A **base da minuta é sempre a última versão que ele enviou**, e não a versão anterior da revisão.

### 4. Escolhas de mérito
Quando uma correção exige decisão de política interna (prazo mínimo, critério de elegibilidade, meio de votação, escala de avaliação), escolher uma opção sensata, aplicar na minuta e **declarar a escolha na resposta**, com a alternativa. Quando faltar um dado (nº do documento revogado, por exemplo), não inventar: deixar a sugestão só na resposta.

### 5. Gerar a minuta (com controle de alterações) e a versão limpa
Montar um `spec.json` com o texto COMPLETO do documento (base = versão do usuário) e as marcações, e rodar o gerador abaixo. Documentos com anexos podem sair num arquivo só, com quebra de página entre eles, ou em arquivos separados (`saida` diferente).

**Formato do spec** (exemplo fictício: ordem interna no modelo clássico):
```json
{
  "saida": "OI_01-01",
  "autor": "Assistente",
  "marcacao": "OE 01-01",
  "blocos": [
    {"tipo":"imagem","arquivo":"img-000.png","largura":76,"altura":76},
    {"estilo":"centro","negrito":true,"segs":["NOME DA ORGANIZAÇÃO"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["ORGANIZAÇÃO EXEMPLO"]},
    {"estilo":"esquerda","segs":["01/001.1"]},
    {"tipo":"vazio"},
    {"estilo":"direita","segs":["Cidade, UF, 25 de setembro de 2026."]},
    {"tipo":"vazio","n":2},
    {"estilo":"titulo_doc","segs":["ORDEM INTERNA Nº 01-01"]},
    {"tipo":"vazio","n":2},
    {"estilo":"campo","segs":["Assunto:\tPrêmio de Desempenho"]},
    {"tipo":"vazio"},
    {"estilo":"campo","segs":["Referências:\tA) Norma de Documentação (1ª Revisão); e"]},
    {"estilo":"campo","segs":["\tB) OI nº 02-01, desta OE."]},
    {"tipo":"vazio"},
    {"estilo":"item","segs":["1. PROPÓSITO"]},
    {"segs":["Estabelecer procedimentos para a concessão ",{"d":"do prêmio"},{"i":"dos prêmios"}," de Desempenho."]},
    {"estilo":"item","segs":["4. PROCEDIMENTOS"]},
    {"estilo":"subitem","segs":[{"t":"4.5. ","b":true},"Caberá ",{"d":"a"},{"i":"à"}," Divisão de Organização, observada a alínea ",{"t":"b","u":true}," do subitem 4.2:"]},
    {"estilo":"subitem","segs":[{"t":"4.6. Indicação","b":true}]},
    {"estilo":"texto_sub","segs":["A indicação será feita pelo Encarregado da Divisão."]},
    {"estilo":"alinea","segs":["a) conduta ",{"d":"e/ou funcional"},{"i":"ou funcional, no caso de servidor público"},";"]},
    {"estilo":"subalinea","segs":["I) assiduidade; e"]},
    {"estilo":"subitem","novo":true,"segs":[{"t":"7.2. ","b":true},"Os casos omissos serão resolvidos pelo Titular."]},
    {"tipo":"tabela","larguras":[5600,3755],"centralizar":[1],"linhas":[
      ["Evento","Data-limite"],
      ["Votação",[{"d":"Até 28FEV"},{"i":"Da publicação da matéria até 28FEV"}]],
      {"novo":true,"celulas":["Entrega do Relatório ao Titular","Até 07MAR"]}
    ]},
    {"estilo":"item","segs":["8. VIGÊNCIA"]},
    {"segs":["Esta Ordem Interna entra em vigor na presente data."]},
    {"estilo":"item","segs":["9. CANCELAMENTO"]},
    {"manterProx":true,"segs":["Esta Ordem Interna cancela a de nº 01-01."]},
    {"tipo":"assinatura","nome":"NOME DO TITULAR","posto":"Cargo","cargo":"Titular","digital":true},
    {"estilo":"esquerda","manterProx":true,"segs":["Distribuição:"]},
    {"estilo":"esquerda","manterProx":true,"segs":["OE-02"]},
    {"estilo":"esquerda","segs":["Arquivo"]},
    {"tipo":"secao","marcacao":"OE 01-01\nAnexo {A}","rodape":"A"},
    {"estilo":"centro","negrito":true,"segs":["NOME DA ORGANIZAÇÃO"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["ORGANIZAÇÃO EXEMPLO"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["TÍTULO DO ANEXO"]},
    {"estilo":"nota","soMarcada":true,"segs":["Arte atual (referência):"]}
  ]
}
```
- Segmento: `"texto"` normal | `{"t":..., "b":true, "u":true, "it":true, "size":10}` com formatação | `{"i":...}` **acrescentado** (inserção rastreada; fica na versão limpa) | `{"d":...}` **retirado** (exclusão rastreada; some na versão limpa).
- Estilos de parágrafo (recuos do manual): `item` (título do item, negrito, na margem, 1 linha antes; alias `titulo`), `texto` (padrão: texto do item, 1ª linha a 0,5 cm; alias `corpo`), `subitem` (1ª linha a 0,5 cm; o número vem como `{"t":"2.1. ","b":true}`), `texto_sub` (texto abaixo de subitem com título, 1ª linha a 1,0 cm), `alinea` (1,0 cm), `subalinea` (1,5 cm), `oficio` (item de Of/Memo/CP/Desp, 1ª linha a 2,5 cm), `of_sub` (subitem de correspondência, 3,0 cm), `of_alinea` (3,5 cm), `of_subalinea` (4,0 cm), `campo` (Assunto:/Referência:/Anexo: com tabulação e recuo deslocado a 2,5 cm; usar `\t` depois do rótulo, e `"\tB) ..."` para a 2ª linha), `titulo_doc` (centro, negrito), `centro`, `direita`, `esquerda`, `nota` (9 pt itálico). Opções: `novo` (parágrafo inteiro acrescentado), `negrito`, `italico`, `tamanho`, `recuo` (em twips; 1 cm = 567), `antes`/`depois` (em twips), `manterProx`, `soMarcada` (não aparece na versão limpa; na marcada entra como conteúdo excluído, que some ao aceitar e volta ao rejeitar; bom para "arte atual (referência)").
- Documento: `marcacao` (canto superior direito a partir da 2ª página; "\n" quebra linha; "{A}" sai sublinhado), `nup` (rodapé à direita, para os documentos que exigem número de protocolo), `paginar` (false desliga a numeração; documento de uma página já sai sem número), `fonte` (padrão Calibri), `margens` (twips), `autor` (nome que aparece em cada alteração; padrão "Assistente"), `data` (data/hora ISO das alterações; padrão: agora), `copiaColorida` (true gera também a cópia visual em cor fixa, não rastreável), `legenda` (texto da legenda, usado só na cópia em cores).
- Blocos especiais: `{"tipo":"assinatura","nome","posto","cargo","digital":true|"autenticado"|false,"extra":[...]}` (3 linhas em branco + bloco centralizado; `digital:true` põe a moldura "ASSINADO DIGITALMENTE", prevista para assinatura digital conforme o manual: usar quando o original já traz a moldura ou o usuário confirmar o meio de assinatura); `{"tipo":"secao","marcacao":"OE 01-01\nAnexo {A}","rodape":"A"}` abre um anexo em seção nova, com a marcação já na 1ª página e numeração "- A-1 de N -"; `{"tipo":"vazio","n":2}` linhas em branco; `quebra`, `imagem` (`novo:true` = imagem acrescentada, inserção rastreada; `soMarcada:true` = imagem antiga de referência, exclusão rastreada que some ao aceitar), `tabela`.
- Tabela: `larguras` em twips, somando até 9355 (largura útil com margens 3,0/1,5 cm); a 1ª linha é cabeçalho, a menos que `"cabecalho":false`; `centralizar` recebe os índices das colunas; `alturaMin` serve para linhas em branco de formulário; linha nova = `{"novo":true,"celulas":[...]}`; linha retirada = todas as células só com `{"d":...}` (some da versão limpa); tabela inteira nova = `"novo":true`. Na marcada, linha nova vira inserção de linha e linha retirada vira exclusão de linha (rastreáveis).
- Mudança de número de item ou subitem: `{"t":"4.","b":true},{"d":"5","b":true},{"i":"6","b":true},{"t":". ","b":true}`.
- **Bloco de assinatura**: usar `manterProx:true` no texto do CANCELAMENTO (ou da VIGÊNCIA) e em cada linha da distribuição até a penúltima, para o bloco não partir entre páginas.
- Cuidado com espaços na fronteira entre `d` e `i`: a versão limpa tem que ler naturalmente. Conferir no passo 6.

**Gerador** (salvar como `minuta.js` na pasta do spec; a biblioteca `docx` já vem instalada; se `require('docx')` falhar, rodar `npm install docx`). Ele já aplica o padrão do manual: Calibri 12, margens 3,0/1,5/2,0 cm, recuos de 0,5/1,0/1,5/2,5 cm, marcação no canto superior direito a partir da 2ª página, rodapé "- n de N -" (na versão limpa o total de cada seção é medido numa 2ª passada pelo LibreOffice; na minuta marcada o total é campo do Word, que continua certo depois de aceitar as alterações; documento limpo de uma página não é numerado), anexos em seção própria com numeração reiniciada. A minuta marcada sai com `trackRevisions` ligado e **sem a faixa de legenda** (texto fora das alterações ficaria no documento depois de "Aceitar todas"):
```javascript
// minuta.js — gera a minuta revisada e a versão limpa a partir de um spec JSON,
// no padrão do manual de redação da organização.
// Uso: node minuta.js spec.json
//   -> <saida>_minuta_marcada.docx  CONTROLE DE ALTERAÇÕES NATIVO do Word (w:ins / w:del, autor e data):
//                                    o usuário aceita ou rejeita cada alteração em Revisão > Aceitar/Rejeitar
//   -> <saida>_versao_limpa.docx    tudo aplicado, sem marcação
//   -> <saida>_minuta_cores.docx    (só se spec.copiaColorida = true) cópia visual, cor fixa no texto
//                                    (vermelho tachado / azul), para leitura e impressão; NÃO é rastreável
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, InsertedTextRun, DeletedTextRun, AlignmentType, Table, TableRow, TableCell,
  WidthType, BorderStyle, ImageRun, ShadingType, VerticalAlign, PageBreak, Header, Footer, PageNumber, TabStopType,
} = require('docx');

const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const FONT = spec.fonte || 'Calibri';        // manual: Carlito ou Calibri (Word troca Carlito<->Calibri sem mudar métrica)
const SZ = (spec.tamanho || 12) * 2;
const RED = 'C00000', BLUE = '0070C0';
const AUTOR = spec.autor || 'Assistente';                                        // autor que aparece em cada alteração
const DATA = spec.data || new Date().toISOString().replace(/\.\d+Z$/, 'Z');  // data/hora das alterações (ISO 8601)
const CM = (c) => Math.round(c * 567);         // centímetros -> twips
const PAGE_W = 11906, PAGE_H = 16838;          // A4
const M = { top: CM(2), bottom: CM(2), left: CM(3), right: CM(1.5), ...(spec.margens || {}) }; // manual (margens)
const TW = PAGE_W - M.left - M.right;          // largura útil (9355 twips = 16,5 cm)
const dir = path.dirname(path.resolve(process.argv[2]));

// recuo da 1ª linha por estilo (manual – forma gráfica da ordem interna)
const RECUO = {
  of_sub: CM(3.0),    // correspondência (modelo do Memo, cap. 15): subitem 2.1.
  of_alinea: CM(3.5), //   alínea a)
  of_subalinea: CM(4.0), // subalínea I)
  item: 0,            // "1. PROPÓSITO" na margem, negrito
  texto: CM(0.5),     // texto do item
  subitem: CM(0.5),   // "2.1." (número em negrito) ou "2.1. Título"
  texto_sub: CM(1.0), // texto abaixo de subitem com título
  alinea: CM(1.0),    // a) ...
  subalinea: CM(1.5), // I) ...
  oficio: CM(2.5),    // itens de Of/Memo/CP: "1. ..." com a 1ª linha a 2,5 cm
};
const ALIAS = { corpo: 'texto', titulo: 'item' };

// modo: 'limpa' | 'track' (controle de alterações nativo) | 'cores' (cor fixa, cópia visual)
// TOT: total de páginas de cada seção (medido), p/ "- n de N -"; dinamico: usa o campo do Word em vez do número fixo
function build(modo, TOT, dinamico) {
  const CLEAN = modo === 'limpa', TRACK = modo === 'track', CORES = modo === 'cores';
  let REV = 100;                                    // w:id único de cada alteração
  const rev = () => ({ id: REV++, author: AUTOR, date: DATA });

  // base.novo = parágrafo/linha inteira acrescentada; base.apagado = parágrafo inteiro retirado (só na marcada)
  const runs = (segs, base = {}) => {
    const out = [];
    for (const s0 of segs || []) {
      const s = typeof s0 === 'string' ? { t: s0 } : s0;
      const o = {
        font: FONT, size: s.size ? s.size * 2 : base.size || SZ,
        bold: s.b ?? base.b, italics: s.it ?? base.it, underline: (s.u ?? base.u) ? {} : undefined,
      };
      if (s.t !== undefined) {
        if (TRACK && base.novo) out.push(new InsertedTextRun({ ...o, text: s.t, ...rev() }));
        else if (TRACK && base.apagado) out.push(new DeletedTextRun({ ...o, text: s.t, ...rev() }));
        else out.push(new TextRun({ ...o, text: s.t, color: base.novo && CORES ? BLUE : undefined }));
      } else if (s.i !== undefined) {
        if (TRACK) out.push(new InsertedTextRun({ ...o, text: s.i, ...rev() }));
        else out.push(new TextRun({ ...o, text: s.i, color: CORES ? BLUE : undefined }));
      } else if (s.d !== undefined && !CLEAN) {
        if (TRACK) out.push(new DeletedTextRun({ ...o, text: s.d, ...rev() }));
        else out.push(new TextRun({ ...o, text: s.d, color: RED, strike: true }));
      }
    }
    return out;
  };
  // marca de parágrafo inserida/retirada: sem ela, "rejeitar" deixa um parágrafo vazio e "aceitar" não junta
  const marca = (b) => TRACK && b.novo ? { insertion: rev() } : TRACK && b.soMarcada ? { deletion: rev() } : undefined;

  const para = (b) => {
    const est = ALIAS[b.estilo] || b.estilo || 'texto';
    const just = ['texto', 'subitem', 'texto_sub', 'alinea', 'subalinea', 'oficio', 'of_sub', 'of_alinea', 'of_subalinea'].includes(est);
    const al = { centro: AlignmentType.CENTER, titulo_doc: AlignmentType.CENTER, direita: AlignmentType.RIGHT }[est]
      || (just ? AlignmentType.JUSTIFIED : AlignmentType.LEFT);
    const campo = est === 'campo';               // "Assunto:<TAB>texto" com texto alinhado a 2,5 cm
    const recuo = b.recuo !== undefined ? b.recuo : (RECUO[est] || 0);
    return new Paragraph({
      alignment: al,
      indent: campo ? { left: CM(2.5), hanging: CM(2.5) } : (recuo ? { firstLine: recuo } : undefined),
      tabStops: campo ? [{ type: TabStopType.LEFT, position: CM(2.5) }] : undefined,
      spacing: { before: b.antes ?? (est === 'item' ? 280 : 0), after: b.depois ?? 0, line: 240 },
      keepNext: b.manterProx ?? (est === 'item'), keepLines: true,
      run: marca(b),
      children: runs(b.segs, {
        b: b.negrito ?? ['item', 'titulo_doc'].includes(est), it: b.italico ?? (est === 'nota'),
        size: b.tamanho ? b.tamanho * 2 : (est === 'nota' ? 18 : SZ), novo: b.novo, apagado: TRACK && b.soMarcada,
      }),
    });
  };

  const bd = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
  const nob = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  const ehRetirada = (ln) => ln.every(c => Array.isArray(c) && c.every(s => typeof s === 'object' && s.d !== undefined));
  const tabela = (b) => {
    const n0 = Array.isArray(b.linhas[0]) ? b.linhas[0].length : b.linhas[0].celulas.length;
    const larg = b.larguras || Array(n0).fill(Math.floor(TW / n0));
    const total = larg.reduce((a, c) => a + c, 0);
    return new Table({
      width: { size: total, type: WidthType.DXA }, columnWidths: larg,
      rows: b.linhas.filter((ln0) => {   // na versão limpa, some a linha toda retirada
        const ln = Array.isArray(ln0) ? ln0 : ln0.celulas;
        return !(CLEAN && ehRetirada(ln));
      }).map((ln0, r) => {
        const ln = Array.isArray(ln0) ? ln0 : ln0.celulas;           // linha: [..] ou {novo:true, celulas:[..]}
        const novoLn = b.novo || (!Array.isArray(ln0) && ln0.novo);
        const retLn = ehRetirada(ln);
        const cab = b.cabecalho !== false && r === 0;
        return new TableRow({
          cantSplit: true, tableHeader: cab, height: b.alturaMin ? { value: b.alturaMin, rule: 'atLeast' } : undefined,
          insertion: TRACK && novoLn ? rev() : undefined,            // linha nova = <w:trPr><w:ins/>
          deletion: TRACK && retLn ? rev() : undefined,              // linha retirada = <w:trPr><w:del/>
          children: ln.map((c, k) => new TableCell({
            width: { size: larg[k], type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd },
            verticalAlign: VerticalAlign.CENTER, margins: { top: 40, bottom: 40, left: 90, right: 90 },
            shading: cab ? { type: ShadingType.CLEAR, fill: 'F2F2F2', color: 'auto' } : undefined,
            children: [new Paragraph({
              alignment: cab || (b.centralizar || []).includes(k) ? AlignmentType.CENTER : AlignmentType.LEFT,
              run: TRACK && novoLn ? { insertion: rev() } : TRACK && retLn ? { deletion: rev() } : undefined,
              children: runs(typeof c === 'string' ? [c] : c, { b: cab, size: (b.tamanho || spec.tamanho || 12) * 2, novo: novoLn }),
            })],
          })),
        });
      }),
    });
  };

  // bloco de assinatura (manual (assinatura)): 4 linhas abaixo do texto, NOME/Posto/Cargo centralizados e,
  // se digital, "ASSINADO DIGITALMENTE" em maiúsculas dentro de borda simples
  const assinatura = (b) => {
    const out = [];
    for (let k = 0; k < (b.espaco ?? 3); k++) out.push(new Paragraph({ keepNext: true, run: marca(b), children: [] }));
    for (const l of [b.nome, b.posto, b.cargo, ...(b.extra || [])].filter(Boolean))
      out.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, run: marca(b), children: runs(typeof l === 'string' ? [l] : l, { novo: b.novo }) }));
    if (b.digital !== false) {
      const txt = b.digital === 'autenticado' ? 'AUTENTICADO DIGITALMENTE' : 'ASSINADO DIGITALMENTE';
      const w = CM(6.2);
      out.push(new Table({
        width: { size: w, type: WidthType.DXA }, columnWidths: [w], alignment: AlignmentType.CENTER,
        rows: [new TableRow({ cantSplit: true, insertion: TRACK && b.novo ? rev() : undefined, children: [new TableCell({
          width: { size: w, type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd },
          margins: { top: 0, bottom: 0, left: 40, right: 40 },
          children: [new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, run: marca(b), children: runs([txt], { novo: b.novo }) })],
        })] })],
      }));
    }
    return out;
  };

  // cabeçalho (marcação no canto superior direito) e rodapé (NUP à direita + "- n de N -" centralizado)
  // "{A}" na marcação sai sublinhado: "OE 03-18\nAnexo {A}" (manual (marcação))
  const cab = (texto) => new Header({ children: String(texto || '').split('\n').filter(Boolean).map(l =>
    new Paragraph({ alignment: AlignmentType.RIGHT, children: l.split(/\{([^}]*)\}/).map((p, k) =>
      new TextRun({ text: p, font: FONT, size: SZ, underline: k % 2 ? {} : undefined })) })) });
  const rod = (prefixo, nup, tot, principal) => new Footer({ children: [
    ...(nup ? [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: nup, font: FONT, size: SZ })] })] : []),
    // documento de uma página não é numerado (manual (paginação)); "tot" vem da versão limpa, que é o texto final
    ...(spec.paginar === false || (principal && tot === 1) ? [] : [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ font: FONT, size: SZ,
      children: ['- ' + (prefixo ? prefixo + '-' : ''), PageNumber.CURRENT, ' de ',
        (tot && !dinamico) ? String(tot) : (principal ? PageNumber.TOTAL_PAGES : PageNumber.TOTAL_PAGES_IN_SECTION), ' -'] })] })]),
  ] });

  // seções: a 1ª é o documento; cada {"tipo":"secao"} abre uma nova (anexo), com numeração reiniciada
  const secoes = [{ marcacao: spec.marcacao, primeira: false, rodape: '', nup: spec.nup, children: [] }];
  // Legenda só na cópia em cores. No arquivo com controle de alterações NÃO entra texto fora das alterações:
  // ele ficaria no documento depois de "Aceitar todas".
  if (CORES) secoes[0].children.push(new Paragraph({
    spacing: { after: 120 },
    border: { top: { style: BorderStyle.SINGLE, size: 4, color: '808080', space: 4 }, bottom: { style: BorderStyle.SINGLE, size: 4, color: '808080', space: 4 } },
    children: [
      new TextRun({ text: 'MINUTA – Legenda: ', font: FONT, size: 20, bold: true, color: '595959' }),
      new TextRun({ text: 'texto retirado', font: FONT, size: 20, color: RED, strike: true }),
      new TextRun({ text: '  |  ', font: FONT, size: 20, color: '595959' }),
      new TextRun({ text: 'texto acrescentado', font: FONT, size: 20, color: BLUE }),
      ...(spec.legenda ? [new TextRun({ text: '  |  ' + spec.legenda, font: FONT, size: 20, color: '595959' })] : []),
    ],
  }));
  for (const b of spec.blocos) {
    if (CLEAN && b.soMarcada) continue;
    const ch = secoes[secoes.length - 1].children;
    if (b.tipo === 'secao') secoes.push({ marcacao: b.marcacao, primeira: b.marcacaoNaPrimeira !== false, rodape: b.rodape || '', nup: b.nup, children: [] });
    else if (b.tipo === 'tabela') ch.push(tabela(b));
    else if (b.tipo === 'assinatura') ch.push(...assinatura(b));
    else if (b.tipo === 'imagem') {
      const f = path.resolve(dir, b.arquivo);
      const tipoImg = path.extname(f).slice(1).replace('jpeg', 'jpg');
      // imagem acrescentada = ins; imagem só da marcada (arte antiga de referência) = del
      const tr = TRACK && b.novo ? { insertion: rev() } : TRACK && b.soMarcada ? { deletion: rev() } : {};
      ch.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: b.depois ?? 60 }, keepNext: b.manterProx,
        run: marca(b),
        children: [new ImageRun({ type: tipoImg, data: fs.readFileSync(f), transformation: { width: b.largura, height: b.altura }, ...tr })] }));
    } else if (b.tipo === 'quebra') ch.push(new Paragraph({ run: marca(b), children: [new PageBreak()] }));
    else if (b.tipo === 'vazio') for (let k = 0; k < (b.n || 1); k++) ch.push(new Paragraph({ keepNext: b.manterProx, run: marca(b), children: [] }));
    else ch.push(para(b));
  }
  return new Document({
    title: spec.titulo || spec.saida,
    creator: AUTOR, lastModifiedBy: AUTOR,
    features: TRACK ? { trackRevisions: true } : undefined,   // novas edições do usuário também ficam rastreadas
    styles: { default: { document: { run: { font: FONT, size: SZ } } } },
    sections: secoes.map((s, i) => ({
      properties: {
        titlePage: !s.primeira,                        // doc principal: sem marcação na 1ª página
        page: { size: { width: PAGE_W, height: PAGE_H }, margin: M, pageNumbers: { start: 1 } },
      },
      headers: { default: cab(s.marcacao), first: cab(s.primeira ? s.marcacao : '') },
      footers: { default: rod(s.rodape, s.nup, TOT && TOT[i], i === 0), first: rod(s.rodape, s.nup, TOT && TOT[i], i === 0) },
      children: s.children,
    })),
  });
}

// conta as páginas de cada seção renderizando com o LibreOffice (o campo SECTIONPAGES não aparece no LibreOffice)
function totais(arq) {
  try {
    const { execSync } = require('child_process');
    const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'min-'));
    execSync(`soffice --headless --convert-to pdf --outdir "${tmp}" "${arq}"`, { stdio: 'ignore', timeout: 120000 });
    const pdf = path.join(tmp, path.basename(arq).replace(/\.docx$/, '.pdf'));
    const n = +/Pages:\s+(\d+)/.exec(execSync(`pdfinfo "${pdf}"`).toString())[1];
    const tot = [];
    for (let p = 1; p <= n; p++) {
      const t = execSync(`pdftotext -f ${p} -l ${p} -layout "${pdf}" -`).toString();
      const m = [...t.matchAll(/- (?:[A-Z0-9]+-)*(\d+) de/g)].pop();
      if (!m || +m[1] === 1) tot.push(1); else tot[tot.length - 1]++;
    }
    return tot;
  } catch (e) { return null; }
}

(async () => {
  const base = path.resolve(dir, spec.saida);
  const grava = async (arq, doc) => fs.writeFileSync(arq, await Packer.toBuffer(doc));

  // 1) versão limpa = texto final; o total de páginas dela vale para todos os arquivos
  const limpa = base + '_versao_limpa.docx';
  await grava(limpa, build('limpa'));
  const tot = spec.paginar === false ? null : totais(limpa);
  if (tot) await grava(limpa, build('limpa', tot));
  console.log('ok', limpa, tot ? 'páginas por seção: ' + tot.join(', ') : '');

  // 2) minuta marcada com controle de alterações nativo (rodapé com campo de página: continua certo depois de aceitar)
  const marcada = base + '_minuta_marcada.docx';
  await grava(marcada, build('track', tot, true));
  console.log('ok', marcada, '(controle de alterações nativo, autor "' + AUTOR + '")');

  // 3) opcional: cópia visual em cores fixas, só para leitura e impressão
  if (spec.copiaColorida) {
    const cores = base + '_minuta_cores.docx';
    await grava(cores, build('cores'));
    const t2 = spec.paginar === false ? null : totais(cores);
    if (t2) await grava(cores, build('cores', t2));
    console.log('ok', cores, '(cor fixa, não rastreável)');
  }
})();
```

### 5A. Fluxogramas: sempre no padrão BPMN, colorido
**Todo fluxograma que entrar na minuta (anexo novo, refeito ou corrigido) sai no padrão BPMN 2.0, colorido e em 300 dpi**, mesmo que o original seja um fluxograma simples de caixas e losangos. Na análise, se o fluxograma original não segue BPMN, apontar em Estilo/Formatação e refazer.

Elementos obrigatórios:
- **Sem faixa de título** no topo do diagrama (o nome do processo já está no título do anexo). **Uma raia por responsável** (setor, chefia, titular, secretaria etc.). Raias verticais, porque a página é A4 retrato.
- **Evento de início** (círculo de borda fina verde) e **evento de fim** (círculo de borda grossa vermelha), com rótulo.
- **Tarefa** = retângulo de cantos arredondados, azul, com **verbo no infinitivo** ("Analisar a minuta", "Divulgar no boletim interno").
- **Gateway exclusivo** = losango amarelo com "X", pergunta ao lado ("De acordo?") e **as duas saídas rotuladas** ("Sim" em verde e "Não" em vermelho). Nunca deixar um losango sem pergunta ou uma saída sem rótulo.
- Fluxo de sequência = seta contínua. Fluxo de mensagem (`"mensagem": true`) = tracejada. Todo retorno ("Não") volta pela lateral da raia de destino; retornos para a mesma tarefa **podem compartilhar a mesma linha**, mas **toda linha de retorno leva pontas de seta vermelhas no meio de cada trecho** (horizontal e vertical), para o sentido de volta ficar visível.
- Legenda de símbolos no rodapé. Toda figura com texto: **nenhuma caixa em branco**.
- Quando o original tem caixas vazias, completar com as etapas coerentes com o texto do documento e **declarar em "Escolhas que fiz" que o conteúdo é proposta a confirmar**.

Montar um `fluxo.json` e rodar o gerador. `raia` é o índice da raia; `passo` é a linha, de cima para baixo, com um nó por passo.
```json
{"saida":"fluxograma_bpmn.png",
 "raias":["Setor de origem","Chefia imediata","Titular","Secretaria"],
 "nos":[
  {"id":"ini","tipo":"inicio","raia":0,"passo":0,"texto":"Necessidade identificada"},
  {"id":"t1","tipo":"tarefa","raia":0,"passo":1,"texto":"Elaborar a minuta e formatar conforme o manual"},
  {"id":"t2","tipo":"tarefa","raia":1,"passo":2,"texto":"Analisar a minuta"},
  {"id":"g1","tipo":"gateway","raia":1,"passo":3,"texto":"De acordo?"},
  {"id":"t3","tipo":"tarefa","raia":2,"passo":4,"texto":"Apreciar e assinar o documento"},
  {"id":"t4","tipo":"tarefa","raia":3,"passo":5,"texto":"Divulgar no boletim interno e disponibilizar na intranet"},
  {"id":"fim","tipo":"fim","raia":3,"passo":6,"texto":"Documento em vigor"}
 ],
 "fluxos":[{"de":"ini","para":"t1"},{"de":"t1","para":"t2"},{"de":"t2","para":"g1"},
  {"de":"g1","para":"t3","rotulo":"Sim"},{"de":"g1","para":"t1","rotulo":"Não"},
  {"de":"t3","para":"t4"},{"de":"t4","para":"fim"}]}
```
`pool` é opcional: só incluir (faixa azul-marinho com título) se o usuário pedir. Tipos de nó: `inicio`, `fim`, `tarefa`, `gateway`, `intermediario` (evento intermediário, laranja), `documento` (lilás).

**Gerador** (salvar como `bpmn.py`; usa matplotlib):
```python
# bpmn.py — desenha fluxograma no padrão BPMN 2.0 (colorido, 300 dpi) a partir de um JSON.
# Uso: python3 bpmn.py fluxo.json  -> PNG em <saida>
import json, sys, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle

spec = json.load(open(sys.argv[1], encoding='utf-8'))
plt.rcParams['font.family'] = 'DejaVu Sans'
COR = {  # paleta BPMN (fundo, contorno)
    'inicio': ('#E8F5E9', '#2E7D32'), 'fim': ('#FFEBEE', '#C62828'),
    'tarefa': ('#E3F2FD', '#1565C0'), 'gateway': ('#FFF8E1', '#F9A825'),
    'intermediario': ('#FFF3E0', '#EF6C00'), 'documento': ('#F3E5F5', '#6A1B9A'),
}
POOL = spec.get('corPool', '#1F3864')
RAIAS = spec['raias']
LW, SH, HDR = 4.2, 2.2, 0.9          # largura da raia, altura do passo, faixa do cabeçalho
TW, TH, R, GW = 2.9, 1.35, 0.42, 1.0  # tarefa (larg, alt), raio de evento, meia-diagonal do gateway
nos = {n['id']: n for n in spec['nos']}
nP = max(n['passo'] for n in spec['nos']) + 1
W, H = LW * len(RAIAS), SH * nP
def pos(n): return (n['raia'] * LW + LW / 2, H - (n['passo'] + 0.5) * SH)

fig, ax = plt.subplots(figsize=((W + 0.4) / 2.54 * 1.25, (H + HDR * 2 + 0.6) / 2.54 * 1.25), dpi=300)
ax.set_xlim(-0.2, W + 0.2); ax.set_ylim(-0.4, H + HDR * (2 if spec.get('pool') else 1) + 0.2); ax.axis('off'); ax.set_aspect('equal')
# pool e raias (vertical, para página A4 retrato)
if spec.get('pool'):  # faixa de título do pool: opcional (padrão: sem título, o nome já está no anexo)
    ax.add_patch(Rectangle((0, H + HDR), W, HDR, fc=POOL, ec=POOL))
    ax.text(W / 2, H + HDR * 1.5, spec['pool'], color='white', ha='center', va='center', fontsize=9, fontweight='bold')
for i, r in enumerate(RAIAS):
    ax.add_patch(Rectangle((i * LW, 0), LW, H, fc='#FAFAFA' if i % 2 == 0 else '#F0F4F8', ec='#90A4AE', lw=1))
    ax.add_patch(Rectangle((i * LW, H), LW, HDR, fc='#D6E0EC', ec='#90A4AE', lw=1))
    ax.text(i * LW + LW / 2, H + HDR / 2, '\n'.join(textwrap.wrap(r, 22)), ha='center', va='center', fontsize=7, fontweight='bold', color=POOL, linespacing=0.95)

def borda(n, lado):  # ponto de conexão: 'c'ima, 'b'aixo, 'e'squerda, 'd'ireita
    x, y = pos(n); t = n['tipo']
    hw, hh = (TW / 2, TH / 2) if t in ('tarefa', 'documento') else ((GW, GW) if t == 'gateway' else (R, R))
    return {'c': (x, y + hh), 'b': (x, y - hh), 'e': (x - hw, y), 'd': (x + hw, y)}[lado]

for n in spec['nos']:
    x, y = pos(n); t = n['tipo']; fc, ec = COR[t]
    txt = '\n'.join(textwrap.wrap(n.get('texto', ''), 22))
    if t in ('tarefa', 'documento'):
        ax.add_patch(FancyBboxPatch((x - TW / 2, y - TH / 2), TW, TH, boxstyle='round,pad=0,rounding_size=0.25', fc=fc, ec=ec, lw=1.6))
        ax.text(x, y, txt, ha='center', va='center', fontsize=6.4)
    elif t == 'gateway':
        ax.add_patch(Polygon([(x, y + GW), (x + GW, y), (x, y - GW), (x - GW, y)], fc=fc, ec=ec, lw=1.6))
        ax.plot([x - .28, x + .28], [y - .28, y + .28], color=ec, lw=2); ax.plot([x - .28, x + .28], [y + .28, y - .28], color=ec, lw=2)
        ax.text(x + GW + 0.1, y + 0.45, txt, ha='left', va='bottom', fontsize=6.2, fontweight='bold')
    else:
        lw = {'inicio': 1.6, 'fim': 3.6, 'intermediario': 1.6}[t]
        ax.add_patch(Circle((x, y), R, fc=fc, ec=ec, lw=lw))
        if t == 'intermediario': ax.add_patch(Circle((x, y), R - 0.08, fc='none', ec=ec, lw=1.2))
        ax.text(x + R + 0.15, y, txt, ha='left', va='center', fontsize=6.2)

def ponta(x1, y1, x2, y2):  # ponta de seta vermelha no meio de um trecho de retorno, indicando o sentido
    L = abs(x2 - x1) + abs(y2 - y1)
    if L < 0.8: return
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    ax.annotate('', xy=(mx + (x2 - x1) / L * 0.01, my + (y2 - y1) / L * 0.01), xytext=(mx, my),
                arrowprops=dict(arrowstyle='-|>', color='#C62828', lw=1.2, mutation_scale=12))

def seta(pts, rot=None, trac=False):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1] + (xs[-1],), ys, color='#37474F', lw=1.2, ls='--' if trac else '-', solid_joinstyle='miter')
    ax.annotate('', xy=pts[-1], xytext=pts[-2], arrowprops=dict(arrowstyle='-|>', color='#37474F', lw=1.2, mutation_scale=9))
    if rot:
        (x0, y0), (x1, y1) = pts[0], pts[1]
        ax.text(x0 + (0.12 if x1 >= x0 else -0.12), y0 + (-0.12 if y1 <= y0 else 0.12), rot, fontsize=6.2, fontweight='bold',
                color='#2E7D32' if rot.lower().startswith('s') else '#C62828', ha='left' if x1 >= x0 else 'right', va='top')

corr = {}   # corredores de retorno: (x, y de chegada) -> alturas onde cada retorno entra
for f in spec['fluxos']:
    a, b = nos[f['de']], nos[f['para']]
    (xa, ya), (xb, yb) = pos(a), pos(b)
    if b['passo'] > a['passo']:                       # fluxo para a frente (para baixo)
        if a['raia'] == b['raia']: pts = [borda(a, 'b'), borda(b, 'c')]
        else:
            s = borda(a, 'd' if xb > xa else 'e'); pts = [s, (xb, s[1]), borda(b, 'c')]
    else:                                             # retorno (loop para cima): corredor na borda da raia de destino
        cx = b['raia'] * LW + 0.2                     # retornos ao mesmo destino compartilham o corredor
        s = borda(a, 'e' if xb <= xa else 'd'); e = borda(b, 'e')
        pts = [s, (cx, s[1]), (cx, e[1]), e]
        ponta(s[0], s[1], cx, s[1])                   # sentido no trecho horizontal
        corr.setdefault((cx, e[1]), []).append(s[1])
    seta(pts, f.get('rotulo'), f.get('mensagem', False))

for (cx, ye), ys in corr.items():                    # corredor compartilhado: uma ponta por trecho, sem repetir
    marcos = sorted(set(ys))
    for y1, y2 in zip(marcos, marcos[1:] + [ye]): ponta(cx, y1, cx, y2)

if spec.get('legenda', True):
    lx = 0.3; ly = -0.15
    for t, nome in [('inicio', 'Início'), ('tarefa', 'Tarefa'), ('gateway', 'Decisão'), ('fim', 'Fim')]:
        fc, ec = COR[t]
        if t == 'tarefa': ax.add_patch(FancyBboxPatch((lx - .2, ly - .12), .4, .24, boxstyle='round,pad=0,rounding_size=0.05', fc=fc, ec=ec, lw=1))
        elif t == 'gateway': ax.add_patch(Polygon([(lx, ly + .15), (lx + .15, ly), (lx, ly - .15), (lx - .15, ly)], fc=fc, ec=ec, lw=1))
        else: ax.add_patch(Circle((lx, ly), .13, fc=fc, ec=ec, lw=1 if t == 'inicio' else 2))
        ax.text(lx + .3, ly, nome, fontsize=6, va='center'); lx += 2.1
plt.savefig(spec['saida'], dpi=300, bbox_inches='tight', facecolor='white')
print('ok', spec['saida'])
```

Rodar `python3 bpmn.py fluxo.json` e **LER o PNG** para conferir se há texto saindo da caixa, setas cruzando figuras ou **alguma linha de retorno sem a ponta vermelha indicando o sentido**. Se houver, encurtar o texto ou mudar `passo`/`raia`. Inserir na minuta como bloco `{"tipo":"imagem","arquivo":"fluxograma_bpmn.png","largura":430,"altura":<proporcional>}`, com a largura em pixels a 96 ppp (430 ≈ 11,4 cm). Na minuta marcada, pôr a arte original numa página final com `soMarcada:true` ("Arte atual (referência)": exclusão rastreada, some ao aceitar) e uma `nota` `soMarcada` explicando o que mudou no fluxograma; a arte nova entra como `imagem` com `novo:true`, para que "Rejeitar" devolva só a antiga.

### 6. Conferir antes de entregar
O que prova que o controle de alterações funciona: **Aceitar todas = versão limpa** e **Rejeitar todas = documento original**.
```bash
node minuta.js spec.json
# 1) esquema. Validar o .docx com a ferramenta de validação de .docx do seu ambiente
# 2) o controle tem de ser nativo e sem cor fixa
unzip -p X_minuta_marcada.docx word/document.xml | grep -o '<w:ins \|<w:del \|<w:delText' | sort | uniq -c   # tem de haver w:ins, w:del e w:delText
unzip -p X_minuta_marcada.docx word/document.xml | grep -c 'C00000\|0070C0'                                  # tem de dar 0
# 3) ACEITAR TODAS = versão limpa (ferramenta de aceitar alterações do seu ambiente)
diff <(pandoc -t plain --wrap=none aceita.docx | grep -v '^\s*$') <(pandoc -t plain --wrap=none X_versao_limpa.docx | grep -v '^\s*$')   # tem de voltar vazio
# 4) REJEITAR TODAS = documento que o usuário enviou (script rejeitar.py, logo abaixo)
python rejeitar.py X_minuta_marcada.docx rejeita.docx
diff <(pandoc -t plain --wrap=none rejeita.docx | grep -v '^\s*$') <(pandoc -t plain --wrap=none ORIGINAL.docx | grep -v '^\s*$')   # se o original for .docx; se for PDF, ler rejeita.docx e comparar com o original
# 5) aparência e texto final
soffice --headless --convert-to pdf X_minuta_marcada.docx
pdftoppm -jpeg -r 70 X_minuta_marcada.pdf chk               # LER as páginas: tachado nas retiradas, sublinhado nos acréscimos, barras laterais de revisão, tabelas, assinatura inteira
pandoc -t plain X_versao_limpa.docx                          # a versão limpa deve ler como texto final correto
pdffonts X_versao_limpa.pdf                                  # deve mostrar a fonte do manual, nunca Times
grep -n -E "alínea [a-z]\)|item [0-9]+\.[0-9]" <(pandoc -t plain X_versao_limpa.docx)   # citação de alínea com ")" ou subitem chamado de item
grep -n -i "revogam-se\|automaticamente cancelad" <(pandoc -t plain X_versao_limpa.docx)   # deve voltar vazio
grep -n -E "referências [A-Z] e [A-Z]" <(pandoc -t plain X_versao_limpa.docx)   # deve voltar vazio: citação coletiva é "as referências", sem letras
```
**rejeitar.py** (rejeita todas as alterações de um .docx via LibreOffice; salvar na pasta do spec):
```python
"""Rejeita todas as alterações de um .docx via LibreOffice."""
import shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, "<caminho-da-skill-docx>/scripts")  # ajuste para o seu ambiente
from office.soffice import get_soffice_env

PROFILE = "/tmp/libreoffice_reject_profile"
MACRO_DIR = Path(f"{PROFILE}/user/basic/Standard")
MACRO = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">
<script:module xmlns:script="http://openoffice.org/2000/script" script:name="Module1" script:language="StarBasic">
    Sub RejectAllTrackedChanges()
        Dim document As Object
        Dim dispatcher As Object
        document = ThisComponent.CurrentController.Frame
        dispatcher = createUnoService("com.sun.star.frame.DispatchHelper")
        dispatcher.executeDispatch(document, ".uno:RejectAllTrackedChanges", "", 0, Array())
        ThisComponent.store()
        ThisComponent.close(True)
    End Sub
</script:module>"""

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
shutil.copy2(src, dst)
if not (MACRO_DIR / "Module1.xba").exists():
    subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{PROFILE}", "--terminate_after_init"],
                   capture_output=True, timeout=30, check=False, env=get_soffice_env())
    MACRO_DIR.mkdir(parents=True, exist_ok=True)
    (MACRO_DIR / "Module1.xba").write_text(MACRO)
try:
    subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{PROFILE}", "--norestore",
                    "vnd.sun.star.script:Standard.Module1.RejectAllTrackedChanges?language=Basic&location=application",
                    str(dst.absolute())], capture_output=True, text=True, timeout=40, check=False, env=get_soffice_env())
except subprocess.TimeoutExpired:
    pass
print("ok", dst)
```
Enviar os dois .docx ao usuário, mais a cópia em cores se foi pedida.

## Formato da resposta
1. Uma linha dizendo o que veio (e se falta algo, por exemplo "os Anexos C e D não vieram no .zip", ou se os nomes dos arquivos não batem com o conteúdo).
2. Seções com **tabelas** "Problema | Correção", separadas por documento quando houver vários: Contradições/Inconsistências → Lacunas → Português → Estilo/Formatação (conformidade com o manual). Em revisões sucessivas: ✅ / ⚠️ / ❌. Na análise, chamar cada divisão pelo nome certo (item 3, subitem 3.4, alínea <u>b</u>, subalínea II) e, ao apontar desvio de formato, citar a regra ("Manual 1.2.4").
3. **Escolhas que fiz**: decisões de mérito aplicadas na minuta, com a alternativa, e o que ficou de fora de propósito.
4. **Arquivos**: minuta com controle de alterações (aceitar ou rejeitar no Word) e versão limpa, em uma ou duas linhas; na primeira entrega, dizer em uma frase como ver vermelho e azul no Word (seção "Entrega obrigatória"). Se houver um próximo passo real (por exemplo, refazer a arte de um diploma em alta resolução), oferecer em uma linha.

**No modo consulta**: resposta direta na primeira frase; depois o detalhe, por tipo de documento quando a regra variar (tabela curta); frase-padrão transcrita quando houver; fonte citada em cada ponto (manual item/capítulo, norma item); ao final, o que a norma não cobre ou o que é regra da casa, se for o caso. Sem minuta, a menos que o usuário peça.

Escrever em português do Brasil, com a terminologia oficial da organização do usuário.
