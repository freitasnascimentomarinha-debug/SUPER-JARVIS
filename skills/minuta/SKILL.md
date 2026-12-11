---
name: "minuta"
description: "Revisa documentos oficiais do COpAb/Marinha e entrega análise, minuta com controle de alterações nativo do Word (aceitar/rejeitar cada alteração) e versão limpa; também tira dúvidas de documentação pelo MaTDoc e pela SGM-105."
---

# Minuta – documentação oficial do COpAb (revisão e consulta)

A skill tem dois modos.

- **Modo revisão**: o usuário envia um documento oficial (PDF, DOCX, ODT ou ZIP com vários) e pede para analisar, revisar, melhorar, apontar erros, contradições ou cláusulas faltantes ("analise", "o que falta", "fiz algumas alterações, veja de novo", anexos de um documento já revisado). Entrega: análise + dois .docx (minuta com controle de alterações do Word e versão limpa). Fluxo na seção "Fluxo de revisão".
- **Modo consulta**: o usuário pergunta sobre documentação sem pedir revisão ("como é a data na OI?", "ofício tem fecho?", "qual documento uso para…?", "onde fica o NUP?", "portaria tem local e data?"). Entrega: resposta direta, com a fonte. Regras na seção "Modo consulta".

**Entrega obrigatória em toda revisão:** a análise organizada na resposta e, no fim, **dois .docx**:
1. `<nome>_minuta_marcada.docx`: **controle de alterações nativo do Word** (`w:ins` para o que entra, `w:del` para o que sai, com autor e data). Cada retirada e cada acréscimo é uma alteração rastreável que o usuário aceita ou rejeita em Revisão (Aceitar, Rejeitar, Aceitar todas), e o arquivo já sai com o controle ligado, de modo que o que ele editar depois também fica registrado. **NÃO pintar o texto de vermelho ou azul à mão**: cor fixa no texto não é alteração, não dá para aceitar nem rejeitar e continua no documento depois de "Aceitar todas".
2. `<nome>_versao_limpa.docx`: tudo aplicado, sem marcação, pronto para seguir. Tem de ser igual ao resultado de "Aceitar todas" na minuta marcada.
3. Opcional, só se o usuário pedir uma cópia para ler ou imprimir com cor fixa (vermelho tachado `C00000` para o que sai, azul `0070C0` para o que entra): `"copiaColorida": true` no spec gera também `<nome>_minuta_cores.docx` (visual, **não rastreável**).

**Cores no Word**: o Word pinta as alterações conforme a configuração de cada leitor (por autor), não conforme o arquivo. Para ver o que sai em vermelho tachado e o que entra em azul sublinhado: Revisão > Controlar Alterações > Opções de Alteração > Opções Avançadas, em Inserções (sublinhado, azul) e Exclusões (tachado, vermelho). Dizer isso ao usuário na primeira entrega. O LibreOffice mostra por autor (laranja ou amarelo).
Os .docx abrem no LibreOffice sem perda (Calibri é trocada pela Carlito, com a mesma métrica).

## Fontes, hierarquia e honestidade (vale para os dois modos)

- **SGM-105 (6ª Revisão, 2021) – Normas sobre Documentação Administrativa e Arquivamento na Marinha (NODAM)**: define os tipos de DA, quem expede cada um e para quê (cap. 1 e 5), classificação (cap. 2), gestão e arquivamento (cap. 3), documentos digitais (cap. 4), documentos para o CM (cap. 6) e processos (cap. 7). A própria SGM-105 remete a forma gráfica e os modelos ao MaTDoc (Introdução, item 3; cap. 5).
- **MaTDoc – Manual Técnico de Produção de Documentos da MB (DAdM)**: composição dos DA (cap. 1), DA digital (cap. 2), processos (cap. 3), um capítulo por tipo com FORMA GRÁFICA/MODELO (cap. 4 a 25) e **templates nato-digitais do SIGAD-MB (cap. 26, com trechos atualizados em 03FEV2026)**. Para forma gráfica, o MaTDoc é a referência.
- **Citar sempre a fonte** no formato "MaTDoc 1.4.5", "MaTDoc cap. 7 (modelo)", "MaTDoc cap. 26 (template SIGAD-MB)", "SGM-105 5.21.1".
- **Separar três coisas e dizer qual é qual**: (1) o que a norma diz; (2) regra da casa do COpAb/preferência do usuário (seção abaixo), que não é MaTDoc; (3) prática sem previsão expressa. Nunca apresentar (2) ou (3) como se fossem norma, e nunca estender uma regra a tipos de documento que o texto não cobre.
- **Quando a norma não trata do ponto, dizer isso** ("o MaTDoc não trata de…"; "o modelo não mostra…") e dar a opção mais coerente como sugestão, marcada como sugestão.
- A versão do MaTDoc usada nesta skill é a que o usuário enviou em 30SET2026. Se ele mandar versão mais nova, ela prevalece: conferir as regras abaixo contra ela.
- O número da portaria que aprovou a SGM-105 (6ª Rev.) não consta do exemplar recebido. Não citar número de portaria de aprovação sem ter a fonte.

## Regras da casa (COpAb e preferências do usuário; não são do MaTDoc)

- Órgão: **Centro de Operações do Abastecimento – COpAb**. Na primeira menção no corpo do texto, "Centro de Operações do Abastecimento (COpAb)"; depois, **COpAb** (coerente com MaTDoc 1.7 b II). "OM" quando a referência for genérica.
- **Responsável por setor = "Encarregado".** Não misturar "Chefe" e "Encarregado" para o mesmo setor; na dúvida, Encarregado. Conferir o texto, os anexos e os blocos de assinatura.
- **"Servidor público", nunca "servidor civil"** (nem "civil" ou "SC" para pessoal), no texto, anexos, tabelas, formulários e na própria análise. Para distinguir: "militar" × "servidor público". Observação: o MaTDoc 1.8 b usa o título "Pessoal civil"; a troca é regra da casa.
- **O documento principal prevalece sobre os anexos.** Anexo divergente da OI (responsável, nome, categorias, prazos) é corrigido para alinhar à OI, e isso é apontado.
- **Nomes das divisões (na análise e na minuta)**: **item** = número inteiro (item 5); **subitem** = 5.1, 5.2; **alínea** = a, b, c; **subalínea** = I, II, III (MaTDoc 1.5.3). Nunca chamar 5.1 de "item 5.1". Na enumeração do próprio texto, a alínea é "a)" e a subalínea "I)".
- **Citação no texto**: alínea com a letra sublinhada e sem parêntese ("conforme a alínea <u>b</u> do subitem 3.2"); o mesmo para referência e anexo ("referência <u>A</u>", "anexo <u>B</u>") (MaTDoc 1.5.3, 1.4.10 e 1.4.11). Na minuta, `{"t":"b","u":true}`.
- **Citação coletiva das referências**: quando o texto cita **todas** as referências de uma vez, escrever "as referências" **sem as letras** ("De acordo com as referências, transmito os documentos anexos."), e não "as referências A e B". O MaTDoc 1.4.10 só pede a letra grifada para apontar uma referência específica quando há mais de uma; o MaTDoc não trata expressamente da citação coletiva, então é escolha de redação (apresentar como tal, e não como regra da norma). Isso também resolve o caso de referência listada no cabeçalho e não citada no texto (1.4.10).
- **Fluxograma sempre em BPMN, colorido** (seção 5A).
- Leis frequentes no COpAb: Lei nº 14.133/2021, IN SEGES/ME nº 65/2021 e LGPD (Lei nº 13.709/2018) para imagem e dados pessoais.
- **Elemento organizacional inválido na Distribuição ou nas Cópias** (ex.: "Internas", "Todos os setores", "Diversos"): retirar na minuta, sem perguntar e sem substituir por sigla presumida; manter "Arquivo" no fim e apontar na análise que o usuário pode incluir os elementos organizacionais reais.
- Revisão entregue sempre com a minuta com controle de alterações nativo do Word (retirado = exclusão rastreada; acrescentado = inserção rastreada; vermelho e azul são só a configuração de exibição, ver "Entrega obrigatória") e a versão limpa.

## Identificar o tipo de documento e o modelo (primeiro passo em qualquer revisão)

**1. Tipo** – pelo título e pelos sinais do cabeçalho e do texto (SGM-105 1.3; MaTDoc cap. 4 a 25):

