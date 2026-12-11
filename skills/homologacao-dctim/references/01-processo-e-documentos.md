# Processo de homologação e documentos

## Sumário
1. Normas e o que cada uma cobra
2. Quem é quem (OM e agentes)
3. O processo da DCTIMARINST 33-06B
4. O pacote do ofício (7 documentos + ofício)
5. Conteúdo de cada documento, seção a seção
6. Itens que costumam confundir
7. Artefatos do PSW-MB além do ofício
8. Checklist final antes de enviar

---

## 1. Normas e o que cada uma cobra

| Norma | Assunto | O que pesa na prática |
|---|---|---|
| **DCTIMARINST 33-06B** | Conformidade, Homologação e Hospedagem de SD | Processo, DVS (Anexo B), DAIS (Anexo C), Termo de Aceitação (Anexo G); Anexo A (PSW-MB), D (metodologia tradicional), E (ágil: MDS-MB-ÁGIL), F (SOA) |
| **DCTIMBOTEC 31/002/2020** | Requisitos mínimos de segurança da informação para SD | Itens 3.1 (web), 3.2 (acesso e senha), 3.3 (dados sensíveis cifrados), 3.4 (SO atualizado), 4 (varredura do CTIM), 5 (formulário Anexo A). O item 2 diz que a análise de segurança para homologar é **atribuição exclusiva da DCTIM** |
| **DCTIMBOTEC 30/002/2023** | Tecnologias padronizadas | Tabela 1, de **uso obrigatório**: linguagem (Java, PHP, Python ou JavaScript); SGBD relacional **PostgreSQL** ou Oracle; não relacional MongoDB; Git/GitLab/SVN; IDE Eclipse/Netbeans/VSCode; Docker/Kubernetes opcional. Recomendações: React/Angular/Vue, camadas, REST/JSON, testes automatizados, login único **SCORE** (opcional) |
| **DCTIMARINST 30-17** | Adequação dos SD e bancos à LGPD | Item 3: privacidade desde a concepção e Formulário LGPD junto com o DVS. Item 4.1: privilégio mínimo e usuários de banco distintos. 4.2: inventário de dados e Plano de Contingência. 4.3: ambientes separados e **dados fictícios** fora da produção. 4.4: registrar **todas** as operações. 4.5: criptografia, pseudonimização, bloqueio e eliminação. Item 5: histórico de incidentes |
| **LGPD** (Lei 13.709/2018) | Proteção de dados | Art. 6º (necessidade, segurança, prevenção), art. 7º III e art. 23 (base legal da administração pública, sem consentimento), art. 9º e 41 (transparência e Encarregado), arts. 46–49 (segurança e incidentes), art. 38 (RIPD) |
| **e-MAG** | Acessibilidade em governo eletrônico | Não é exigido pelas normas da MB; aparece como exemplo no item 1.6 do modelo do DAIS. Atender com verificação automática (axe-core, WCAG 2.1 A/AA) fortalece o pacote |

Normas citadas que podem ser pedidas: DCTIMARINST 31-03 (referência do DACS), POSIC da MB,
DGMM-0540, Resolução CD/ANPD nº 15/2024 (comunicação de incidentes em 3 dias úteis; confirme a vigência).

## 2. Quem é quem

