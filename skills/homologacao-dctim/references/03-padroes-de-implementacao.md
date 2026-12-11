# Padrões de implementação

Cada padrão abaixo foi implementado e testado no SISFERIAS (Node 22 + Express 5 + PostgreSQL 17 +
React 19). O código real está em `assets/codigo-referencia/`. Em outra stack, reproduza o
**comportamento** e os **testes**, não o código.

## Equivalentes em outras stacks da lista da 30/002

| Necessidade | Node (referência) | Python (Flask/Django) | Java (Spring) | PHP (Laravel) |
|---|---|---|---|---|
| Hash de senha | `bcryptjs` sobre SHA-256(id:senha) | `bcrypt` ou `passlib` sobre `hashlib.sha256` | `BCryptPasswordEncoder` sobre `MessageDigest` SHA-256 | `password_hash(PASSWORD_BCRYPT)` sobre `hash('sha256')` |
| AES-256-GCM | `crypto.createCipheriv('aes-256-gcm')` | `cryptography...AESGCM` | `Cipher.getInstance("AES/GCM/NoPadding")` | `openssl_encrypt(..., 'aes-256-gcm')` |
| Índice cego | `crypto.createHmac('sha256')` | `hmac.new(..., hashlib.sha256)` | `Mac.getInstance("HmacSHA256")` | `hash_hmac('sha256')` |
| PostgreSQL | `pg` | `psycopg` / SQLAlchemy | JDBC / JPA | PDO pgsql / Eloquent |
| Sessão em cookie seguro | cookie próprio HttpOnly/Secure/SameSite | `SESSION_COOKIE_SECURE/HTTPONLY/SAMESITE` (Flask), `SESSION_COOKIE_*` (Django) | Spring Session + `server.servlet.session.cookie.*` | `config/session.php` (`secure`, `http_only`, `same_site`) |
| Testes de API | `node:test` | `pytest` + test client | JUnit + MockMvc | PHPUnit |
| Navegador e acessibilidade | Playwright + `@axe-core/playwright` | Playwright para Python + `axe-playwright-python` | Selenium/Playwright Java + axe-core | Playwright/Dusk + axe-core |

Migração de SQLite para PostgreSQL em Python: ajuste a URL do SQLAlchemy ou dos `DATABASES` do
Django, gere migrações (Alembic ou `makemigrations`) e escreva um script de cópia com contagem
antes e depois. Se o projeto não usar ORM, revise as consultas: `?` vira `%s`, mudam os tipos de
data e mudam os booleanos.

## Sumário
1. Arquitetura mínima aceitável
2. Senhas e autenticação
3. Sessão, cookie e proteção contra requisição forjada
4. Área administrativa com reconfirmação
5. Perfis e permissões no servidor
6. Cifragem de dados pessoais
7. Banco: PostgreSQL, privilégio mínimo, migrações
8. Registro de operações e auditoria
9. HTTPS e certificado do CTIM
10. Ambiente de homologação e dados fictícios
11. Backups, restauração e recuperação de acesso
12. Front-end: autocomplete, acessibilidade, sem dependências externas
13. Empacotamento e atualização

---

## 1. Arquitetura mínima aceitável

```
Navegador (React) --HTTPS--> Servidor de aplicação (API REST/JSON, regras, perfis, cifragem)
                                  |-- SQL --> PostgreSQL (só conexões locais ou do servidor)
```

- O navegador **nunca** fala com o banco. Supabase/Firebase com chave pública e regras no banco
  (RLS) não servem: uma RLS desligada expõe tudo. Toda regra fica no servidor.
- O mesmo servidor entrega a interface compilada e a API. Nada de CDN: a rede interna não tem internet.
- Camada única de acesso ao banco (`db.js`): trocar de banco mexe só nela.

## 2. Senhas e autenticação (31/002, 3.2)

Ver `assets/codigo-referencia/server/auth.js` (`checkAccountPassword`) e `crypto.js`
(`hashPassword`, `verifyPassword`, `passwordProblems`).

- **Hash**: `bcrypt(SHA-256(userId + ":" + senha))`, custo 12, com prefixo de versão (ex.: `sf2$`)
  para migrar hashes antigos. Hashes bcrypt legados (ex.: exportados do Supabase) continuam valendo
  e, se a senha não cumprir a regra nova, o usuário troca no próximo acesso.
- **Regra** (`passwordProblems`): pelo menos 10 caracteres, com maiúscula, minúscula, número e
  especial. A mesma função é usada no cadastro, na troca, na redefinição pelo admin e no script de
  linha de comando. O front-end mostra um checklist com o que falta.
- **Mensagem única** de falha e **tempo igualado**: quando o usuário não existe, compare com um hash
  falso.
- **Bloqueio**: `failed_attempts` e `locked_at` no banco. No 5º erro seguido, bloqueia, apaga as
  sessões e registra na auditoria. A senha certa não desbloqueia. Erros da reconfirmação
  administrativa também contam. Limite por IP (ex.: 30 erros em 15 min).