| Sinal no documento | Tipo |
|---|---|
| "ORDEM INTERNA Nº XX-XX"; itens com título (1. PROPÓSITO … VIGÊNCIA) | OI (normativo) |
| Título terminado em "INST" (ENSINOMARINST, SGMINST…) | INST (normativo) |
| Título iniciado em "NOR" (NORDINAVRIO, NORMESQ…) | NORM (normativo) |
| "INSTRUÇÃO NORMATIVA Nº XX/MB/MD, DE …" + "O COMANDANTE DA MARINHA, … resolve:" | IN (só o CM) |
| "PORTARIA Nº XX/OM, DE … DE … DE …" (ou "PORTARIA OM/MB Nº") + "resolve:" + Art. | Portaria (comum, de pessoal ou de caráter normativo) |
| "CIRCULAR Nº ___/ANO" com itens PROPÓSITO … VIGÊNCIA | Circular (correspondência, temporária) |
| "Nº ___" sem título + "Do:"/"Ao:" + itens numerados sem título | Ofício |
| Bloco de endereço da OM + "Ofício nº ___/Sigla-MB" + destinatário com endereço + vocativo | Ofício Externo |
| Bloco de endereço + "Carta nº" + vocativo + fecho | Carta (só extra-MB) |
| "COMUNICAÇÃO PADRONIZADA" + setor da OM + "Do:"/"Ao:" entre elementos organizacionais | CP |
| "URGENTE" + "COMUNICAÇÃO PADRONIZADA DE PROCESSOS JUDICIAIS" | CPPJ |
| "Continuação do Of nº …" + "___º Despacho" | Despacho (Desp) |
| "MARINHA DO BRASIL, EM DD/MM/AAAA" + "DESPACHO DECISÓRIO MB Nº" | DD (só o CM) |
| "MEMORANDO" + "Do:"/"Ao:" + texto imperativo | Memorando |
| "(Requerente) requer que se digne…" + "Nestes termos, pede deferimento." | Requerimento |
| "ATESTADO" + "Atesto…" + carimbo da OM | Atestado |
| "CERTIDÃO" + "CERTIFICO…" em texto corrido | Certidão |
| "CURRICULUM VITAE" com DADOS PESSOAIS, CARREIRA… | Curriculum Vitae |
| "ORDEM DO DIA Nº" + texto corrido exaltando data ou fato | OD |
| "ORDEM DE SERVIÇO Nº" + "Para conhecimento desta (OM) e devidos fins, torno público o seguinte:" | OS |
| "PARECER Nº" + PROPÓSITO/ANÁLISE/CONCLUSÃO + "Aprovo:" | Parecer |
| "TERMO … Nº" + "Aos … dias do mês de …" + "E, para constar, foi lavrado…" | Termo |
| "DESPACHO INTERNO" + NUP + "Ao:" + texto curto | Despacho Interno (template SIGAD-MB, MaTDoc cap. 26) |

Diploma, certificado, relatório, plano, cronograma e formulário **não são tipos de DA** da SGM-105 1.3. Quando forem anexos, seguem as regras de anexo (MaTDoc 1.15) e do documento principal; quando avulsos, aplicar o cap. 1 do MaTDoc no que couber e dizer que não há modelo próprio.

**2. Modelo** – o MaTDoc tem dois padrões gráficos para o mesmo tipo:
- **Modelo "clássico" (cap. 4 a 25)**: grupo indicador abaixo do nome da OM; local e data com a data expressa; NUP no rodapé, à direita, acima da numeração (MaTDoc 1.6 c); moldura "ASSINADO DIGITALMENTE" abaixo do cargo quando a assinatura digital é pelo Orion (1.11.5).
- **Template nato-digital do SIGAD-MB (cap. 26)**: título do documento logo abaixo do nome da OM (e do setor, na CP), **NUP na linha abaixo do título**, sem grupo indicador; nos DA de correspondência, "Cidade, UF, na data da assinatura."; no Of, Memo, CP e Desp aparece só "Ao:" (sem "Do:"); Assunto, Referência(s) e Anexo(s) sem linha em branco entre eles, com a lista começando na linha de baixo ("Referências:" / "A) …; e" / "B) … ."); os exemplos não trazem a moldura "ASSINADO DIGITALMENTE".
- Identificar pelo próprio documento (NUP sob o título e ausência de grupo indicador = SIGAD-MB). Se não der para saber e isso mudar a correção (data, NUP, "Do:"), **perguntar** qual modelo a OM usa, em vez de corrigir para um padrão errado.

## Padrão por tipo de documento

Legenda: "↕n" = o texto começa na n-ésima linha, ou seja, n−1 linhas em branco (MaTDoc 1.1: "a redação começará nesse último espaço"). "Local e data" = "Rio de Janeiro, RJ, 12 de novembro de 2021." (MaTDoc 1.4.5 e 1.9 a).

### Normativos (SGM-105 1.3.1)

**Ordem Interna – OI** (MaTDoc cap. 7; SGM-105 5.4). Expedida pelo Titular da OM para o âmbito interno.
- Cabeçalho (modelo cap. 7): brasão 2,0 x 2,0 cm → "MARINHA DO BRASIL" → ↕2 → NOME DA OM → grupo indicador na margem esquerda → ↕2 → local e data à direita → ↕3 → "ORDEM INTERNA Nº XX-XX" → ↕3 → Assunto: (texto alinhado a 2,5 cm) → ↕2 → Referências: → ↕2 → Anexos: → ↕3 → 1. PROPÓSITO.
- Texto: itens com título; 1º item PROPÓSITO; últimos VIGÊNCIA (obrigatório) e CANCELAMENTO (quando couber) (MaTDoc 1.5.2 c). Recuos: texto e subitem com a 1ª linha a 0,5 cm; alínea a 1,0 cm; subalínea a 1,5 cm; ↕2 entre itens.
- Frases do modelo: "Esta Ordem Interna entra em vigor na presente data." e "Esta Ordem Interna cancela a de nº 06-05." (exemplo do cap. 7). Na VIGÊNCIA, preferir data precisa: "nesta data" (a do documento) ou data expressa (MaTDoc 1.5.2 c III).
- Assinatura ↕4 abaixo do texto. "Distribuição:" logo abaixo: na OI interna, os elementos organizacionais que devem recebê-la (ex.: DAdM-10, DAdM-20) e **Arquivo** por último (MaTDoc 7.2 e 1.18). **Não usar "Internas"** (MaTDoc 1.18 a I). Se a Distribuição trouxer "Internas" ou outro elemento organizacional inválido, retirar direto na minuta (exclusão rastreada), sem perguntar e sem inventar sigla no lugar; "Arquivo" fica (regra da casa abaixo).
- Numeração: sequência departamental "10-01"; reedição com letra ("06-05A"); toda modificação é por reedição (7.3); cancelamento sem reedição é divulgado em Plano do Dia (7.4); número cancelado só é reaproveitado após dois anos (1.4.4).
- Marcação: "SIGLA XX-XX" (sigla da OM + número, ex.: "DAdM 50-02") no canto superior direito de todas as páginas menos a 1ª, inclusive anexos; nos anexos, "Anexo A" abaixo (7.5).
- NUP: a OI **não** está na lista do MaTDoc 1.6 (modelo cap. 7 sem NUP); o template SIGAD-MB da OI (cap. 26) traz a linha "NUP" abaixo do título. Seguir o modelo que a OM usa.
- Local e data: modelo cap. 7 = data expressa. Template SIGAD-MB da OI = "Local e data." e o exemplo traz data expressa ("Rio de Janeiro, RJ, 23 de julho de 2025."). **O MaTDoc não mostra "na data da assinatura" para OI, INST ou NORM.**
- Anexos da OI não precisam ser assinados (1.15 e).

**Instrução Permanente – INST** (MaTDoc cap. 5; SGM-105 5.2). EMA, ODS, GCM, OMOT e OM com atribuição de DE, para toda a MB. Cabeçalho igual ao da OI, com o título da INST ("ENSINOMARINST Nº XX-XX"). Vigência do exemplo: "Esta ENSINOMARINST entra em vigor na presente data." Cancelamento no último item de outra INST ou por Nota em BONO (5.3). Distribuição conforme 1.18 e inserção no LEGISMAR (5.1). Marcação "ENSINOMARINST Nº 20-04" (título + número) a partir da 2ª página, incluindo anexos (5.8). Leva NUP (1.6). Anexos de INST devem ser assinados ou rubricados pelo Titular (1.15 e).

**Norma Permanente – NORM** (MaTDoc cap. 6; SGM-105 5.3). Almirantes em Comando, Direção ou Chefia e Oficiais Superiores Comandantes de Força, para as OM subordinadas. Igual à INST. Frases do exemplo: "Esta NORDINAVRIO entra em vigor na data de sua publicação." e "Esta NORDINAVRIO cancela a de nº 30-04." Marcação "NORMESQ Nº 20-04". Leva NUP. Anexos assinados ou rubricados pelo Titular.

**Instrução Normativa – IN** (MaTDoc cap. 4; SGM-105 5.1). Só o CM. Composição semelhante à Portaria: "MINISTÉRIO DA DEFESA" / "MARINHA DO BRASIL" / grupo indicador / ↕3 / "INSTRUÇÃO NORMATIVA Nº XX/MB/MD, DE … DE … DE [ano]." / ementa a 9,0 cm / "O COMANDANTE DA MARINHA, (fundamento legal) …, resolve:" / artigos / assinatura / Distribuição / NUP. Não tem linha de local e data (a data está no título). Conjunta das três Forças = INC.

