# Requisitos técnicos por norma: o que atender e como provar

Use esta lista como roteiro do diagnóstico e da adequação. Para cada item:
- o **requisito**;
- uma forma de **atender** que já passou;
- como **verificar**, de preferência com teste automatizado.

O documento de conformidade do sistema (CONFORMIDADE.md) deve ter esta mesma estrutura, com a coluna
"Situação": ✅ atendido · 📄 depende da OM · ⚠️ observação.

## Sumário
1. DCTIMBOTEC 30/002/2023: tecnologias
2. DCTIMBOTEC 31/002/2020: segurança (3.1 web, 3.2 acesso, 3.3 dados, 3.4 SO, 4 e 5)
3. DCTIMARINST 30-17: LGPD
4. Perfis de acesso (LGPD art. 6º)
5. Transparência (LGPD art. 9º e 41)
6. e-MAG / acessibilidade
7. Boas práticas que a DCTIM costuma olhar
8. Respostas do Anexo A
9. Modelo de inventário de dados pessoais

---

## 1. DCTIMBOTEC 30/002/2023 — tecnologias (Tabela 1 é obrigatória)

| Item | Aceito | Armadilha |
|---|---|---|
| Linguagem | Java, PHP, Python, **JavaScript** (TypeScript compila para JS) | — |
| SGBD relacional | **PostgreSQL** ou Oracle | **SQLite, MySQL, Supabase-como-produto e Firebase não estão na lista.** Migre para PostgreSQL. Dá para embutir o PostgreSQL no pacote (ex.: `@embedded-postgres`) e manter o "baixar e rodar" |
| Não relacional | MongoDB | — |
| Versionamento | Git / GitLab / SVN | GitHub externo pode ser questionado: pergunte pelo GitLab da MB |
| IDE | Eclipse, Netbeans, VSCode | — |
| Contêiner (opcional) | Docker / Kubernetes | Ofereça Dockerfile e docker-compose com PostgreSQL |
| Recomendado | React/Angular/Vue; camadas; REST/JSON; testes automatizados (JUnit/PyUnit/Selenium ou equivalentes: node:test, Playwright); CI; software livre; login único SCORE | SCORE é recomendação, não obrigação |

## 2. DCTIMBOTEC 31/002/2020 — requisitos mínimos de segurança

### 3.1 Interface web
| Item | Requisito | Como atender | Como verificar |
|---|---|---|---|
| 3.1.a | Navegadores padronizados da MB | Só recursos suportados por Edge, Chrome e Firefox atuais; **nada de CDN externo** (rede interna sem internet: estilos e fontes empacotados) | Abrir com a internet bloqueada; páginas de impressão também |
| 3.1.b | **HTTPS obrigatório** | HTTPS ligado por padrão (TLS 1.2+); HSTS; cookie `Secure`; HTTP só de forma explícita atrás de proxy HTTPS | Teste: servidor sem configuração responde em HTTPS |
| 3.1.c | Certificado do **CTIM** na RECIM | Aceitar PEM (`cert/key`) e `.pfx/.p12` com senha; certificado provisório gerado só até a emissão, com aviso no log | Comando de ativação documentado |
| 3.1.d | Sem cache no cliente | `Cache-Control: no-store` e `Pragma: no-cache` na API e na página principal | Teste nos cabeçalhos |
| 3.1.e | `autocomplete="off"` em formulários sensíveis, inclusive o login | Aplicar em todos os `<form>` e `<input>` (o mais simples é em todos) | Teste de navegador: nenhum campo sem `autocomplete=off` |
| 3.1.f | Autenticação só por **POST** | `GET /login` → 405 | Teste |