| Papel | Exemplo SISFERIAS | Faz o quê |
|---|---|---|
| OM solicitante / desenvolvedora | COpAb | Elabora os documentos, instala o ambiente de homologação, envia o ofício |
| Cadeia de comando | DAbM (OM superior) | Encaminha o expediente |
| OM Reguladora / OMREL / ODS | DPM (assunto pessoal) | Avalia a necessidade, preenche a **seção 12 do DVS** (parecer), encaminha à DCTIM. É a Diretoria Especializada dona do **assunto** que o sistema trata, não necessariamente a OM superior. Pergunte ao usuário. Sugestões para confirmar: pessoal → DPM; abastecimento, combustíveis e material → DAbM; finanças → DFM; saúde → DSM. Se houver dúvida, deixe em vermelho e oriente a confirmar com a OM superior |
| DCTIM | — | Classifica (Conforme/Não Conforme), emite parecer de homologação |
| CTIM | — | Varredura de vulnerabilidades; emite o certificado digital do servidor (RECIM) |
| CLTI / CD-MB | — | Hospedagem (só sistemas homologados) e banco PostgreSQL externo, se for o caso |
| Controlador | Titular da OM | Assina o Formulário LGPD; decide sobre incidentes |
| Encarregado (LGPD) | Cargo configurado no sistema | Contato dos titulares; comunica incidentes à ANPD |
| Área requisitante / gestor do produto | Departamento de Pessoal | Assina DVS e DAIS; valida entregas |
| Área de TI | Divisão de Informática da OM | Assina DVS e DAIS; verifica o item 2.3.2 do DAIS; mantém o servidor |

Ninguém é nomeado no sistema. Os nomes vão só nos campos de assinatura, preenchidos pela OM.

## 3. O processo da 33-06B (resumo)

1. **Planejamento (PLA, item 3.1)**: DVS + Formulário LGPD → OM Reguladora → DCTIM → "Conforme".
   O DVS deveria ir **antes** de desenvolver (itens 3.1.1–3.1.3). Se o sistema já existe, diga isso
   com franqueza no DVS (seção 3, "Observações"). Ele não está em uso com dados reais até homologar.
2. **Obtenção (OBT)**: DAIS e metodologia (MDS-MB-ÁGIL para pequeno porte) **antes da construção**
   (item 3.2.4). Termo de Aceitação (OBT08–10).
3. **Homologação (OBT11, item 3.4)**: solicitação formal pela OM Reguladora com DVS e DAIS
   atualizados, Termo de Aceitação, documentação do sistema, manual do usuário e Formulário de SI
   (Anexo A da 31/002). Depois vêm o parecer da DCTIM e a varredura do CTIM. As correções após a
   varredura estão previstas (item 3.4.5).
4. **Produção (PRO, item 3.6)**: uso liberado só depois da homologação; no CD-MB, só se hospedam
   sistemas homologados.

Consequências práticas que vale dizer ao usuário:
- Sistema "de teste" com dados reais contraria o item 4.3 da 30-17. Teste usa dados fictícios.
- Rodar só na rede interna **não** dispensa a homologação.
- A versão corrigida é subsídio para o Relatório de Homologação, não substituto dele.

## 4. O pacote do ofício

| # | Documento | Quem assina | Observação |
|---|---|---|---|
| 1 | **DVS** (Anexo B, 33-06B) | Área Requisitante e Área de TI | Seção 12 em branco para a OM Reguladora |
| 2 | **Formulário LGPD** (anexo da 30-17) | Responsável pelo desenvolvimento do SD e Controlador da OM | 16 perguntas SIM/NÃO com observações |
| 3 | **DAIS** (Anexo C, 33-06B) | Área Requisitante e Área de TI | Diagrama de arquitetura; formulário de hospedagem |
| 4 | **Resumo de Definições de SI** (Anexo A, 31/002/2020) | Responsável pelas definições de SI (em geral o Encarregado da Divisão de Informática ou o responsável pela segurança da informação da OM; confirmar) | Obrigatório para todo SD com login próprio |
| 5 | **Termo de Aceitação** (Anexo G, 33-06B) | Responsável pelo Sistema e Responsável pelo Desenvolvimento | 1 página |
| 6 | **Manual do Usuário** | Sem campo de assinatura nos modelos (vai como anexo do ofício; a OM pode incluir "Elaborado por") | Com capturas reais e dados fictícios (avisar no próprio manual) |
| 7 | **Documentação do Sistema** | Idem | Guia de instalação + documento de conformidade |
| — | **Ofício / mensagem de encaminhamento** | Titular da OM | Pela cadeia de comando |