**Portaria – Port** (MaTDoc cap. 8; SGM-105 5.5). Três modelos: comum, de caráter pessoal (sem ementa, 8.4) e de caráter normativo (Dec nº 9.191/2017 e Dec nº 10.139/2019, 8.3).
- Cabeçalho: "MARINHA DO BRASIL" / NOME DA OM / grupo indicador / ↕6 / "PORTARIA Nº XX/OM, DE xx DE ____ DE 202X." (normativa: "PORTARIA OM/MB Nº ___, DE … DE … DE …"; do CM: "MB" após o número, ou "MB/MD" na normativa). **Não tem linha de local e data**: a data vai no título, com dia, mês por extenso e ano com quatro dígitos (obs. 3 do modelo).
- Ementa a 9,0 cm (exceto portaria de pessoal) → preâmbulo com o cargo em maiúsculas e negrito, "no uso de suas atribuições e com fundamento no (…), resolve:" → artigos.
- Divisões: Art. 1º a 9º, depois 10; § 1º (ou "Parágrafo único."); incisos I, II; alíneas a); itens 1. (1.5.2 d).
- Revogação em artigo, citando expressamente o que revoga, sem "revogam-se as disposições em contrário" (8.1.1). Vigência no último artigo: "Esta Portaria entra em vigor em …". Proibido dizer que a portaria se cancela automaticamente após surtir efeito (8.1.2).
- Portaria normativa: vigência no mínimo uma semana após a publicação e sempre no 1º dia do mês ou no primeiro dia útil; "entra em vigor na presente data" só com urgência justificada no expediente (obs. 3 e 4 do modelo). O exemplo de portaria de pessoal usa "Esta Portaria entra em vigor na presente data."
- Alteração só por nova Portaria, com ementa iniciada por "Altera a Portaria nº ___/AAAA, …"; não se corrigem erros por mensagem ou BONO (8.2.5). Distribuição; portaria normativa ou de interesse do público interno vai também para "DAdM (Bol MB)" (8.2.2); no exemplar enviado para fora da MB não se lista a distribuição (8.2.4). NUP. Continuação: "Continuação da Port nº 55/2021, da SGM." (1.19).

### Correspondência (SGM-105 1.3.2)

Regras comuns aos DA de correspondência (exceto OfExt), MaTDoc 1.5.1: itens numerados **sem título**; item 1 expõe o fato; item 2 analisa; item 3 conclui, propõe ou solicita; item 4 (opcional) informações complementares (sigilo, tramitação). Não há mínimo de itens. 1ª linha de cada item a 2,5 cm; no modelo do Memo, subitem a 3,0 cm, alínea a 3,5 cm e subalínea a 4,0 cm. Documento com destinatário ("Ao:") usa "Cópias:" (1.16 a).

**Ofício – Of** (MaTDoc cap. 16; SGM-105 5.13). CM e Titulares de OM entre si; pode ser assinado por delegação.
- Modelo cap. 16: MARINHA DO BRASIL / ↕2 / NOME DA OM / grupo indicador / ↕2 / "Nº ___" / local e data / ↕2 / Do: / Ao: / (↕2 Via:) / ↕2 Assunto: / ↕2 Referências: / ↕2 Anexos: / ↕3 / itens / ↕4 assinatura / Cópias: / NUP no rodapé. **Não há palavra "OFÍCIO" como título no modelo cap. 16.**
- **Sem fecho de cortesia** no modelo do Of. O fecho aparece na Carta e no OfExt, e nos exemplos de "Incumbiu-me"/"Na ausência" (1.11.2 e 1.11.3).
- Template SIGAD-MB: "OFÍCIO Nº" / NUP / "Cidade, UF, na data da assinatura." / Ao: / Via: / Assunto… (sem "Do:").
- Continuação: "Continuação do Of nº 2/2021, da DAdM." (1.19). Pode ser cancelado por mensagem quando estritamente necessário (cap. 16).

**Ofício Externo – OfExt** (MaTDoc cap. 17; SGM-105 5.14). Para autoridades e entidades fora da MB.
- Cabeçalho com nome, endereço, telefone e e-mail do SECOM da OM → "Ofício nº ___/Sigla da OM-MB" → grupo indicador → local e data → destinatário ("A Sua Excelência o Senhor" / "Ao Senhor", nome, cargo, endereço) → Assunto: (negrito) → vocativo ("Senhor Diretor,") → parágrafos numerados → fecho → assinatura → "Cópias:" só nas cópias → NUP.
- Texto: introdução, desenvolvimento e conclusão (17.1.3). **Referências e anexos são mencionados no texto**, não no cabeçalho (1.4.10 e 17.2.4). Sem "Por ordem:" e sem "No impedimento de:": usar "Incumbiu-me" ou "Na ausência" (17.2.1). Não comporta despacho (17.2.3). Pode ter mais de um destinatário, com vocativo abrangente ("Prezados senhores,") (17.2.5). Datas no texto em DD/MM/AAAA (1.9 a). Tratamento por extenso fora da estrutura do MD (1.5.5).

**Carta** (MaTDoc cap. 9; SGM-105 5.6). Só para destinatários fora da MB, em comunicações sociais (informar, solicitar, convidar). Cabeçalho com endereço → "Carta nº ___/Sigla da OM/MB" → grupo indicador → local e data → destinatário com endereço → Assunto (negrito) → vocativo → itens → fecho → assinatura → Cópias (só nas cópias) → Anexos → NUP. Normalmente não é numerada (1.4.4, observações).

**Circular – Circ** (MaTDoc cap. 10; SGM-105 5.7). Almirantes em Comando, Direção ou Chefia e Oficiais Superiores Comandantes de Força; altera DA normativos (exceto Portaria) ou divulga assunto temporário a muitas OM. Cabeçalho como o da OI, com "CIRCULAR Nº ___/ANO"; itens PROPÓSITO … VIGÊNCIA e CANCELAMENTO. Vigência **explícita** e que não passa do ano ("Esta Circular entrará em vigor no dia …"); Circ de novembro ou dezembro pode receber número do ano seguinte; renumeração até 15 de janeiro (10.1). Proibido "ficará automaticamente cancelada após o cumprimento" (10.2). Alteração ou cancelamento por nova Circ; pequenos erros podem ser corrigidos por mensagem ou Nota em BONO. Distribuição; NUP; LEGISMAR. Template SIGAD-MB: "Cidade, UF, na data da assinatura."

**Comunicação Padronizada – CP** (MaTDoc cap. 11; SGM-105 5.8). Entre elementos organizacionais, na mesma OM ou em OM distintas, para assuntos de rotina. Se o titular da OM for origem ou destinatário, usar Ofício. Cabeçalho: NOME DA OM / grupo indicador / SETOR DA OM / "Nº ___" / local e data / ↕3 "COMUNICAÇÃO PADRONIZADA" / ↕3 Do: / Ao: / Assunto / Referências / Anexos / itens / assinatura / Cópias / NUP. Endereçada à mesma OM: retirar "do(a)" e a sigla da OM de destino. Continuação: "Continuação da CP nº 4/2020, do DAdM-10." A CP substituiu a antiga Comunicação Interna, extinta (SGM-105, Introdução).

**CPPJ** (MaTDoc cap. 12; SGM-105 5.9). Só as Centrais de Processos Judiciários; sempre URGENTE; texto previamente aprovado, como formulário; três vias.

**Despacho – Desp** (MaTDoc cap. 13; SGM-105 5.10). Só no âmbito interno, em continuação a um Ofício. Topo: "Continuação do Of nº ___/____, da OM." e "___º Despacho"; depois NOME DA OM, grupo indicador, "Nº ___", local e data, Do:, Ao:, Via:, Assunto, Referências, Anexos, itens, assinatura, Cópias, NUP. Um único destinatário; não se usa em Of dirigido a várias autoridades; quem recebeu cópia não despacha. Anexos: "Os mesmos do ofício inicial." / "Os mesmos do despacho anterior." / "A e C) sem alteração; e B) desanexado." (13.5 a 13.8). Novas referências: repetir as anteriores e incluir as novas. Cada novo despacho gera novo NUP (13.10). Paginação própria de cada Desp (13.3).

**Despacho Decisório – DD** (MaTDoc cap. 14; SGM-105 5.11). Só o CM. "MINISTÉRIO DA DEFESA" / "MARINHA DO BRASIL, EM DD/MM/AAAA" / grupo indicador / "DESPACHO DECISÓRIO MB Nº ___/AAAA" / processo / assunto / requerente / parágrafos numerados / assinatura / Cópias / NUP. Formatação própria, não alterada pelo cap. 26.

**Memorando – Memo** (MaTDoc cap. 15; SGM-105 5.12). CM e Titulares de OM para subordinados; ordens, decisões e recomendações sucintas e de cumprimento imediato, em linguagem imperativa. Cabeçalho como o do Of, com "MEMORANDO" como título (↕3 antes e depois). Recuos: item a 2,5 cm; subitem a 3,0 cm; alínea a 3,5 cm; subalínea a 4,0 cm. Alteração ou cancelamento só por novo Memo (15.2). O exemplo admite no texto "Este Memorando entra em vigor na presente data e ficará automaticamente cancelado após o cumprimento do item 2."

**Requerimento – Req** (MaTDoc cap. 18 e cap. 26, atualizado em 03FEV2026; SGM-105 5.15). Texto: "(Requerente) requer que se digne conceder (assunto), para fins de (fim a que se destina), de acordo com (amparo legal)", em 3ª pessoa. Identificação: nome, posto/graduação ou categoria funcional, corpo/quadro/especialidade, NIP e OM (inativo: endereço). Fecha com "Nestes termos, pede deferimento." / local e data / assinatura / Anexo(s). Modelo cap. 18: destinatário no alto e texto após 16 linhas. Template SIGAD-MB: "REQUERIMENTO" / NUP / "Ao:" / texto / "Local e na data da assinatura."; assinado só pelo requerente, de preferência com certificado pessoal (tipo III); juízo de valor e decisão por Despacho Interno; restituição pelo SIGAD-MB, sem ofício. Amparo legal desconhecido: "Não identificado".