- **Senha provisória** (`must_change_password`): a inicial do admin e as definidas por outra pessoa.
  O middleware `requirePasswordChanged` só deixa passar `/auth/me`, `/auth/password` e
  `/auth/logout`.
- **Trocar a própria senha** exige a senha atual, e a nova tem de ser diferente. As outras sessões
  são encerradas.
- **Admin inicial**: criado na primeira execução, com senha aleatória provisória mostrada no console
  e num arquivo `ADMIN_INICIAL.txt` (permissão 600), que deve ser apagado depois. Se não houver
  admin com senha, o log mostra um aviso com o comando de recuperação.

## 3. Sessão, cookie e requisição forjada

- Token aleatório de 32 bytes em cookie `HttpOnly`, `Secure` e `SameSite=Lax`. O banco guarda só o
  SHA-256 do token. Validade de alguns dias; limpeza periódica dos expirados.
- `requireAppHeader`: toda requisição que altera dados precisa de um cabeçalho próprio
  (ex.: `X-Requested-With: sisferias`), que outro site não consegue enviar sem CORS.
- Ao redefinir a senha de alguém, derrube todas as sessões dessa pessoa.

## 4. Área administrativa com reconfirmação

- `POST /auth/elevate` confere a senha do próprio administrador e grava `elevated_until` na sessão
  (ex.: 15 min). Cada ação administrativa renova o prazo, e há um botão para encerrar.
- `requireElevated` = é administrador gestor **e** a reconfirmação está válida; senão, 403 com
  `code: 'reauth_required'`, que a tela usa para pedir a senha.
- Cada entrada e cada tentativa errada vão para a auditoria com o nome de quem tentou.
- **Nunca** uma senha compartilhada da área (ex.: `admin1234` no navegador).

## 5. Perfis e permissões no servidor

Lição principal: **o filtro de tela não é permissão**. Para cada perfil, liste as ações e escreva um
teste de API que tenta cada ação proibida e espera 403.

Modelo usado (colunas em `profiles`):
- `role` ('admin' | 'user');
- `view_all_sectors` (vê toda a OM);
- `read_only` (perfil de consulta).

Funções:
```js
const isAdmin        = req => req.user?.role === 'admin';
const seesAllSectors = req => isAdmin(req) && !!req.user.view_all_sectors;            // inclui consulta
const isGlobalAdmin  = req => seesAllSectors(req) && !req.user.read_only;              // gestor
```
- **Leitura**: o gestor e a consulta veem tudo. O encarregado só vê perfis e registros com o setor
  efetivo igual ao dele. Dos outros, recebe a versão mínima (sem dados pessoais). O usuário comum
  recebe completos só os próprios dados.
- **Escrita** (`assertCanEdit`): o gestor pode tudo. A consulta só altera os próprios registros. O
  encarregado só altera registros cujo setor atual **e** o novo são o dele, e não muda o próprio
  setor (isso mudaria a própria visão). O usuário só altera os próprios registros e, se estiver
  bloqueado, nada.
- **Área administrativa, auditoria, exportação, contas e senhas**: só o gestor (`requireGlobalAdmin`
  e `requireElevated`).
- **Invariantes**:
  - não remover o último gestor (nem rebaixando, nem tirando a visão, nem virando consulta);
  - admin não exclui a própria conta;
  - promovido começa como "Apenas Setor".
- **Atualização de instalações antigas**: ao iniciar, se existem admins mas nenhum gestor, promova
  os admins atuais a gestor (`seed()`), para ninguém ficar trancado fora.
- **Front-end**: esconda menus e rotas pelo mesmo critério (`viewAllSectors && !readOnly`), mas só
  como conveniência. E ofereça os atalhos de que o perfil precisa numa tela que ele alcança.

## 6. Cifragem de dados pessoais (31/002 3.3; 30-17 4.5)

Ver `crypto.js` em `assets/codigo-referencia/server/`.

- Chave mestra de 32 bytes em arquivo fora do banco (`data/chave-dados.key`, permissão 600) ou em
  variável de ambiente. Dela se derivam a chave de cifra e a chave do índice cego.
- `encrypt`: AES-256-GCM com IV aleatório e prefixo de versão (`enc:v1:`). `decrypt` aceita valores
  antigos sem prefixo (migração).
- `blindIndex`: HMAC-SHA256 do valor normalizado (minúsculas, sem espaços), em coluna própria
  (`email_hash`, `nip_hash`) com índice único, para login e para impedir duplicidade.
- O esquema declara quais colunas são cifradas (`encrypted: [...]`), e a camada de banco cifra e
  decifra sozinha. O resto do código não sabe da cifra.
- Guarde a **impressão digital** da chave no banco. Se não conferir ao iniciar, o sistema se
  recusa a iniciar (não grava dados ilegíveis).
- Avise a OM em todo lugar: **guardar cópia da chave fora do servidor**. Sem ela, nem os backups
  podem ser lidos.

## 7. Banco: PostgreSQL, privilégio mínimo, migrações

- PostgreSQL **embutido** no pacote (baixar e rodar, escutando só em localhost) ou **externo**
  (CLTI), com um comando `banco preparar` que cria o banco e os dois usuários.
