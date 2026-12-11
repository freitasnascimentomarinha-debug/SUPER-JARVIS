# Mensagens Pendentes de Resposta — Triagem, Redação Oficial e Minutas

Referência para a **Seção 10 do Relatório Gerencial** ("Mensagens Pendentes de
Resposta") e para o Anexo de minutas. Leia este arquivo ANTES de redigir qualquer
minuta. Índice:

1. O que é "mensagem pendente de resposta"
2. Taxonomia de pendências (P1–P10)
3. Regras jurídicas inegociáveis (guardrails)
4. Estrutura canônica da minuta
5. Banco de fundamentos normativos (texto conferido)
6. Modelos por tipo de pendência
7. Léxico de redação oficial (o que escrever e o que nunca escrever)

---

## 1. O que é "mensagem pendente de resposta"

É toda manifestação de fornecedor — ou de OM interna — recebida no lote que
**exige um ato de resposta da Administração** e para a qual **não há, no próprio
lote, e-mail posterior do órgão que a responda**.

Critério operacional de marcação (`requer_resposta: true`):

| Condição | Marcar? |
|---|---|
| Fornecedor formula pergunta direta (interrogação, "poderiam informar", "solicito") | Sim |
| Fornecedor pede prazo, documento, planilha, esclarecimento ou cadastro | Sim |
| Fornecedor aponta erro/inconsistência no pedido de cotação | Sim |
| Proposta recebida com vício formal (falta CNPJ, data, responsável, valor) | Sim — diligência |
| Proposta com divergência `unit × qtde ≠ total` | Sim — diligência |
| Proposta com validade/emissão fora do prazo utilizável | Sim — revalidação |
| Recusa expressa de cotar | Sim — acusar recebimento e registrar nos autos |
| Existe, no lote, e-mail do órgão posterior que já responde aquilo | Não — marcar `respondida_em` |
| Mero "recebemos, obrigado" / confirmação de leitura | Não |
| Orçamento completo, formalmente regular, sem pergunta no corpo | Não |

**Regra de ouro:** a classificação do e-mail (Orçamento / Dúvida / Recusa) e a
marcação `requer_resposta` são **independentes**. Um e-mail classificado como
Orçamento pode conter pergunta pendente; uma Recusa gera pendência de acusação de
recebimento. Nunca deduza `requer_resposta` só a partir da categoria.

---

## 2. Taxonomia de pendências

| Código | Tipo | Gatilho típico no corpo do e-mail |
|---|---|---|
| **P1** | Dúvida técnica / especificação | "qual o part number?", "o PI XXXX corresponde a...?", "aceita similar?", "podem enviar desenho/catálogo?" |
| **P2** | Prorrogação de prazo | "não conseguimos responder até...", "solicitamos mais X dias" |
| **P3** | Reenvio de documentos / planilha | "não recebemos o anexo", "a planilha veio corrompida", "reenviar modelo" |
| **P4** | Condições comerciais | frete, local e prazo de entrega, forma e prazo de pagamento, embalagem, garantia, quantidade mínima, marca/modelo |
| **P5** | Status / andamento / resultado | "já analisaram nossa proposta?", "quando sai o pregão?", "fomos vencedores?" |
| **P6** | Recusa / impossibilidade de cotar | "não trabalhamos com esse item", "sem estoque", "declinamos" |
| **P7** | Vício formal ou inconsistência na proposta | falta CNPJ/data/responsável/endereço; `unit × qtde ≠ total`; item sem unidade |
| **P8** | Proposta com validade vencida / desatualizada | orçamento antigo reapresentado; validade expirada |
| **P9** | Pedido de informação sigilosa ou que fira a isonomia | "qual o valor estimado?", "quanto os concorrentes cotaram?", "qual o teto?" |
| **P10** | Cadastro / habilitação / catalogação | SICAF, CODEMP, "como me cadastro para fornecer", "como participo do pregão" |

Toda pendência recebe ainda:

- **Criticidade**: `Alta` (bloqueia a formação do preço estimado ou a instrução do
  processo), `Média` (afeta a qualidade da cotação), `Baixa` (cortesia
  institucional, sem impacto no preço estimado).
- **Prazo sugerido de resposta**: até 2 dias úteis (Alta), 5 dias úteis (Média),
  no primeiro expediente disponível (Baixa). É prazo de gestão interna sugerido,
  não prazo legal — descreva-o como tal.
- **Providência**: o que a Administração precisa fazer além de responder
  (ex.: consultar a OM requisitante, retificar a planilha, registrar nos autos).

---

## 3. Regras jurídicas inegociáveis

Estas travas valem para TODA minuta. Violá-las produz vício no processo.

1. **Isonomia na informação.** Esclarecimento que altere, detalhe ou corrija a
   caracterização do objeto deve ser comunicado a **todos** os fornecedores
   consultados, não apenas a quem perguntou. Sempre que a minuta contiver
   esclarecimento técnico, inclua na providência: "replicar o esclarecimento aos
   demais fornecedores consultados".
2. **Sigilo do orçamento estimado.** Nunca informe valor estimado, teto, preço de
   outro fornecedor, média parcial ou "faixa aceitável". Não confirme nem negue
   se um preço está "bom". Isso induz preço e contamina a pesquisa.
3. **Cotação não é contratação.** Toda minuta que possa gerar expectativa deve
   registrar que a pesquisa integra a fase preparatória, tem caráter meramente
   estimativo e **não gera direito subjetivo, expectativa de contratação nem
   obrigação de aquisição** pela Administração.
4. **Motivação.** Toda negativa (prorrogação indeferida, informação sigilosa
   recusada) vem acompanhada da razão e do fundamento. Nunca negue sem motivar.
5. **Impessoalidade.** Sem juízo de valor sobre a empresa, sem informalidade, sem
   promessa pessoal, sem "vou tentar ver isso pra você".
6. **Não induza preço nem redação de proposta.** Pedir saneamento de vício formal
   é lícito; sugerir "reveja seu preço, está alto" não é.
7. **A minuta é minuta.** O relatório entrega **texto proposto**, sujeito a
   revisão e assinatura da autoridade competente. Nunca redija como se já tivesse
   sido enviada, e nunca declare que a mensagem foi respondida.
8. **Rastreabilidade.** Toda pendência e sua resposta devem ser registradas nos
   autos do processo (inclusive as recusas e os consultados que não responderam).
9. **Dados de terceiros.** Não reproduza na minuta nome, preço ou condição de
   outro fornecedor. Cite o próprio destinatário e o processo, nada mais.

---

## 4. Estrutura canônica da minuta

Seis movimentos, nesta ordem. Parágrafos numerados, tratamento formal, voz da
instituição (1ª pessoa do plural ou impessoal), nunca 1ª pessoa do singular.

```
Assunto: Pregão Eletrônico nº <PROCESSO> — Pesquisa de Preços — Resposta a
         <questionamento/solicitação> — <RAZÃO SOCIAL>

Ao(À) <RAZÃO SOCIAL>
A/C do Sr(a). <responsável, se identificado>

1. (REFERÊNCIA) Acusamos o recebimento da mensagem eletrônica de <data>, às
   <hora>, referente ao Pedido de Cotação nº <...>, do Pregão Eletrônico nº
   <...>, por meio da qual essa empresa <sintetize objetivamente o que foi
   pedido>.

2. (RESPOSTA) <Responda o mérito, de forma direta, sem rodeio, um assunto por
   parágrafo. Se houver mais de um questionamento, numere 2.1, 2.2, 2.3.>

3. (FUNDAMENTO) <Cite a norma que sustenta a resposta — ver §5. Um a dois
   dispositivos, os efetivamente aplicáveis. Nunca empilhe citação decorativa.>

4. (PROVIDÊNCIA E PRAZO) Solicitamos <ação objetiva> até <data/prazo>, por meio
   deste mesmo endereço eletrônico, a fim de <finalidade>.

5. (RESSALVA) Registramos que a presente pesquisa de preços integra a fase
   preparatória da contratação, destina-se exclusivamente à estimativa do valor
   da futura licitação e não gera direito subjetivo, expectativa de contratação
   ou obrigação de aquisição por parte da Administração.

6. (FECHO) Colocamo-nos à disposição para os esclarecimentos que se fizerem
   necessários.

Respeitosamente,

<POSTO/GRADUAÇÃO NOME COMPLETO>
<Função — ex.: Encarregado da Divisão de Sobressalentes>
<Organização Militar — ex.: Centro de Obtenção da Marinha no Rio de Janeiro>
<telefone> — <e-mail institucional>
```

Notas de forma:
- "Respeitosamente" para autoridade superior; **"Atenciosamente" para empresas e
  demais destinatários** — use Atenciosamente nas minutas dirigidas a fornecedor.
- Uma ideia por parágrafo; período curto; ordem direta.
- Datas por extenso na referência (`12 de agosto de 2026`), numéricas em tabela.
- Valores em reais com duas casas e, quando essenciais, por extenso.
- Não use negrito para ênfase retórica dentro do corpo da minuta.

---

## 5. Banco de fundamentos normativos (texto conferido)

Use apenas o que for pertinente. **Não invente artigo, inciso ou parágrafo.** Se a
situação não estiver coberta abaixo, fundamente pelo princípio geral (Lei nº
14.133/2021, art. 5º) ou não cite dispositivo algum — melhor sem citação que com
citação errada.

| Dispositivo | Conteúdo aproveitável na minuta |
|---|---|
| Lei nº 14.133/2021, art. 5º | Princípios: legalidade, impessoalidade, moralidade, publicidade, eficiência, transparência, motivação, isonomia, competitividade, julgamento objetivo, segurança jurídica |
| Lei nº 14.133/2021, art. 23, caput e § 1º | O valor estimado da contratação será compatível com os valores de mercado, apurado por parâmetros de pesquisa; base legal da própria pesquisa |
| Lei nº 14.133/2021, art. 24 | Possibilidade de o orçamento estimado ter caráter sigiloso — base para P9 |
| IN SEGES/ME nº 65/2021, art. 3º | Formalização: fontes consultadas, série de preços, justificativa da escolha dos fornecedores |
| IN SEGES/ME nº 65/2021, art. 4º | Condições comerciais a observar: prazos e locais de entrega, quantidade, formas e prazos de pagamento, fretes, garantias, marcas e modelos — base para P4 |
| IN SEGES/ME nº 65/2021, art. 5º, IV | Pesquisa direta com no mínimo 3 fornecedores, mediante solicitação formal por ofício ou e-mail; orçamentos não obtidos com mais de 6 meses de antecedência da divulgação do edital — base para P8 |
| IN SEGES/ME nº 65/2021, art. 5º, § 2º, I | Prazo de resposta compatível com a complexidade do objeto — base para P2 |
| IN SEGES/ME nº 65/2021, art. 5º, § 2º, II | Requisitos da proposta formal: descrição do objeto, valor unitário e total; CPF/CNPJ; endereços físico e eletrônico e telefone; data de emissão; nome completo e identificação do responsável — base para P7 |
| IN SEGES/ME nº 65/2021, art. 5º, § 2º, III | Dever de informar aos fornecedores as características da contratação do art. 4º — base para P1 e P4 |
| IN SEGES/ME nº 65/2021, art. 5º, § 2º, IV | Registro nos autos da relação de fornecedores consultados que não enviaram propostas — base para P6 |
| IN SEGES/ME nº 65/2021, art. 6º, caput e § 4º | Média, mediana ou menor valor sobre três ou mais preços; desconsideração de valores inexequíveis, inconsistentes ou excessivamente elevados; análise crítica quando houver grande variação — base para P7 |
| IN SEGES/ME nº 65/2021, art. 10 | Orçamento estimado pode ter caráter sigiloso, desde que justificado — base para P9 |
| Lei nº 9.784/1999, art. 2º | Processo administrativo federal: legalidade, finalidade, motivação, razoabilidade, interesse público — fundamento residual de qualquer resposta administrativa |

Quando o material for de aplicação militar-naval e a dúvida envolver catalogação
(PI/NSN/CODEMP), remeta ao Sistema de Abastecimento da Marinha (SAbM) e à OM
responsável pela catalogação, sem citar dispositivo de que não se tenha certeza.

---

## 6. Modelos por tipo

Os modelos abaixo são **corpo do parágrafo 2 (resposta) e do 3 (fundamento)**. A
moldura (1, 4, 5, 6 e fecho) é sempre a da Seção 4.

### P1 — Dúvida técnica / especificação

> 2. Em resposta ao questionamento, esclarecemos que o item nº <n> corresponde ao
> código PI/NSN <código>, cuja nomenclatura oficial é "<nomenclatura>", devendo a
> proposta observar rigorosamente as características técnicas constantes do
> Modelo de Proposta encaminhado. Admite-se a oferta de material equivalente
> desde que a empresa apresente, juntamente com a cotação, as especificações
> técnicas que demonstrem a equivalência com o item requisitado, cabendo à
> Administração a análise de aceitabilidade.
>
> 3. O esclarecimento ora prestado observa o disposto no art. 5º, § 2º, inciso
> III, da Instrução Normativa SEGES/ME nº 65, de 7 de julho de 2021, segundo o
> qual devem ser informadas aos fornecedores as características da contratação,
> com vistas à melhor caracterização das condições comerciais praticadas.

*Providência interna obrigatória:* replicar o esclarecimento aos demais
fornecedores consultados (isonomia). Se a resposta técnica depender da OM
requisitante, a minuta deve ser precedida de consulta interna — sinalize isso na
coluna "Providência" do quadro-resumo.

### P2 — Prorrogação de prazo

Deferimento:

> 2. Acolhemos a solicitação e prorrogamos o prazo para apresentação da proposta
> até <data>, às <hora>, mantidas inalteradas as demais condições do Pedido de
> Cotação.
>
> 3. A prorrogação encontra amparo no art. 5º, § 2º, inciso I, da Instrução
> Normativa SEGES/ME nº 65/2021, que determina a fixação de prazo de resposta
> compatível com a complexidade do objeto.

Indeferimento (sempre motivado):

> 2. Informamos que não é possível deferir a prorrogação requerida, uma vez que o
> cronograma da contratação exige a conclusão da pesquisa de preços até <data>,
> sob pena de comprometimento do atendimento da necessidade que motivou a
> demanda. Permanece essa empresa apta a apresentar proposta até o prazo
> originalmente fixado.

*Providência interna obrigatória:* prazo prorrogado para um é prazo prorrogado
para todos — comunicar a nova data a todos os consultados.

### P3 — Reenvio de documentos

> 2. Encaminhamos, em anexo, novamente o Modelo de Proposta e os documentos
> integrantes do Pedido de Cotação nº <...>, em formato <...>. Caso persista
> dificuldade de abertura do arquivo, solicitamos comunicação imediata a este
> endereço eletrônico, a fim de que seja disponibilizada forma alternativa de
> acesso.

### P4 — Condições comerciais

> 2. Quanto às condições da contratação, informamos: (i) local de entrega:
> <...>; (ii) prazo de entrega: <...>; (iii) frete: <CIF/FOB — a cotação deverá
> contemplar todas as despesas de transporte, seguro e tributos>; (iv) forma e
> prazo de pagamento: <...>, na forma da legislação aplicável; (v) garantia
> mínima exigida: <...>. A proposta deverá contemplar todos os custos diretos e
> indiretos incidentes sobre o objeto.
>
> 3. As condições acima decorrem do art. 4º da Instrução Normativa SEGES/ME nº
> 65/2021, que determina a observância das condições comerciais praticadas,
> incluindo prazos e locais de entrega, quantidade, formas e prazos de pagamento,
> fretes e garantias exigidas.

### P5 — Status / andamento

> 2. Informamos que o processo em referência encontra-se em fase de pesquisa de
> preços, etapa preparatória destinada exclusivamente à estimativa do valor da
> futura contratação. Não há, nesta fase, julgamento de propostas, classificação
> de fornecedores ou definição de vencedores. A eventual licitação será divulgada
> nos meios oficiais, assegurada a ampla publicidade e a participação de todos os
> interessados que atendam às condições do edital.

### P6 — Recusa / impossibilidade de cotar

> 2. Acusamos o recebimento da manifestação dessa empresa quanto à
> impossibilidade de apresentar proposta para <o objeto / os itens nº ...>.
> Registramos que a informação será juntada aos autos do processo, permanecendo
> essa empresa em nosso cadastro para futuras consultas relativas a materiais
> compatíveis com seu ramo de atuação.
>
> 3. O registro atende ao art. 5º, § 2º, inciso IV, da Instrução Normativa
> SEGES/ME nº 65/2021, que determina o registro, nos autos do processo, da
> relação de fornecedores consultados que não enviaram propostas.

### P7 — Vício formal ou inconsistência (diligência de saneamento)

> 2. Da análise da proposta apresentada, verificou-se <descreva objetivamente:
> ausência de CNPJ / ausência de data de emissão / ausência de identificação do
> responsável / divergência entre o valor unitário, a quantidade e o valor total
> do item nº <n>, em que consta valor unitário de R$ <x> para a quantidade de
> <q>, resultando em R$ <x·q>, enquanto foi informado o total de R$ <y>>.
> Solicitamos a retificação ou a confirmação expressa da informação, mantidos os
> demais elementos da proposta.
>
> 3. A providência decorre do art. 5º, § 2º, inciso II, da Instrução Normativa
> SEGES/ME nº 65/2021, que fixa os requisitos mínimos da proposta formal, e do
> art. 6º, § 4º, do mesmo normativo, que impõe a análise crítica dos preços
> coletados.

*Trava:* peça retificação do dado inconsistente. Nunca sugira novo valor, nem
indique qual dos dois números a Administração considera correto.

### P8 — Proposta desatualizada / revalidação

> 2. A proposta apresentada tem data de emissão de <data>, o que inviabiliza seu
> aproveitamento para composição do preço estimado da contratação em curso.
> Solicitamos, caso haja interesse, a reapresentação de proposta atualizada,
> contendo data de emissão recente e prazo de validade expresso.
>
> 3. A exigência decorre do art. 5º, inciso IV, da Instrução Normativa SEGES/ME
> nº 65/2021, que veda o aproveitamento de orçamentos obtidos com mais de 6
> (seis) meses de antecedência da data de divulgação do edital.

### P9 — Informação sigilosa / isonomia

> 2. Informamos que não é possível atender à solicitação. O valor estimado da
> contratação, bem como os preços apresentados pelos demais fornecedores
> consultados, não são divulgados nesta fase, medida que preserva a isonomia
> entre os participantes e a própria fidedignidade da pesquisa de preços, que
> restaria comprometida caso as propostas fossem formuladas a partir de
> referência fornecida pela Administração. Essa empresa deverá apresentar preço
> segundo suas próprias condições comerciais.
>
> 3. Fundamentam a presente resposta o art. 24 da Lei nº 14.133, de 1º de abril
> de 2021, e o art. 10 da Instrução Normativa SEGES/ME nº 65/2021, que admitem o
> caráter sigiloso do orçamento estimado, bem como o princípio da isonomia
> insculpido no art. 5º da mesma Lei.

### P10 — Cadastro / habilitação / catalogação

> 2. Esclarecemos que a participação em licitações no âmbito da Administração
> Pública Federal pressupõe o cadastramento da empresa no Sistema de
> Cadastramento Unificado de Fornecedores (SICAF), realizado por meio do Portal
> Compras.gov.br, sem prejuízo do atendimento às condições de habilitação
> previstas no edital da licitação correspondente. O convite para apresentação de
> cotação, por si só, não confere condição de licitante nem dispensa o
> cumprimento dos requisitos de habilitação.

---

## 7. Léxico de redação oficial

**Escreva assim:**

| Em vez de | Escreva |
|---|---|
| "Vimos por meio desta informar" | "Informamos" |
| "Gostaríamos de solicitar" | "Solicitamos" |
| "Não podemos passar essa informação" | "Não é possível atender à solicitação, uma vez que <motivo>" |
| "Obrigado pelo retorno!" | "Acusamos o recebimento" |
| "Qualquer coisa é só chamar" | "Colocamo-nos à disposição para os esclarecimentos necessários" |
| "A gente vai analisar" | "A análise será realizada por esta <OM/Divisão>" |
| "Seu preço ficou alto" | *(não escrever — vedado induzir preço)* |
| "Vocês serão contratados" / "com certeza compraremos" | *(não escrever — vedado gerar expectativa)* |

**Nunca use na minuta:** emojis; exclamação; primeira pessoa do singular;
"bom dia" isolado como abertura de documento formal; abreviações informais
("vcs", "obg", "att."); adjetivos elogiosos ou críticos dirigidos à empresa;
referência a outro fornecedor pelo nome; expressão de opinião pessoal do agente.

**Sempre inclua:** número do processo e do pedido de cotação; data e hora da
mensagem respondida; prazo objetivo, quando houver providência a cargo da
empresa; a ressalva de que a pesquisa não gera direito à contratação; a
identificação completa do signatário.