### Declaratórios (SGM-105 1.3.3)

**Atestado** (MaTDoc cap. 19; SGM-105 5.16). Titular ou autoridade delegada comprova fato de que tenha conhecimento. "MARINHA DO BRASIL" / NOME DA OM / grupo indicador / ↕2 "ATESTADO" / ↕3 texto ("Atesto, para prova junto a …") / ↕2 local e data **no fim** / ↕4 assinatura. Carimbo da OM no canto superior direito, a cerca de 15 mm das bordas. Normalmente sem número.

**Certidão** (MaTDoc cap. 20; SGM-105 5.17). Declara fatos com base em documentos da OM; atende a requerimento ou requisição, indicando o fim. Texto corrido, espaço um, sem parágrafos, sem espaços em branco e sem rasuras; emendas ressalvadas antes do fecho (20.3.1). Fórmula: "Em cumprimento ao despacho do … CERTIFICO, de acordo com …, conforme consta de …, que … E nada mais constando …". Local e data no fim; carimbo como no Atestado.

**Curriculum Vitae** (MaTDoc cap. 21; SGM-105 5.18). Para organizações fora da MB. Seções fixas: DADOS PESSOAIS, CARREIRA, COMISSÕES, CURSOS, CONDECORAÇÕES, TRABALHOS PUBLICADOS; sem abreviaturas; sem cursos ou comissões de inteligência; local, data e assinatura do militar no fim.

**Ordem do Dia – OD** (MaTDoc cap. 22; SGM-105 5.19). CM e Titulares exaltam datas históricas ou fatos significativos. Modelo cap. 22: grupo indicador, local e data no alto, "ORDEM DO DIA Nº ___/2021", Assunto, texto corrido, assinatura, Distribuição, NUP. No template SIGAD-MB, local e data vão para o fim, antes da assinatura.

**Ordem de Serviço – OS** (MaTDoc cap. 23; SGM-105 5.20). Registra direitos e obrigações do pessoal, citações, alterações de função, credenciamentos, ratificação de atos, punições a oficiais e suboficiais e designações internas. "ORDEM DE SERVIÇO Nº ___/ANO" / Assunto / "Para conhecimento desta (OM) e devidos fins, torno público o seguinte:" (assunto sigiloso ou punição: "registro a seguinte ocorrência:") / itens com título / assinatura / Distribuição / NUP. O Assunto não copia os títulos dos itens. Fórmulas próprias de cancelamento e retificação (23.2 e 23.3).

**Parecer** (MaTDoc cap. 24; SGM-105 5.21). Especialista emite opinião fundamentada. "PARECER Nº ___/AAAA" / Assunto / 1. PROPÓSITO / 2. ANÁLISE / 3. CONCLUSÃO / local e data / assinatura do autor / "Aprovo:" / local e data / assinatura do Titular (hierarquicamente superior ao autor). **Não usa o campo "Referência:"**: documentos são citados no texto (SGM-105 5.21.1). "Cópias:" no fim, após o termo de aprovação.

**Termo** (MaTDoc cap. 25; SGM-105 5.22). Relata fatos, inventaria bens ou documentos, registra inspeções. Numerado em sequência no ano. "TERMO … Nº ___/___" / texto em espaço um, iniciado por "Aos ..... dias do mês de ........ do ano de ....." (data por extenso no próprio texto) e encerrado por "E, para constar, foi lavrado o presente TERMO, que vai assinado…" / assinatura do responsável e, quando preciso, de duas testemunhas / Cópias. Termos de processo (juntada, apensação, desentranhamento, volumes etc.) estão no MaTDoc cap. 3.

### Outros
- **Despacho Interno** (MaTDoc cap. 26, "Demais modelos"): "DESPACHO INTERNO" / NUP / "Ao:" / texto curto / "Local e na data da assinatura." / assinatura. Usado em processo no SIGAD-MB (ex.: juízo de valor e decisão sobre Requerimento).
- **Exposição de Motivos, Aviso, Anteprojeto de Lei e Projeto de Decreto** (SGM-105 cap. 6): documentos para apreciação do CM e do MD; seguem o Dec nº 9.191/2017 e a Portaria Normativa nº 82/GM-MD/2019. Fora do uso normal do COpAb: se aparecerem, avisar e aplicar essas fontes.
- **Comunicação Interna, Correspondência Eletrônica e Fax foram extintos** (SGM-105, Introdução). Se o usuário pedir um deles, indicar o substituto: CP, e-mail padronizado entre SECOM e documento digitalizado, respectivamente.

### Local e data – resumo por tipo
- Regra geral (MaTDoc 1.4.5 a): município, UF e **a data em que foi assinado, por extenso**, alinhados à direita: "Brasília, DF, 15 de março de 2021." Dia sem zero à esquerda; primeiro dia do mês = "1º" (1.9 a).
- Navio em comissão (1.4.5 b): "Travessia Rio de Janeiro, RJ - Salvador, BA, 25 de junho de 2021." ou "Em viagem, Rio de Janeiro, RJ, 25 de junho de 2021."
- **"na data da assinatura"** só aparece nos templates nato-digitais do SIGAD-MB (MaTDoc cap. 26): "Cidade, UF, na data da assinatura." em Carta, OfExt, Of, CP, Desp, Memo e Circ; "Local e na data da assinatura." em Despacho Interno e Requerimento. Nos templates de OI, INST e NORM o campo é "Local e data." e o exemplo traz data expressa. Nos modelos dos caps. 4 a 25 não aparece.
- Sem linha de local e data no cabeçalho: Portaria e IN (data no título) e DD ("MARINHA DO BRASIL, EM DD/MM/AAAA").
- Local e data **no fim**, antes da assinatura: Atestado, Certidão, Parecer (também no "Aprovo:"), Requerimento e Curriculum Vitae; OD e OS no template SIGAD-MB. No Termo, a data vai por extenso no texto ("Aos … dias do mês de …").

### Vigência e cancelamento – resumo por tipo
- Texto normativo (MaTDoc 1.5.2 c): PROPÓSITO é o 1º item; VIGÊNCIA (obrigatória) e CANCELAMENTO (quando couber) são os últimos; data precisa ("nesta data" ou data expressa); cancelamento lista todos os documentos cancelados, sem "revogam-se as disposições em contrário".
- OI: "Esta Ordem Interna entra em vigor na presente data." / "Esta Ordem Interna cancela a de nº 06-05."
- INST: "Esta ENSINOMARINST entra em vigor na presente data." NORM: "Esta NORDINAVRIO entra em vigor na data de sua publicação." / "Esta NORDINAVRIO cancela a de nº 30-04."
- Circ: "Esta Circular entrará em vigor no dia …" / "Esta Circular cancela a de nº xx/2021, deste Comando." Vigência explícita e limitada ao ano; sem cancelamento automático.
- Portaria: último artigo "Esta Portaria entra em vigor em …"; revogação em artigo próprio; regras da portaria normativa acima.
- Memo: pode trazer vigência no texto (exemplo do cap. 15).
- Of, OfExt, Carta, CP, Desp, CPPJ e DD: **não têm vigência nem cancelamento.** Declaratórios também não.

## Padrão geral (MaTDoc cap. 1) – conferir em toda revisão