### 3.2 Controle de acesso e autenticação
| Item | Requisito | Como atender | Como verificar |
|---|---|---|---|
| 3.2.a | Usuário preferencialmente o **NIP** | Login por NIP (e-mail como alternativa, justificada no Anexo A) | Teste de login por NIP |
| 3.2.b | Senha com maiúscula, minúscula, número e especial, **mín. 10**, sem máximo | Regra validada **no servidor** em todos os pontos (cadastro, troca, redefinição pelo admin, linha de comando) e mostrada na tela em checklist | Teste com senhas fracas (cada regra faltando) |
| 3.2.c | Senha nunca em claro nem recuperável; hash com o **ID do usuário** | `bcrypt(SHA-256(id + ":" + senha))`, custo 12. O SHA-256 prévio remove o limite de 72 bytes do bcrypt | Ler o banco: só hash, que muda se o ID muda |
| 3.2.d | Senha padrão só na criação, com **troca obrigatória no 1º acesso** | Flag `must_change_password` para a senha inicial do admin e para as definidas pelo admin ou pela linha de comando. Até trocar, a API só aceita `/me`, `/password` e `/logout` (código `password_change_required`) | Teste: com senha provisória, outras rotas → 403 |
| 3.2.e | Senha oculta | `type="password"` (botão "mostrar" opcional) | — |
| 3.2.f | **Mensagem genérica**: "Usuário e/ou senha inválidos" | Mesma mensagem para inexistente, senha errada, sem senha e bloqueado. Igualar o tempo de resposta (comparar com um hash falso quando o usuário não existe) | Teste com os quatro casos |
| 3.2.g | **Bloqueio** após tentativas inválidas seguidas (5 para não RESERVADO) | Contador persistente no banco; no 5º erro, bloqueia, encerra as sessões e registra na auditoria. Desbloqueio só por administrador ou linha de comando no servidor. Erros na reconfirmação da área administrativa também contam. Limite adicional por IP | Teste: 5 erros bloqueiam; senha certa depois continua recusada até desbloquear |

### 3.3 Informações sensíveis no banco
Dados pessoais cifrados **pela aplicação** (AES-256-GCM) antes de chegar ao banco:
- a chave fica **fora** do banco (arquivo `data/chave-dados.key` ou variável de ambiente);
- buscas por NIP ou e-mail usam índice cego (HMAC-SHA256);
- o sistema se recusa a iniciar com a chave errada ou ausente.

Verificar:
- no `psql`, os valores começam com o prefixo da cifra (ex.: `enc:v1:`);
- teste de chave errada → o sistema não inicia.

### 3.4 SO atualizado e antivírus
É da OM 📄. O sistema facilita atualizações (pacote + script). Documente os alertas conhecidos de
dependências e por que não se aplicam.

### 4 e 5
- **Item 4**: a varredura de vulnerabilidades é feita pelo CTIM na homologação 📄.
- **Item 5**: o formulário Anexo A, preenchido (seção 8 abaixo).

## 3. DCTIMARINST 30-17 — LGPD

| Item | Requisito | Como atender | Como verificar |
|---|---|---|---|
| 3 | Privacidade desde a concepção; Formulário LGPD com o DVS | Medidas abaixo + formulário | — |
| 4.1 | Limitar dados e privilégios; **usuários de banco distintos** | Dono do banco (só migrações) e usuário da aplicação sem DDL, sem UPDATE/DELETE nas tabelas de auditoria; coletar só o necessário; usuário comum recebe do servidor **só os próprios dados pessoais** | Como usuário da aplicação: `DELETE FROM operation_log` → *permission denied*; teste de API: usuário comum não recebe nome/NIP/foto dos outros |
| 4.1 | Usuários diferentes para produção e não produção | Cada instalação com banco e senhas próprias, geradas aleatoriamente | — |
| 4.2 | Inventário de dados pessoais | Tabela da seção 9 no CONFORMIDADE.md | — |
| 4.2 | Plano de Contingência (incidentes e desastres) | Técnico: backups automáticos cifrados, cópia em rede, restauração, registro de operações. OM: anexo ao Plano 📄 | Teste de backup e restauração |
| 4.3 | Ambientes separados; **dados fictícios** fora da produção | Configuração `ambiente=homologacao` com faixa de aviso em todas as telas; gerador de dados fictícios que se recusa a rodar fora da homologação; testes só com dados fictícios | Teste: faixa visível; gerador recusa em produção |
| 4.4 | Registrar **todas** as operações, inclusive de usuários autorizados | Middleware que grava cada requisição: usuário, data/hora, IP, rota, resultado, inclusive logins recusados. Consultas repetidas agregadas (ex.: 1 por hora por usuário). Campos cifrados. Tabela só de inserção. Tela de consulta e exportação em CSV. No PostgreSQL: `log_connections`, `log_statement='ddl'` | Teste: login recusado aparece no registro; UPDATE pela aplicação é negado |
| 4.4 | Monitorar | Rotina de análise periódica pela TI; registrar no HRL a configuração dos logs do banco 📄 | — |
| 4.5 | Criptografia; pseudonimização; bloqueio e eliminação | AES-256-GCM; exclusão de usuário apaga perfil e dados dele (com backup antes); bloqueio de conta e de lançamentos | Teste de exclusão |
| 5 | Histórico de incidentes | Modelo no anexo ao Plano de Contingência 📄 | — |