Fica na OM: o **anexo ao Plano de Contingência** (30-17, 4.2). Recomendado, não de entrada:
**RIPD** (LGPD art. 38). Prepare-o se o Encarregado ou a DCTIM pedirem.

Assinatura digital, em PDF exportado do Word já preenchido e sem vermelho.

## 5. Conteúdo de cada documento

### DVS (Anexo B) — seções do modelo oficial
Cabeçalho: Marinha do Brasil / OM / "Nome do Projeto", "Nome do Sistema", "Responsável".

1. **Introdução: contexto e finalidade.** Problema atual (planilhas, retrabalho), o que o sistema faz,
   escopo e público. Inclua a subseção **1.1 Principais funcionalidades**, escrita para convencer, mas
   só com o que existe. Feche com uma tabela "Resumo por perfil de acesso", com uma coluna por perfil.
2. **Solução Proposta**: marque a classificação ("Desenvolvimento de novo SD" etc.).
3. **Estratégia de Obtenção**: desenvolvimento pela própria OM; observações sobre a versão e sobre o uso
   (por exemplo, "não está em uso com dados reais até a conclusão da homologação").
4. **Oportunidades**: ganhos e possibilidade de uso por outras OM.
5. **Análise de Impacto para integração**: diga claramente se **não há** integração técnica. Se apenas
   registra um número de outro sistema (ex.: NUP do SIGAD), escreva exatamente isso.
6. **Responsável pelo Sistema**: em vermelho.
7. **Papéis**: patrocinador, gestor do produto, desenvolvedor, Direção, encarregados, administrador do
   sistema, analista de infraestrutura, usuários; cada um com responsabilidade e quem é (cargo).
8. **Premissas e Restrições**.
9. **Requisitos Não-Funcionais**, em 9.1 a 9.11: padrão (normas e tecnologias da 30/002), sistema,
   desempenho, usabilidade e acessibilidade (e-MAG), confiabilidade (backup e restauração),
   suportabilidade, **segurança** (resumo da 31/002 e da 30-17, com os perfis), interface,
   documentação, treinamento, **infraestrutura** (servidor, rede, certificado do CTIM, backup).
   Inclua também os requisitos de **sustentação**: suporte de 1º e 2º nível, prazos de atendimento em
   vermelho e janela de manutenção.
10. **Riscos**: tabela de risco, probabilidade, impacto e mitigação. Exemplos: perda da chave,
    servidor único, desenvolvedor único, rotatividade.
11. **Referências**: normas e documentos do sistema, com a versão.
12. **Parecer da OM Reguladora ou ODS/ODG**: em branco.

Assinaturas: Área Requisitante e Área de TI.

### Formulário LGPD (anexo da 30-17)
Duas tabelas: **Medidas de Segurança**, com 10 perguntas, e **Medidas de Privacidade**, com 6.

As respostas que pedem decisão da OM:
- **Proteção física** do ambiente: SIM, mas "confirmar".
- **Redundância**: servidor único = NÃO, com a observação de que a continuidade vem dos backups e da
  restauração documentada. Vira SIM se houver virtualização com alta disponibilidade.
- **Consentimento**: NÃO, porque é dispensado por ser atribuição legal da administração
  (LGPD art. 7º, III, e art. 23). Confirmar com o Encarregado.
- **Transparência**: SIM só se o sistema exibir Aviso de Privacidade. Se não exibir, implemente
  antes de marcar SIM.

Inclua observações numeradas com:
- os dados tratados;
- as medidas de segurança;
- a declaração de que a foto não é usada para biometria;
- a ausência de dados sensíveis (art. 5º, II);
- quem vê o quê.

Assinam o responsável pelo desenvolvimento e o Controlador.