- **Arquivo (1.2.1)**: ODF (.odt, .ods, .odp) ou PDF (e-PING); entre OM, preferir PDF; minuta para a OM de destino alterar, ODF. Nato-digital assinado com ICP-Brasil: PDF/A (SGM-105 4.4.2).
- **Letra (1.2.2)**: Carlito ou Calibri, preta; 12 no texto, na continuação e na numeração de páginas; 11 em citações; 10 em notas de rodapé; sigilo, precedência e informação pessoal em 14 negrito (descrição da lei em 8 itálico). Sem abuso de negrito, itálico, sublinhado, maiúsculas, sombreado ou bordas. Estrangeirismos em itálico, salvo os aportuguesados (internet, mouse, deficit). A SGM-105 (1.4) prefere Carlito; Calibri só nos aplicativos que não são livres.
- **Papel e margens (1.2.3 a 1.2.5)**: A4 branco; esquerda 3,0 cm, direita 1,5 cm, superior e inferior 2,0 cm (ajustáveis ao cabeçalho e ao rodapé); frente e verso com margens espelhadas.
- **Precedência, sigilo e informação pessoal (1.2.6)**: centralizados no cabeçalho e no rodapé, a cerca de 1,0 cm das bordas, em todas as páginas; informação pessoal no canto superior direito, com "(nos termos da Lei nº 12.527/2011, regulamentada pelo Dec. nº 7.724/2012)".
- **Timbre (1.4.1)**: brasão das Armas Nacionais em 2,0 x 2,0 cm; "MINISTÉRIO DA DEFESA" sobre "MARINHA DO BRASIL" é exclusivo do CM; demais autoridades: brasão + "MARINHA DO BRASIL" + nome da OM. Cópia física: "CÓPIA" em 14 negrito no canto superior direito.
- **Nome da OM (1.4.2)**: por extenso nos DA externos; forma resumida admitida nos internos quando não couber numa linha; nomes longos em mais de uma linha, sem dividir palavras, com a linha de baixo um pouco menor.
- **Grupo indicador (1.4.3)**: 1º elemento = elemento organizacional que elaborou; 2º = código de classificação de arquivamento (ex.: 30/080.1); 3º = NUP do DA anterior, só quando o DA responde a outro (até dois por linha). Os dois primeiros são obrigatórios. **Desvio comum: só um NUP no lugar do grupo indicador.** No template SIGAD-MB o grupo indicador não aparece.
- **Numeração (1.4.4)**: anual (recomeça a cada ano; Of e OfExt compartilham a sequência; sem zeros à esquerda) ou departamental ("Of nº 40-413"); normativos (exceto Portaria) com regra lógica "10-01", reedição "30-01A". Atestado, Carta, Requerimento e Certidão normalmente não são numerados.
- **Destinatário (1.4.7)**: interno = cargo do titular, precedido de "Ao:", "À:", "Aos:" ou "Às:"; externo = cargo, para agente do Executivo Federal, ou tratamento + nome + cargo, para os demais; vários destinatários em ordem hierárquica; "A Sua Excelência o Senhor" e "Ao Senhor" (nunca "A Sua Senhoria o Senhor"); sem redundância ("Diretor de Administração da Marinha", não "Diretor da Diretoria…").
- **Via (1.4.8)**: só em DA interno; ordem de quem deve conhecer primeiro; proibido em DA dirigido a várias autoridades.
- **Assunto (1.4.9)**: claro e objetivo; nunca "Remessa de Documento" sem dizer qual.
- **Referências (1.4.10)**: só em DA interno (no externo, citar no texto); só o que é citado no texto, na ordem de citação, "A) …; e" / "B) … ."; espécie abreviada, "nº", número/ano, sigilo "(R)", "(S)", "(U)", origem ("desta OM", "dessa OM"); norma: título e número de ordem ("OI nº 50-06, desta Diretoria."); publicação: título abreviado e revisão entre parênteses ("SGM-301 (7ª Revisão)."). No texto: "referência" minúscula, indicativo grifado ("referência <u>A</u>"), sem parêntese; letra só quando houver mais de uma referência e o texto apontar uma delas ("ofício em referência" × "ofício em referência <u>C</u>"). **Quando o texto cita todas as referências de uma vez, usar "as referências", sem letras** ("De acordo com as referências, transmito…"); o MaTDoc não trata expressamente da citação coletiva, então é escolha de redação (ver Regras da casa). Não referenciar documento com prazo de arquivamento vencido.
- **Anexos (1.4.11 e 1.15)**: bem identificados ("Anexo: Parecer nº 1/2017, da DAdM."; "Anexos: A) …; e B) …"); no texto, "anexo" minúsculo e letra grifada, sem parêntese ("anexo <u>B</u>"; "apêndice <u>B-I</u>"). Nas cópias, "c/anexos", "s/anexos", "c/anexo B". Marcação "Anexo A" no canto superior direito da 1ª página; nas demais, "Continuação do anexo A, do Of nº 2/2020, da DAdM." (exceto INST, NORM e OI, que usam a marcação do próprio documento). Rodapé "- A-1 de 3 -" (adendo: "- A-I-A-4 de 4 -"). Anexo com apêndices relaciona-os na 1ª página ("Apêndices: I) …; e II) …"). Anexos de normativos, exceto OI, assinados ou rubricados pelo Titular; de correspondência e declaratórios, podem ser assinados pelos elementos que os elaboraram. Anexos não levam NUP.
- **Vocativo (1.4.12)**: cargo precedido de "Senhor"/"Senhora", terminado em vírgula; "Excelentíssimo Senhor" só para os Chefes dos Poderes Legislativo e Judiciário.
- **Texto (1.5)**: impessoal, culto, claro, conciso; Acordo Ortográfico; transcrição com mais de três linhas entre aspas, recuada, fonte 11 e com a fonte identificada (e relacionada nas referências); até três linhas, no próprio parágrafo, entre aspas.
- **Itemização (1.5.3)**: normativo, correspondência e declaratório = item 1, subitem 1.1, alínea a), subalínea I); Portaria = Art., §, inciso I, alínea a), item 1. Ao citar no texto, só a identificação, sem ".", ")" ou "-", e alínea sublinhada: "de acordo com a subalínea II, alínea <u>b</u>, subitem 3.2.1".
- **Verbos (1.5.4)**: para superior ou equivalente: apresentar, restituir, consultar, solicitar, participar, transmitir, levar ao conhecimento, submeter. Para não subordinado: apresentar, restituir, consultar, solicitar, participar, transmitir, comunicar, esclarecer, informar, encaminhar, remeter. Para subordinado: apresentar, restituir, determinar, remeter, recomendar, enviar, comunicar, esclarecer, informar.
- **Tratamento (1.5.5 e 1.5.6)**: por extenso fora da estrutura do MD, abreviado dentro; autoridade citada pelo cargo, sem forma de tratamento ("por determinação do Diretor"); evitar "seu"/"sua"/"lhe" com Excelência.
- **NUP (1.6)**: obrigatório em INST, NORM, Port, IN, Carta, Circ, CP, Of, OfExt, Desp, Memo, DD, OD, OS e CPPJ e em todo DA sigiloso. Modelo clássico: no rodapé de todas as páginas, à direita, fonte 12, acima da numeração. Anexos, apêndices e adendos não levam NUP.
- **Siglas (1.7)**: MD33-M-02; não flexionam ("as OM"); por extenso na 1ª menção, salvo as de uso comum na MB em DA interno; siglas militares só entre autoridades militares.
- **Pessoal (1.8)**: "o CC (IM) (NIP) (NOME)"; "o 2º SG-ES (NIP) (NOME)"; NIP na 1ª menção; nome em maiúsculas; sem "(CA)"; reserva: "(RM1)", "(Refº-IM)", "RM2"… Pessoal não militar: categoria funcional e NIP (e matrícula SIAPE, se preciso) antes do nome – "o Agente Administrativo (NIP) (Matrícula SIAPE) (NOME)". (Regra da casa: chamar de "servidor público".)
- **Datas, horas e números (1.9)**: dia sem zero; "1º"; ano sem ponto; no texto de DA interno, data de uso corrente em nove caracteres (02JAN2022); DD/MM/AAAA só em DA externo. Horas: 12h, 7h15, 11h30min, 2h30min20s; fuso: 1h30O, 15h50Z. Data-hora: 131212Z/MAI/2021. Número por extenso quando for uma palavra ("quinze", "trezentos", "mil"), inclusive porcentagem ("quinze por cento"); em algarismos quando tiver mais de uma ("25", "141", "142%"); **nunca algarismo seguido do extenso**, exceto valor monetário ("R$ 100,00 (cem reais)", cifrão junto do número). Leis e decretos com ponto no milhar ("Lei nº 4.320/1964"). "art. 1º" a "art. 9º", depois "art. 10"; "§ 3º", "§ 10", "parágrafo único". Páginas em algarismos, salvo anexos, apêndices e adendos.
- **Fecho de cortesia (1.10)**: "Respeitosamente," para autoridade superior; "Atenciosamente," para igual ou inferior; só nos documentos cujo modelo o prevê: Carta e OfExt, além dos casos de "Incumbiu-me" e "Na ausência".
- **Assinatura (1.11)**: nome, posto e cargo centralizados, ↕4 abaixo do texto (três linhas em branco); "interino" após o cargo; "Por ordem:" ↕2 abaixo do texto, na margem do parágrafo, com o nome ↕2 abaixo (só em DA interno; no externo, "Incumbiu-me …" no início do texto); "No impedimento de:" (ou "No impto. de:") uma linha acima do nome, só em DA interno; várias assinaturas do mais antigo para o mais moderno, da esquerda para a direita e de cima para baixo. **Se "Por ordem:" parecer incoerente com o signatário indicado (ex.: bloco com o nome do próprio titular de "Do:"), apontar e perguntar; não retirar por conta própria**, porque o documento não mostra quem de fato assina. **Moldura "ASSINADO DIGITALMENTE"** (maiúsculas, mesma fonte, borda simples, abaixo do cargo): prevista para DA assinado pelo **Orion** (1.11.5); nos tipos I e III (certificado), a parte da assinatura é igual à do documento físico, e os templates do SIGAD-MB não trazem a moldura. "AUTENTICADO DIGITALMENTE" com nome, posto e cargo do autenticador abaixo do cargo da autoridade (1.11.6). Rubrica nas páginas anteriores à da assinatura, no canto superior direito (1.11.7). Documento assinado digitalmente não pode ser alterado (SGM-105 4.4.1).
- **Paginação (1.14)**: rodapé centralizado, "- 1 de 20 -"; documento de uma página não é numerado.
- **Divulgação (1.16 a 1.18)**: "Cópias:" quando há destinatário ("Ao:"); "Distribuição:" nos demais (Circ, OS, INST, NORM, Port, OI). Cópias: siglas em ordem alfabética, "Arquivo" por último, indicando os anexos; cópia para publicação: "DAdM c/anexo (Bol MB)". Distribuição: listas de distribuição → siglas das OM em ordem alfabética → elementos organizacionais da OM de origem → Arquivo; **sem a expressão "Internas"**; com poucos destinatários, um por linha; com muitos, na mesma linha, separados por vírgula ("Lista 881, DN-10 e Arquivo."). Documento publicado no Bol MB não publica a distribuição.
- **Páginas em continuação (1.19)**: documentos numerados, da 2ª página em diante, no canto superior direito: "Continuação do Of nº 2/2021, da DAdM."; "Continuação da Port nº 55/2021, da SGM."; "Continuação da Circ nº 10/2021, da SGM." (também Memo, OD, OS e Parecer); "Continuação da CP nº 4/2020, do DAdM-10."; "Continuação do OfExt nº 50/2021, da DGPM." (também Carta); Desp: "Continuação do 1º Desp nº 13/2020, da DAdM.". INST, NORM, OI, IN e DD seguem a marcação dos seus capítulos.
- **DA digital (MaTDoc cap. 2; SGM-105 cap. 4)**: trâmite pelo sistema da MB (a SGM-105 cita o SiGDEM; o MaTDoc cap. 26 traz os templates do SIGAD-MB); nome do arquivo no padrão "Of10-2015-HNLa-DIRF-029.4.pdf" (2.2); PDF assinado individualmente; corpo e anexos, de preferência, num arquivo só (2.3); compactar acima de 1 MB (2.4). Orion (tipo II): obrigatório imprimir e assinar uma via de próprio punho para o arquivo da OM (SGM-105 4.4 a). ICP-Brasil (tipo III): o nato-digital tem validade jurídica, a impressão é cópia simples, arquivo em PDF/A (SGM-105 4.4.1, 4.4.2 e 4.10). DA sigiloso: criptografado após a assinatura (SGM-105 4.8).