## 4. Perfis de acesso (LGPD art. 6º, III, VII, VIII)

A falha mais comum, mesmo depois das outras adequações, é o perfil que **só esconde a tela**.

Cada perfil deve ser uma regra no **servidor**, com teste de recusa. O modelo que passou:

| Perfil | Vê | Altera | Área administrativa |
|---|---|---|---|
| Usuário | Só os próprios dados pessoais (dos outros, só o mínimo anônimo para indicadores gerais) | Só os próprios registros, se não bloqueado | Não |
| Encarregado de setor (admin "Apenas Setor") | Só o efetivo do próprio setor | Só registros do próprio setor; não move ninguém de setor, nem a si mesmo | **Não** (nem contas, senhas, exportação ou auditoria) |
| Direção (consulta: Visão Global somente leitura) | Toda a organização | Só os próprios registros | Não |
| Administrador com Visão Global (setor de pessoal / gestor) | Tudo | Tudo | Sim, com reconfirmação de senha |

Regras de segurança dos perfis:
- sempre resta ao menos um administrador gestor;
- promovido começa no nível mais restrito;
- ninguém eleva o próprio nível;
- na atualização de versões antigas, se nenhum gestor existir, conceder aos admins atuais para ninguém
  ficar trancado fora, e avisar a OM para ajustar.

Não esqueça: tirar um perfil da área administrativa pode tirar dele atalhos que só existiam lá
(editar o registro de outra pessoa, imprimir documento). Mova esses atalhos para uma tela que o perfil
alcança.

## 5. Transparência (LGPD art. 9º e 41)

**Aviso de Privacidade** no login (link) e no cadastro, com:
- finalidade, base legal (art. 7º, III, e art. 23) e dados tratados;
- quem acessa e as medidas de segurança;
- os direitos do titular;
- o **Encarregado (cargo) e o contato institucional**, configuráveis por cada OM na área administrativa.

O cadastro exige ciência ("Li e estou ciente"), registrada no registro de operações. É ciência, não
consentimento. Sem Encarregado configurado:
- o aviso usa texto genérico;
- o painel do administrador mostra um alerta.

Mostre "Carregando…" até os dados chegarem, para não exibir o texto genérico por um instante.

## 6. e-MAG / acessibilidade (WCAG 2.1 A e AA)

Rode o **axe-core** em todas as telas, dentro do teste de navegador, e corrija até zerar as violações.
O que costuma aparecer:
- **contraste** abaixo de 4,5:1 (texto branco em laranja, cinzas claros): escureça a paleta no tema;
- **campos sem rótulo** associado: `<label htmlFor>` ou `aria-label`;
- **botões só com ícone** sem nome: `aria-label` ou `title`;
- **imagens sem `alt`**;
- **áreas com rolagem** sem foco pelo teclado: `tabindex=0`;
- idioma da página (`lang="pt-BR"`).

Escurecer a paleta tem efeito colateral visual. Mostre capturas antes e depois ao usuário e ajuste o que
piorou (ex.: etiquetas do calendário, dias de outro mês esmaecidos), sempre revalidando com o axe.

## 7. Boas práticas que a DCTIM costuma olhar

- **Validação de entrada no servidor**: datas, ordem, somas, limites de tamanho, tipo e tamanho de
  imagem (reduzir no envio, recusar acima de 2 MB). A API não confia no navegador.
- **Consultas parametrizadas** sempre.
- **Nenhuma senha, chave ou token no código ou no front-end.** Inclua código morto e o histórico do
  git: uma análise de código encontra tudo.
- **Área administrativa com reconfirmação de senha**, que expira por inatividade (ex.: 15 min) e tem
  botão "Bloquear área".
- **Auditoria com o autor definido pelo servidor**: a tela não pode escolher o nome gravado.
- **Proteção contra requisição forjada**: exigir um cabeçalho próprio do front-end nas requisições
  que alteram dados, e cookie `SameSite=Lax`.