### DAIS (Anexo C)
1. **Arquitetura**:
   - 1.1 introdução com diagrama (gerado em `diagrama.py`);
   - 1.2 integração;
   - 1.3 banco: SGBD, usuários de banco, tabelas, cifragem;
   - 1.4 tamanho e desempenho: usuários, volume, simultaneidade;
   - 1.5 segurança: perfis, autenticação, cifragem, registros;
   - 1.6 outros requisitos não funcionais, como o e-MAG.

   **Não chame de SOA** uma API REST usada só pela própria interface.
2. **Infraestrutura**:
   - 2.1 necessidades, soluções e viabilidade (ex.: servidor da OM × banco no CLTI);
   - 2.2 ativos existentes, insuficientes e inexistentes;
   - 2.3 ambiente de homologação: 2.3.1 parecer da preparação, **2.3.2 validação dos itens** e
     **2.3.3 parecer de liberação** (ver seção 6).
3. **Sustentação**:
   - 3.1 formulário de hospedagem: identificação, URL, intranet, SO, linguagens, banco e collation,
     componentes de terceiros, backup, tarefas agendadas, memória/CPU/disco, permissões em pastas,
     certificado do CTIM, interação com outras redes;
   - 3.2 manutenibilidade: prazos por tipo de mudança, em vermelho.

### Anexo A da DCTIMBOTEC 31/002/2020 (Resumo de Definições de SI)
Itens 1.0 a 8.0:
1. dados do SD e classificação mais elevada (normalmente **Ostensivo**; confirmar);
2. regra do nome de usuário (NIP);
3. regra de senha;
4. armazenamento e algoritmo do hash;
5. bloqueio automático;
6. protocolos e AC emitente (CTIM);
7. processo de autenticação;
8. recuperação de senha (não há; senha provisória pelo administrador; comando no servidor).

Respostas prontas em `02-requisitos-tecnicos.md`, seção "Respostas do Anexo A".

### Termo de Aceitação (Anexo G)
Uma página: referência ao DVS de __/__/____, declaração de conclusão, local e data. Assinam o
Responsável pelo Sistema e o Responsável pelo Desenvolvimento.

### Manual do Usuário
**Parte I (militar/servidor):**
- apresentação e tabela de perfis;
- acesso e Aviso de Privacidade;
- cadastro, regras de senha, bloqueio e senha provisória;
- uso principal, passo a passo com figuras;
- impressão e documentos gerados;
- sugestões e suporte.

**Parte II (administração):**
- perfis e níveis de visão, e como configurá-los;
- painel e relatórios;
- telas de gestão;
- área de Segurança: contas, desbloqueio, redefinição de senha, prazos, configurações, LGPD,
  auditoria, registro de operações e backups.

Feche com boas práticas de proteção de dados e suporte. As capturas são feitas com dados
fictícios, e o próprio manual avisa isso.

### Documentação do Sistema
Capa + guia de instalação (INSTALACAO.md) + documento de conformidade (CONFORMIDADE.md, que
relaciona cada requisito com como é atendido, onde verificar e o que depende da OM). Exemplo em
`assets/exemplo-sisferias/CONFORMIDADE-exemplo.md`.

### Anexo ao Plano de Contingência (fica na OM)
Seções:
1. finalidade;
2. referências;
3. responsabilidades (Controlador, Encarregado, TIC, administrador, usuários);
4. como um incidente é percebido;
5. resposta em 8 etapas, com prazos: comunicar, avaliar, conter, preservar evidências, notificar a
   ETIR/CTIR.mar, comunicar a ANPD e os titulares (3 dias úteis), erradicar/recuperar, registrar;
6. situações de desastre e recuperação (serviço parado, dados apagados, perda do servidor, perda da
   chave, certificado vencido, código malicioso);
7. medidas preventivas periódicas;
8. contatos;
9. histórico de incidentes (item 5 da 30-17).

Assinam a TI e o Controlador.

## 6. Itens que costumam confundir