## Modo consulta (dúvidas de documentação)

1. Identificar o tipo de documento e, quando importar, o modelo (clássico ou SIGAD-MB). Se a pergunta não diz o tipo e a resposta muda conforme o tipo, responder por tipo (tabela curta) ou perguntar qual é.
2. Responder primeiro com a regra, em uma ou duas frases, e depois com o detalhe, **citando a fonte** (MaTDoc item/capítulo ou SGM-105 item). Transcrever a frase-padrão do modelo quando existir ("Esta Ordem Interna entra em vigor na presente data.").
3. Dizer quando a norma **não trata** do ponto e quando algo é **regra da casa** ou prática. Não estender uma regra a tipos que o texto não cobre (erro já cometido: afirmar que "na data da assinatura" vale para qualquer documento assinado digitalmente; o MaTDoc só mostra a fórmula nos templates SIGAD-MB de correspondência, Despacho Interno e Requerimento).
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
Antes de analisar, dizer qual é o tipo de DA e qual modelo o documento segue (clássico, caps. 4 a 25, ou template SIGAD-MB, cap. 26), usando a seção "Identificar o tipo de documento e o modelo". Conferir o documento contra o "Padrão por tipo" daquele tipo e contra o "Padrão geral". Se o tipo escolhido pelo usuário estiver errado para a finalidade (ex.: CP com o titular como destinatário, que exige Ofício; Carta para destinatário da MB), apontar. Se o modelo não puder ser identificado e isso mudar as correções, perguntar antes de gerar a minuta.

### 2. Analisar em quatro eixos
1. **Contradições e inconsistências**: dentro do documento (itens que se chocam, cabeçalho × vigência, nomes diferentes para a mesma coisa, "Chefe" × "Encarregado", "diploma" × "certificado") e entre documento e anexos (responsável que assina, título, categorias, prazos do cronograma × texto).
2. **Lacunas (cláusulas que deveriam existir)**. Checklist: casos omissos; vigência com data precisa (frase-padrão "Esta Ordem Interna entra em vigor na presente data." ou data expressa); revogação de ato anterior; prazo que cai em dia não útil; prazos de cada etapa no cronograma (início e fim); quem é o responsável por cada etapa; critérios de elegibilidade e impedimentos; sigilo e segregação de funções; tratamento de empate, votos nulos ou brancos e caso sem candidatos suficientes; guarda e destinação de documentos (gestão documental da MB); militar × servidor público (assentamentos diferentes); LGPD para foto, imagem e dados; transferência do interessado antes da conclusão.
3. **Português** (e conformidade com as regras de redação do MaTDoc): crase (caber **à**, visar **à**); regência (consistir **em**, contemplado **em**, apto **a participar**); concordância ("serão considerados os três", "votos recebido**s**"); vírgula entre sujeito e verbo; artigo faltando ("para **a** concessão"); maiúscula indevida; dois-pontos antes de enumeração; "e/ou" (evitar em texto oficial); anglicismo ("ranking" → classificação); número por extenso só quando for uma palavra ("noventa dias"), em algarismos quando tiver mais ("48 horas"), **nunca "90 (noventa) dias"** (exceto valor em R$); paralelismo ("do Militar..., **do** Militar... e **do** Servidor"); verbos conforme a hierarquia (MaTDoc 1.5.4: para superior "apresentar, solicitar, participar, submeter"; para subordinado "determinar, remeter, recomendar, informar"); autoridade citada pelo cargo, sem forma de tratamento ("por determinação do Diretor"); fecho "Respeitosamente," para superior e "Atenciosamente," para igual ou inferior, só onde o modelo prevê (Carta e OfExt, e casos de "Incumbiu-me"/"Na ausência"; o modelo do Of não tem fecho, MaTDoc 1.10 e cap. 16); barra "Vice-Diretor/Diretor" → "do Vice-Diretor e do Diretor"; gênero neutro em modelos ("ao(à)").
4. **Estilo e formatação (conferir contra "Padrão por tipo" e "Padrão geral", citando o item do MaTDoc)**: estrutura diferente do modelo do tipo (campos faltando ou a mais, local e data no lugar errado, vigência onde não cabe); fonte diferente de Carlito/Calibri; margens fora de 3,0/1,5/2,0 cm; título do documento fora do centro ou sem negrito; itens com recuo errado; NUP no lugar do grupo indicador; falta da marcação "SIGLA XX-XX" a partir da 2ª página; paginação ausente ou fora do formato "- 1 de 2 -"; distribuição fora de ordem, sem "Arquivo" no fim ou com a expressão "Internas" ou outro elemento organizacional inválido (proibido, MaTDoc 1.18 a I: retirar na minuta, conforme a regra da casa); "Cópias:" onde deveria ser "Distribuição:" ou o contrário (1.16); moldura "ASSINADO DIGITALMENTE" em documento que não é assinado pelo Orion (1.11.5: apontar e perguntar, não retirar por conta própria); "Por ordem:" que pareça incoerente com o signatário (1.11: apontar e perguntar, não retirar por conta própria); referências no cabeçalho de DA externo ou de Parecer (1.4.10; SGM-105 5.21.1); referência listada no cabeçalho e não citada no texto, ou texto que cita todas as referências com letras (usar "as referências"); alínea citada no texto com parêntese ou sem sublinhado; divisão chamada pelo nome errado ("item 3.4" em vez de "subitem 3.4"); subitem único numerado ("5.1" sem "5.2" deve ficar sem número); redundâncias ("localizado em local", "período de doze meses do ano anterior"); bloco de assinatura partido entre páginas; tabela de anexo sem linhas suficientes ou sem campos de identificação (graduação, NIP; para servidor público: cargo e matrícula SIAPE, porque servidor público não tem nome de guerra); imagem de baixa resolução para impressão (menos de 300 pontos por polegada no tamanho final); anexos listados que não vieram; **fluxograma fora do padrão BPMN** (sempre apontar e refazer, ver seção 5A).

### 3. Revisões sucessivas (quando o usuário manda nova versão)
Comparar com a rodada anterior e organizar em:
- ✅ **Resolvido**
- ⚠️ **Problemas novos criados na revisão** (redação nova com erro, inconsistência introduzida)
- ❌ **O que ainda falta**

**Respeitar as escolhas do usuário.** O que ele não adotou de propósito (por exemplo, comissão de apuração, sistema eletrônico, anexo novo) não volta a ser imposto na minuta. Listar em "deixei de fora da minuta" e oferecer reincluir. A **base da minuta é sempre a última versão que ele enviou**, e não a versão anterior do Claude.

### 4. Escolhas de mérito
Quando uma correção exige decisão de política interna (prazo mínimo, critério de elegibilidade, meio de votação, escala de avaliação), escolher uma opção sensata, aplicar na minuta e **declarar a escolha na resposta**, com a alternativa. Quando faltar um dado (nº da OI revogada, por exemplo), não inventar: deixar a sugestão só na resposta.

### 5. Gerar a minuta (com controle de alterações) e a versão limpa
Montar um `spec.json` com o texto COMPLETO do documento (base = versão do usuário) e as marcações, e rodar o gerador abaixo. Documentos com anexos podem sair num arquivo só, com quebra de página entre eles, ou em arquivos separados (`saida` diferente).