- **Sessão**: token aleatório de 256 bits em cookie `HttpOnly`/`Secure`; o banco guarda só o hash;
  as sessões caem ao trocar ou redefinir a senha.
- **Recuperação de acesso**: comando de administração que só roda no próprio servidor, com senha
  provisória; aviso no log quando não há administrador com senha.
- **Versão visível** na tela de login, igual à do pacote e dos documentos.

## 8. Respostas do Anexo A (modelo; ajuste ao sistema)

| Campo | Resposta |
|---|---|
| 1.0 Classificação mais elevada | **Ostensivo** (dados pessoais protegidos pela LGPD; sem informação sigilosa). Confirmar com o Controlador |
| 2.0 Nome de usuário | NIP: **Sim**. Também e-mail funcional, com justificativa (militar que ainda não usa o NIP; conta técnica `admin`) |
| 3.0 Senha | Composição exigida: **Sim**. Diferencia maiúsculas: **Sim**. Mínimo **10**, sem máximo. Regra verificada no servidor em todos os pontos; senha definida por outra pessoa é provisória |
| 4.0 Armazenamento | **No banco de dados**. **bcrypt** (custo 12) sobre **SHA-256** de (ID do usuário + senha); só o hash; irrecuperável |
| 5.0 Bloqueio | **Sim**, após **5** tentativas seguidas; desbloqueio só pelo administrador gestor, registrado; limite também por computador de origem |
| 6.0 Protocolos | HTTPS e TCP; AC emitente: **CTIM** (confirmar). TLS 1.2+, HSTS, rede interna; banco só aceita conexões locais |
| 7.0 Autenticação | Login próprio por NIP/e-mail e senha, só POST e HTTPS → conferência do hash → sessão com identificador aleatório (hash no banco) em cookie HttpOnly/Secure → perfis → reconfirmação para funções sensíveis (15 min) → registro de tudo, inclusive recusas |
| 8.0 Recuperação | Não há recuperação automática. O administrador gestor define senha provisória (troca obrigatória no 1º acesso; sessões encerradas). Sem administrador, a TI usa o comando no servidor. Tudo registrado |

## 9. Modelo de inventário de dados pessoais (30-17, 4.2)

| Dado | Tabela/coluna | Finalidade | Proteção |
|---|---|---|---|
| Nome completo | `profiles.name` | Identificação | Cifrado (AES-256-GCM) |
| NIP | `profiles.nip` | Login e identificação | Cifrado + índice cego (HMAC) |
| E-mail funcional | `profiles.email` | Login alternativo | Cifrado + índice cego |
| Senha | `auth_users.password_hash` | Autenticação | Só hash irreversível |
| Foto | `...photo_url` | Identificação visual (sem biometria) | Cifrada; reduzida |
| Texto livre (justificativa, observações) | ... | Controle administrativo | Cifrado |
| Endereço/telefone | ... | Contato | Cifrados |
| Dados funcionais (posto, setor, categoria) | ... | Filtros e organização | Não cifrados (necessários para filtros); acesso controlado |
| Autor e detalhes da auditoria | `audit_logs.*` | Trilha de auditoria | Cifrados; não alteráveis |
| Usuário, IP e detalhes das operações | `operation_log.*` | Registro de operações | Cifrados; não alteráveis |

**Necessidade (LGPD art. 6º, III; 30-17 4.1)**: questione cada campo pessoal antes de inventariá-lo.
- **CPF, RG, data de nascimento, endereço residencial e telefone pessoal** raramente são necessários
  num sistema interno onde o NIP já identifica a pessoa. Proponha removê-los.
- Se a finalidade exigir (ex.: integração futura com sistema que usa CPF), cifre o campo e, se
  houver busca, use índice cego. Mostre na tela só mascarado (ex.: `***.456.789-**`) e restrinja a
  quem precisa. Registre a justificativa no inventário e no Formulário LGPD.
- **Dados sensíveis** (art. 5º, II: saúde, biometria, religião etc.) mudam o nível de exigência. Se
  aparecerem (ex.: motivo médico de afastamento), avise o usuário e recomende RIPD.

Inclua no final a política de **retenção** (enquanto houver conta; exclusão apaga; N backups cifrados).