- **DAIS 2.3.2 (validação dos itens homologados)**: o documento traz a **lista** do que será verificado.
  A coluna de resultado é preenchida pela **área de TI da OM**, que confere no servidor de homologação
  antes do envio (cerca de 30 min, seguindo um Caso de Teste de Instalação). Depois, o CTIM/DCTIM faz
  a verificação oficial. Use a coluna "Verificado pela área de TI da OM em __/__/____" com
  "( ) OK ( ) Ressalva".
- **DAIS 2.3.3 (parecer de liberação)**: escrito **depois** da homologação pela TI. No envio, use
  "A ser preenchido após a homologação".
- **Seção 12 do DVS**: é da OM Reguladora. Deixe em branco.
- **Encarregado de dados sem nome**: o campo é configurável no sistema, com cargo e contato
  institucional. Nos documentos, use "Encarregado pelo Tratamento de Dados Pessoais da OM onde o sistema
  estiver instalado". Isso também facilita a adoção por outras OM.
- **bcrypt × SHA-256**: a 31/002 sugere SHA-256/512, mas admite "outro definido pela DE". Justifique o
  bcrypt (é lento de propósito) e marque "confirmar aceitação com a DCTIM".
- **Login por e-mail além do NIP**: aceitável, com justificativa no Anexo A.
- **Código no GitHub**: Git é aceito, mas pode ser questionado. Pergunte se há GitLab da MB e deixe
  em vermelho.

## 7. Artefatos do PSW-MB além do ofício (Anexo A da 33-06B)

Podem ser pedidos durante o processo. Quase todos dá para extrair do próprio sistema:

| Fase | Artefatos |
|---|---|
| Especificação | DOD (oficialização da demanda), TAP (abertura do projeto), ERN (regras de negócio), Glossário, DPN (processos de negócio), PCPF (pontos de função estimados), DACS (aspectos críticos de segurança: ativos, ameaças, criticidade) |
| Estratégia | AVP (viabilidade), Planilha de Classificação do Software (porte), Plano de Iteração, Plano de Testes, Parecer de Infraestrutura, PSS (Plano de Sustentação) |
| Desenvolvimento | Parecer do ambiente de homologação; contagem final de pontos de função após a homologação |
| Implantação | Plano de Ação (incidentes), Plano de Atualização e Upgrade, Relatório de Testes de Infraestrutura, Plano de Implantação, Caso de Teste de Instalação, Registro de Teste, treinamento |
| Sustentação | Termo de Recebimento, Termo de Encerramento, base de defeitos, base de resposta a ataques |

Mínimos da metodologia ágil (Anexo E):
- histórias de usuário, backlog do produto e das sprints, quadro de tarefas, releases;
- casos de uso, requisitos funcionais e não funcionais, regras de negócio com glossário;
- código-fonte, diagrama de classes, **modelo de dados**, documento de arquitetura, manual do usuário.

Papéis Product Owner, Scrum Master e equipe são atribuídos mesmo que acumulados numa pessoa.

DOD, TAP, AVP e os nomes da equipe são decisão da OM: faça minutas.

## 8. Checklist final antes de enviar

- [ ] A versão instalada no servidor de homologação é a mesma citada em todos os documentos e na tela
      de login.
- [ ] Os números de testes no DAIS (item 7 de testes de aceitação) batem com a última execução.
- [ ] Os perfis descritos no DVS, DAIS, Anexo A e Manual batem com o que o servidor permite (teste com
      uma conta de cada perfil).
- [ ] Nenhuma funcionalidade descrita sem existir ("integrado", "detecta assinatura").
- [ ] `campos_vermelhos.py` só lista o que a OM decidiu deixar para depois.
- [ ] O Encarregado está configurado no sistema (o Aviso de Privacidade mostra o cargo).
- [ ] Certificado do CTIM solicitado ou instalado; SO e antivírus atualizados (varredura do CTIM).
- [ ] Cópia da chave de criptografia guardada fora do servidor.
- [ ] Anexo ao Plano de Contingência entregue à OM.