**Formato do spec** (exemplo: OI no modelo clássico do MaTDoc cap. 7):
```json
{
  "saida": "OI_03-18",
  "autor": "Claude",
  "marcacao": "COpAb 03-18",
  "blocos": [
    {"tipo":"imagem","arquivo":"img-000.png","largura":76,"altura":76},
    {"estilo":"centro","negrito":true,"segs":["MARINHA DO BRASIL"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["CENTRO DE OPERAÇÕES DO ABASTECIMENTO"]},
    {"estilo":"esquerda","segs":["02/023.1"]},
    {"tipo":"vazio"},
    {"estilo":"direita","segs":["Rio de Janeiro, RJ, 25 de setembro de 2026."]},
    {"tipo":"vazio","n":2},
    {"estilo":"titulo_doc","segs":["ORDEM INTERNA Nº 03-18"]},
    {"tipo":"vazio","n":2},
    {"estilo":"campo","segs":["Assunto:\tPrêmio Militar Padrão"]},
    {"tipo":"vazio"},
    {"estilo":"campo","segs":["Referências:\tA) SGM-105 (6ª Revisão); e"]},
    {"estilo":"campo","segs":["\tB) OI nº 20-05, desta OM."]},
    {"tipo":"vazio"},
    {"estilo":"item","segs":["1. PROPÓSITO"]},
    {"segs":["Estabelecer procedimentos para a concessão ",{"d":"do prêmio"},{"i":"dos prêmios"}," Militar Padrão."]},
    {"estilo":"item","segs":["4. PROCEDIMENTOS"]},
    {"estilo":"subitem","segs":[{"t":"4.5. ","b":true},"Caberá ",{"d":"a"},{"i":"à"}," Divisão de Organização, observada a alínea ",{"t":"b","u":true}," do subitem 4.2:"]},
    {"estilo":"subitem","segs":[{"t":"4.6. Indicação","b":true}]},
    {"estilo":"texto_sub","segs":["A indicação será feita pelo Encarregado da Divisão."]},
    {"estilo":"alinea","segs":["a) conduta militar ",{"d":"e/ou civil"},{"i":"ou funcional, no caso de servidor público"},";"]},
    {"estilo":"subalinea","segs":["I) assiduidade; e"]},
    {"estilo":"subitem","novo":true,"segs":[{"t":"7.2. ","b":true},"Os casos omissos serão resolvidos pelo Diretor."]},
    {"tipo":"tabela","larguras":[5600,3755],"centralizar":[1],"linhas":[
      ["Evento","Data-limite"],
      ["Votação",[{"d":"Até 28FEV"},{"i":"Da publicação da matéria em PD até 28FEV"}]],
      {"novo":true,"celulas":["Entrega do Relatório ao Vice-Diretor","Até 07MAR"]}
    ]},
    {"estilo":"item","segs":["8. VIGÊNCIA"]},
    {"segs":["Esta Ordem Interna entra em vigor na presente data."]},
    {"estilo":"item","segs":["9. CANCELAMENTO"]},
    {"manterProx":true,"segs":["Esta Ordem Interna cancela a de nº 03-18."]},
    {"tipo":"assinatura","nome":"NOME DO DIRETOR","posto":"Contra-Almirante (IM)","cargo":"Diretor","digital":true},
    {"estilo":"esquerda","manterProx":true,"segs":["Distribuição:"]},
    {"estilo":"esquerda","manterProx":true,"segs":["COpAb-02"]},
    {"estilo":"esquerda","segs":["Arquivo"]},
    {"tipo":"secao","marcacao":"COpAb 03-18\nAnexo {A}","rodape":"A"},
    {"estilo":"centro","negrito":true,"segs":["MARINHA DO BRASIL"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["CENTRO DE OPERAÇÕES DO ABASTECIMENTO"]},
    {"tipo":"vazio"},
    {"estilo":"centro","negrito":true,"segs":["TÍTULO DO ANEXO"]},
    {"estilo":"nota","soMarcada":true,"segs":["Arte atual (referência):"]}
  ]
}
```
- Segmento: `"texto"` normal | `{"t":..., "b":true, "u":true, "it":true, "size":10}` com formatação | `{"i":...}` **acrescentado** (inserção rastreada; fica na versão limpa) | `{"d":...}` **retirado** (exclusão rastreada; some na versão limpa).
- Estilos de parágrafo (recuos do MaTDoc): `item` (título do item, negrito, na margem, 1 linha antes; alias `titulo`), `texto` (padrão: texto do item, 1ª linha a 0,5 cm; alias `corpo`), `subitem` (1ª linha a 0,5 cm; o número vem como `{"t":"2.1. ","b":true}`), `texto_sub` (texto abaixo de subitem com título, 1ª linha a 1,0 cm), `alinea` (1,0 cm), `subalinea` (1,5 cm), `oficio` (item de Of/Memo/CP/Desp, 1ª linha a 2,5 cm), `of_sub` (subitem de correspondência, 3,0 cm), `of_alinea` (3,5 cm), `of_subalinea` (4,0 cm) (recuos do modelo do Memo, MaTDoc cap. 15), `campo` (Assunto:/Referência:/Anexo: com tabulação e recuo deslocado a 2,5 cm; usar `\t` depois do rótulo, e `"\tB) ..."` para a 2ª linha), `titulo_doc` (centro, negrito), `centro`, `direita`, `esquerda`, `nota` (9 pt itálico). Opções: `novo` (parágrafo inteiro acrescentado: texto e marca de parágrafo como inserção rastreada), `negrito`, `italico`, `tamanho`, `recuo` (em twips; 1 cm = 567), `antes`/`depois` (em twips), `manterProx`, `soMarcada` (não aparece na versão limpa; na marcada entra como conteúdo excluído, que some ao aceitar e volta ao rejeitar; bom para "arte atual (referência)").
- Documento: `marcacao` (canto superior direito a partir da 2ª página; "\n" quebra linha; "{A}" sai sublinhado), `nup` (rodapé à direita, para os DA que exigem NUP), `paginar` (false desliga a numeração; documento de uma página já sai sem número), `fonte` (padrão Calibri), `margens` (twips), `autor` (nome que aparece em cada alteração; padrão "Claude"), `data` (data/hora ISO das alterações; padrão: agora), `copiaColorida` (true gera também a cópia visual em cor fixa, não rastreável), `legenda` (texto da legenda, usado só na cópia em cores).
- Blocos especiais: `{"tipo":"assinatura","nome","posto","cargo","digital":true|"autenticado"|false,"extra":[...]}` (3 linhas em branco + bloco centralizado; `digital:true` põe a moldura "ASSINADO DIGITALMENTE", prevista para assinatura pelo Orion, MaTDoc 1.11.5: usar quando o original já traz a moldura ou o usuário confirmar Orion; template SIGAD-MB/ICP-Brasil = `digital:false`); `{"tipo":"secao","marcacao":"COpAb 03-18\nAnexo {A}","rodape":"A"}` abre um anexo em seção nova, com a marcação já na 1ª página e numeração "- A-1 de N -"; `{"tipo":"vazio","n":2}` linhas em branco (use para reproduzir os "↕" do modelo); `quebra`, `imagem` (`novo:true` = imagem acrescentada, inserção rastreada; `soMarcada:true` = imagem antiga de referência, exclusão rastreada que some ao aceitar), `tabela`.
- Tabela: `larguras` em twips, somando até 9355 (largura útil com margens 3,0/1,5 cm); a 1ª linha é cabeçalho, a menos que `"cabecalho":false`; `centralizar` recebe os índices das colunas; `alturaMin` serve para linhas em branco de formulário; linha nova = `{"novo":true,"celulas":[...]}`; linha retirada = todas as células só com `{"d":...}` (some da versão limpa); tabela inteira nova = `"novo":true`. Na marcada, linha nova vira inserção de linha e linha retirada vira exclusão de linha (rastreáveis: rejeitar devolve a retirada e remove a nova; aceitar faz o contrário).
- Mudança de número de item ou subitem: `{"t":"4.","b":true},{"d":"5","b":true},{"i":"6","b":true},{"t":". ","b":true}`.
- **Bloco de assinatura**: usar `manterProx:true` no texto do CANCELAMENTO (ou da VIGÊNCIA) e em cada linha da distribuição até a penúltima, para o bloco não partir entre páginas.
- Cuidado com espaços na fronteira entre `d` e `i`: a versão limpa tem que ler naturalmente. Conferir no passo 6.