- **Dois usuários**: dono (migrações) e aplicação. A aplicação tem SELECT/INSERT/UPDATE/DELETE nas
  tabelas, **sem** UPDATE/DELETE/TRUNCATE nas tabelas de auditoria e sem escrita na tabela de
  migrações. Senhas aleatórias por instalação.
- **Migrações** versionadas (`schema_migrations`), aplicadas pelo dono ao iniciar, sempre
  idempotentes (`ADD COLUMN IF NOT EXISTS`). Ao adicionar uma coluna lida pelo código, inclua-a na
  migração **e** na definição do esquema usada por importação e exportação.
- Migração de SQLite ou de exportações antigas: na primeira execução, copie os dados, preserve as
  senhas e renomeie o arquivo antigo. Escreva um teste para isso.
- Consultas sempre parametrizadas.

## 8. Registro de operações e auditoria (30-17 4.4)

- **Registro de operações** (`oplog.js`): middleware em toda requisição da API. Grava usuário (ou
  "anônimo"), IP, método e rota traduzidos em operação legível, resultado (status) e detalhe.
  Inclui logins recusados.
- Ignore rotas de saúde e de leitura muito frequentes, e agregue GETs repetidos (1 por hora por
  usuário e rota).
- Campos de usuário, IP e detalhe cifrados. Tabela só de inserção para a aplicação.
- **Auditoria de negócio** (campo a campo: quem, quando, campo, valor anterior, valor novo): o **nome
  do autor vem da sessão no servidor**, nunca do corpo da requisição.
- Tela de consulta com filtro "só recusadas/erros" e exportação CSV (só para o gestor).

## 9. HTTPS e certificado do CTIM

- HTTPS **por padrão**. Sem certificado configurado, gere um provisório (RSA, SAN com nomes e IPs da
  máquina) e avise no log.
- Aceite PEM (`--cert --key`) ou PFX com senha (`--pfx --senha`), num comando como
  `npm run https -- ativar ...`. Disponibilize o certificado público para download, para instalar
  nas estações.
- Cabeçalhos: `Strict-Transport-Security`, `Cache-Control: no-store`, `Pragma: no-cache`,
  `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: same-origin`.
- Só permita HTTP com configuração explícita, quando houver proxy HTTPS na frente.

## 10. Ambiente de homologação e dados fictícios (30-17 4.3)

- Configuração `ambiente: "homologacao"`: faixa de aviso em todas as telas e no título.
- O gerador de dados fictícios recusa rodar se o ambiente não for homologação.
- Os testes automatizados sobem uma instância própria com dados fictícios.

## 11. Backups, restauração e recuperação de acesso

- Backup automático diário (JSON com os dados cifrados), mantendo os N mais recentes, e backup
  antes de toda operação destrutiva (importação, exclusão de usuário).
- Cópia para pasta de rede **em segundo plano e com tempo limite**: uma pasta de rede fora do ar não
  pode travar o sistema. Teste isso.
- Restauração pela tela (importar no modo substituir, com backup antes) e por comando.
- Importação com pré-visualização, transação única, sem duplicar (chave natural) e relatório de
  linhas com erro.
- Recuperação: `npm run admin -- --login X --senha Y`, só no servidor, define senha provisória e
  desbloqueia.

## 12. Front-end

- `autocomplete="off"` em todos os campos e formulários.
- Acessibilidade (ver `front/a11y.ts` em `assets/codigo-referencia/`): um helper com
  MutationObserver dá `aria-label` a campos sem rótulo (a partir do rótulo do grupo, do placeholder ou
  do title), nome a botões só com ícone e `tabindex=0` a áreas com rolagem. A paleta do Tailwind foi
  escurecida no tema para chegar a 4,5:1 (`front/tailwind.config.js`).
- Nada de CDN: estilos compilados também nas janelas de impressão.
- Versão real na tela de login (injetada do `package.json` na compilação).
- Atualização automática dos dados (ao trocar de tela, ao voltar para a aba, a cada 60 s) sem
  apagar o que o usuário está digitando.

## 13. Empacotamento e atualização

- **Instaladores** para Windows (`.exe`, Inno Setup) e Ubuntu (`.deb`), e pacote zip por plataforma, todos
  com o Node.js e o PostgreSQL embutidos, sem internet. Os instaladores instalam o serviço, liberam o
  firewall, mostram a senha inicial e nunca apagam os dados. Veja `08-instaladores.md`.
- Inclua os scripts `iniciar`, `instalar-servico` e `remover-servico`, mais o comando de administração
  `sisferias.cmd` / `sisferias`, para que nada dependa do npm na máquina de destino.
- Publicação por workflow de CI que **roda os testes antes** de gerar o pacote
  (`ci/release.yml` em `assets/codigo-referencia/`).
- Atualizar = backup → parar o serviço → substituir os arquivos **mantendo `data/`** → iniciar
  (migrações automáticas) → conferir a versão na tela de login.
- Mantenha um histórico de versões no README, com a "ação na atualização" de cada versão.