**Gerador** (salvar como `minuta.js` na pasta do spec; a biblioteca `docx` já vem instalada; se `require('docx')` falhar, rodar `npm install docx`). Ele já aplica o padrão MaTDoc: Calibri 12, margens 3,0/1,5/2,0 cm, recuos de 0,5/1,0/1,5/2,5 cm, marcação no canto superior direito a partir da 2ª página, rodapé "- n de N -" (na versão limpa o total de cada seção é medido numa 2ª passada pelo LibreOffice; na minuta marcada o total é campo do Word, que continua certo depois de aceitar as alterações; documento limpo de uma página não é numerado), anexos em seção própria com numeração reiniciada. A minuta marcada sai com `trackRevisions` ligado e **sem a faixa de legenda** (texto fora das alterações ficaria no documento depois de "Aceitar todas"):
```javascript
// minuta.js — gera a minuta revisada e a versão limpa a partir de um spec JSON,
// no padrão do MaTDoc (Manual Técnico de Produção de Documentos da MB) / SGM-105 (6ª Rev).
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
const FONT = spec.fonte || 'Calibri';        // MaTDoc 1.2.2: Carlito ou Calibri (Word troca Carlito<->Calibri sem mudar métrica)
const SZ = (spec.tamanho || 12) * 2;
const RED = 'C00000', BLUE = '0070C0';
const AUTOR = spec.autor || 'Claude';                                        // autor que aparece em cada alteração
const DATA = spec.data || new Date().toISOString().replace(/\.\d+Z$/, 'Z');  // data/hora das alterações (ISO 8601)
const CM = (c) => Math.round(c * 567);         // centímetros -> twips
const PAGE_W = 11906, PAGE_H = 16838;          // A4
const M = { top: CM(2), bottom: CM(2), left: CM(3), right: CM(1.5), ...(spec.margens || {}) }; // MaTDoc 1.2.4
const TW = PAGE_W - M.left - M.right;          // largura útil (9355 twips = 16,5 cm)
const dir = path.dirname(path.resolve(process.argv[2]));

// recuo da 1ª linha por estilo (MaTDoc cap. 7 – forma gráfica da OI)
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

  // bloco de assinatura (MaTDoc 1.11): 4 linhas abaixo do texto, NOME/Posto/Cargo centralizados e,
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
  // "{A}" na marcação sai sublinhado: "COpAb 03-18\nAnexo {A}" (MaTDoc 7.5)
  const cab = (texto) => new Header({ children: String(texto || '').split('\n').filter(Boolean).map(l =>
    new Paragraph({ alignment: AlignmentType.RIGHT, children: l.split(/\{([^}]*)\}/).map((p, k) =>
      new TextRun({ text: p, font: FONT, size: SZ, underline: k % 2 ? {} : undefined })) })) });
  const rod = (prefixo, nup, tot, principal) => new Footer({ children: [
    ...(nup ? [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: nup, font: FONT, size: SZ })] })] : []),
    // documento de uma página não é numerado (MaTDoc 1.14); "tot" vem da versão limpa, que é o texto final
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
- **Sem faixa de título** no topo do diagrama (o nome do processo já está no título do anexo). **Uma raia por responsável** (elemento organizacional, Vice-Diretor, Diretor, SECOM etc.). Raias verticais, porque a página é A4 retrato.
- **Evento de início** (círculo de borda fina verde) e **evento de fim** (círculo de borda grossa vermelha), com rótulo.
- **Tarefa** = retângulo de cantos arredondados, azul, com **verbo no infinitivo** ("Analisar a minuta", "Divulgar em PD").
- **Gateway exclusivo** = losango amarelo com "X", pergunta ao lado ("De acordo?") e **as duas saídas rotuladas** ("Sim" em verde e "Não" em vermelho). Nunca deixar um losango sem pergunta ou uma saída sem rótulo.
- Fluxo de sequência = seta contínua. Fluxo de mensagem (`"mensagem": true`) = tracejada. Todo retorno ("Não") volta pela lateral da raia de destino; retornos para a mesma tarefa **podem compartilhar a mesma linha**, mas **toda linha de retorno leva pontas de seta vermelhas no meio de cada trecho** (horizontal e vertical), para o sentido de volta ficar visível.
- Legenda de símbolos no rodapé. Toda figura com texto: **nenhuma caixa em branco**.
- Quando o original tem caixas vazias, completar com as etapas coerentes com o texto do documento e **declarar em "Escolhas que fiz" que o conteúdo é proposta a confirmar**.

Montar um `fluxo.json` e rodar o gerador. `raia` é o índice da raia; `passo` é a linha, de cima para baixo, com um nó por passo.
```json
{"saida":"fluxograma_bpmn.png",
 "raias":["Elemento organizacional (Origem)","Vice-Diretor","Diretor","SECOM"],
 "nos":[
  {"id":"ini","tipo":"inicio","raia":0,"passo":0,"texto":"Necessidade identificada"},
  {"id":"t1","tipo":"tarefa","raia":0,"passo":1,"texto":"Elaborar a minuta e formatar conforme a SGM-105"},
  {"id":"t2","tipo":"tarefa","raia":1,"passo":2,"texto":"Analisar a minuta"},
  {"id":"g1","tipo":"gateway","raia":1,"passo":3,"texto":"De acordo?"},
  {"id":"t3","tipo":"tarefa","raia":2,"passo":4,"texto":"Apreciar e assinar a OI"},
  {"id":"t4","tipo":"tarefa","raia":3,"passo":5,"texto":"Divulgar em PD e disponibilizar na intranet"},
  {"id":"fim","tipo":"fim","raia":3,"passo":6,"texto":"OI em vigor"}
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
# 1) esquema. Rodar normal, sem python -I (o validador importa os módulos vizinhos)
python <docx-skill>/scripts/office/validate.py X_minuta_marcada.docx
# 2) o controle tem de ser nativo e sem cor fixa
unzip -p X_minuta_marcada.docx word/document.xml | grep -o '<w:ins \|<w:del \|<w:delText' | sort | uniq -c   # tem de haver w:ins, w:del e w:delText
unzip -p X_minuta_marcada.docx word/document.xml | grep -c 'C00000\|0070C0'                                  # tem de dar 0
# 3) ACEITAR TODAS = versão limpa (accept_changes.py importa office.soffice: rodar de dentro de <docx-skill>/scripts)
(cd <docx-skill>/scripts && python accept_changes.py $OLDPWD/X_minuta_marcada.docx $OLDPWD/aceita.docx)
diff <(pandoc -t plain --wrap=none aceita.docx | grep -v '^\s*$') <(pandoc -t plain --wrap=none X_versao_limpa.docx | grep -v '^\s*$')   # tem de voltar vazio
# 4) REJEITAR TODAS = documento que o usuário enviou (script rejeitar.py, logo abaixo)
python rejeitar.py X_minuta_marcada.docx rejeita.docx
diff <(pandoc -t plain --wrap=none rejeita.docx | grep -v '^\s*$') <(pandoc -t plain --wrap=none ORIGINAL.docx | grep -v '^\s*$')   # se o original for .docx; se for PDF, ler rejeita.docx e comparar com o original
# 5) aparência e texto final
soffice --headless --convert-to pdf X_minuta_marcada.docx   # ou scripts/office/soffice.py da skill docx
pdftoppm -jpeg -r 70 X_minuta_marcada.pdf chk               # LER as páginas: tachado nas retiradas, sublinhado nos acréscimos, barras laterais de revisão (a cor é a do autor no LibreOffice), tabelas, assinatura inteira
pandoc -t plain X_versao_limpa.docx                          # a versão limpa deve ler como texto final correto
pdffonts X_versao_limpa.pdf                                  # deve mostrar Carlito/Calibri, nunca Times
grep -n "Chefe" <(pandoc -t plain X_versao_limpa.docx)      # conferir a regra do Encarregado
grep -n -E "alínea [a-z]\)|item [0-9]+\.[0-9]" <(pandoc -t plain X_versao_limpa.docx)   # citação de alínea com ")" ou subitem chamado de item
grep -n -i "servidor civil\|civis" <(pandoc -t plain X_versao_limpa.docx)   # deve voltar vazio: usar "servidor público"
grep -n -i "^internas$\|revogam-se\|automaticamente cancelad" <(pandoc -t plain X_versao_limpa.docx)   # deve voltar vazio (MaTDoc 1.18, 1.5.2 c, 8.1.2, 10.2)
grep -n -E "referências [A-Z] e [A-Z]" <(pandoc -t plain X_versao_limpa.docx)   # deve voltar vazio: citação coletiva é "as referências", sem letras
```
**rejeitar.py** (espelha o `accept_changes.py` da skill docx, com perfil próprio do LibreOffice; salvar na pasta do spec):
```python
"""Rejeita todas as alterações de um .docx via LibreOffice (espelha accept_changes.py da skill docx)."""
import shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, "/mnt/skills/public/docx/scripts")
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
Enviar os dois .docx com SendUserFile (display "attach"), mais a cópia em cores se foi pedida.

## Formato da resposta
1. Uma linha dizendo o que veio (e se falta algo, por exemplo "os Anexos C e D não vieram no .zip", ou se os nomes dos arquivos não batem com o conteúdo).
2. Seções com **tabelas** "Problema | Correção", separadas por documento quando houver vários: Contradições/Inconsistências → Lacunas → Português → Estilo/Formatação (conformidade MaTDoc). Em revisões sucessivas: ✅ / ⚠️ / ❌. Na análise, chamar cada divisão pelo nome certo (item 3, subitem 3.4, alínea <u>b</u>, subalínea II) e, ao apontar desvio de formato, citar a regra ("MaTDoc 1.2.4").
3. **Escolhas que fiz**: decisões de mérito aplicadas na minuta, com a alternativa, e o que ficou de fora de propósito.
4. **Arquivos**: minuta com controle de alterações (aceitar ou rejeitar no Word) e versão limpa, em uma ou duas linhas; na primeira entrega, dizer em uma frase como ver vermelho e azul no Word (seção "Entrega obrigatória"). Se houver um próximo passo real (por exemplo, refazer a arte de um diploma em alta resolução), oferecer em uma linha.

**No modo consulta**: resposta direta na primeira frase; depois o detalhe, por tipo de documento quando a regra variar (tabela curta); frase-padrão transcrita quando houver; fonte citada em cada ponto (MaTDoc item/capítulo, SGM-105 item); ao final, o que a norma não cobre ou o que é regra da casa, se for o caso. Sem minuta, a menos que o usuário peça.

Escrever em português do Brasil, com a terminologia da MB (PD, OM, NIP, TTC, Encarregado, Plano do Dia, datas no texto de DA interno no formato 02JAN2022, com nove caracteres).