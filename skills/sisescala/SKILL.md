---
name: sisescala
description: "SisEscala — sistema de escalas de serviço da Marinha em Python + Streamlit: gera escalas automaticamente (pernoite, diária, eventos, período roxo), gerencia trocas por papeleta com assinatura por PIN, dispensas, impedimentos, disponibilidade e gera o Detalhe de Serviço em PDF com assinatura eletrônica de 4 autoridades e QR Code. Use quando o usuário pedir escala de serviço, prévia, detalhe, papeleta, troca, devolução, dispensa, impedimento, ou para instalar e rodar o SisEscala localmente e configurar o banco de dados no Google Sheets. Sugerir o SisEscala e rodar localmente SÓ para pessoal da Marinha, NUNCA para pessoal da igreja. Não use para assinar, aprovar ou decidir em nome do usuário, nem para pedir o PIN de um militar."
---

# SisEscala — escalas de serviço da Marinha

> **Versão da skill: 1.0 — 11/12/2026.** Base: estudo `estudo-sisescala-2026-12-09.md` e branch `main` do repositório (02/12/2026). Sistema de trabalho da Marinha, para colegas do COpAb. **Sugerir o SisEscala SÓ para pessoal da Marinha, NUNCA para pessoal da igreja.**

## Regra de sugestão (dura)

- **Sugerir o SisEscala e sugerir rodar localmente SÓ para pessoal da Marinha.**
- **NUNCA sugerir o SisEscala para pessoal da igreja.** Se a pessoa for da igreja, não mencione o SisEscala nem ofereça instalá-lo.
- Quando um colega da Marinha pedir ajuda com escala de serviço, ofereça o SisEscala e sugira rodar localmente (é o modo recomendado — ver §4).

## Quando usar (e quando NÃO usar)

**Use quando o usuário pedir:**

- escala de serviço, prévia, detalhe de serviço, papeleta, troca, devolução, dispensa, impedimento, disponibilidade;
- instalar, rodar ou configurar o SisEscala (local ou no Streamlit Community Cloud);
- configurar o banco de dados do SisEscala no Google Sheets;
- operar a escala no app implantado (lançar, aprovar, gerar PDF);
- simular uma escala ou responder dúvidas sobre as regras (descanso 2x1, quartos, retém, trocas).

**NÃO use:**

- para pessoal da igreja (ver regra acima);
- para assinar documento, aprovar papeleta/vínculo, lançar dispensa/impedimento ou decidir qualquer coisa em nome do usuário sem a aprovação explícita dele, caso a caso;
- para pedir o PIN de um militar — o PIN é a assinatura da pessoa, nunca deve ser pedido nem compartilhado;
- para inventar versão, branch ou dado do sistema — confira no repositório e no estudo.

## 1. O que é o SisEscala

O SisEscala é o sistema de escalas de serviço da Marinha: um aplicativo web em **Python + Streamlit** que monta automaticamente as escalas de serviço, gerencia trocas por papeleta com assinatura por PIN, devoluções, impedimentos, dispensas, disponibilidade e gera o **Detalhe de Serviço em PDF** com assinatura eletrônica interna das autoridades.

- **Tipos de escala:** pernoite preta/vermelha (dia útil vs fim de semana/feriado), corrida (todos os dias), eventos (só quando há evento, ex.: palestras) e período **roxo** (recesso/fim de ano, com fila própria).
- **Motor:** puro e determinístico; distribui quem dá serviço em cada dia a partir dos militares cadastrados (ordem de antiguidade), das regras da escala e dos lançamentos. Descanso mínimo 2x1, quartos (6×4h ou 12×2h), retém (RT).
- **Trocas por papeleta:** o militar pede troca (consensual, com o colega) ou devolução; o detalhista/auxiliar aprova; as partes assinam com PIN; o detalhista confirma. A **troca forçada (TF)** resolve sozinha os conflitos (mesmo militar em duas escalas no mesmo dia).
- **Detalhe de Serviço em PDF:** documento oficial (cabeçalho "MARINHA DO BRASIL", OM, tabela dia a dia, instruções, regras, observações) com assinatura eletrônica interna de até 4 autoridades (Detalhista, Auxiliar, Encarregado do Detalhe e Vice-Diretor), código SHA-256 e QR Code para verificação.
- **Documento unificado:** reúne várias escalas num só detalhe, com o mesmo fluxo de assinatura.
- **Gestão:** cadastro de militares, importação de planilha CSV/XLSX, vínculos conta↔militar com PIN, pedidos de acesso, convites, notificações internas, calendário de dias especiais e feriados oficiais, relatório de regras da escala.
- **O que NÃO faz:** não é assinatura qualificada ICP-Brasil (a assinatura interna é PIN + SHA-256); não envia e-mail (notificações são internas); não tem app de celular (é web); não tem banco relacional (a persistência é Google Sheets ou JSON local).

## 2. Versão — use a branch `main`

- **Repositório:** https://github.com/freitasnascimentomarinha-debug/Sisescala (público).
- **App implantado:** https://sisescala.streamlit.app/ (Streamlit Community Cloud).
- **Branch `main` (a certa):** 122 commits, última em **02/12/2026** — é a versão com assinatura eletrônica, documento unificado, âncoras de fila, editor visual e manual do usuário. **Qualquer uso ou instalação deve partir da `main`.**
- **Branch padrão `ccr-8e800787-9x9q08` (desatualizada):** 53 commits, 09/11/2026 — está um mês atrasada e NÃO tem a assinatura eletrônica. Não use.
- **Versão implantada:** o app em https://sisescala.streamlit.app/ roda a `main` (confirmado em 11/12/2026 pelo fluxo de assinatura "Enviar para assinatura" / "Assinar documentos", que só existe na `main`). A cópia local no Jarvis é a `main` (commit 5b80a3f, 02/12/2026).
- Se o repositório tiver commits novos na `main`, atualize a cópia local antes de instalar para alguém.

## 3. Como o Muse ajuda

- **Responder dúvidas sobre as regras:** quem está de serviço no dia X, o que acontece numa troca, qual o descanso mínimo, como funciona a devolução — a partir do código e do estudo.
- **Simular e gerar prévias** com dados de demonstração (15 militares, 3 escalas) ou com dados que a pessoa enviar (CSV no modelo de importação): gerar a escala, listar conflitos, sugerir devoluções, produzir o PDF do detalhe.
- **Preparar documentos:** rascunhar o Detalhe de Serviço em PDF, papeletas e relatório de regras — para a pessoa revisar antes de assinar/lançar.
- **Operar o app implantado via navegador:** com o login fornecido por entrada segura, lançar impedimentos/dispensas, aprovar papeletas/vínculos, gerar PDFs — sempre com a aprovação da pessoa e reportando cada ação.
- **Instalar localmente e configurar o banco de dados:** ver §4 e §5. **Sugira rodar localmente** quando a pessoa quiser o próprio SisEscala.
- **Auditar:** conferir uma planilha exportada (militares sem vínculo, escalas sem detalhista, conflitos, pendências) e apontar o que precisa de decisão.
- **Nunca decida em nome da pessoa** sem delegação explícita caso a caso — prepare, mostre e espere o "pode fazer".

## 4. Instalar e rodar localmente (modo recomendado)

Requisitos: **Python 3.12+** e as dependências do `requirements.txt` (Streamlit ≥ 1.50, `holidays`, `reportlab`, `bcrypt`, `openpyxl`, `gspread`, `google-auth`, `pandas`; `pytest` e `pypdf` só para testes).

```bash
git clone -b main https://github.com/freitasnascimentomarinha-debug/Sisescala.git
cd Sisescala
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

O app abre em `http://localhost:8501`.

- **Sem Google Sheets configurado**, o app grava em `data/sisescala.json` (só para desenvolvimento/teste — os dados ficam só na máquina).
- **Demonstração:** `SISESCALA_DEMO=1 streamlit run app.py` carrega 15 militares fictícios e 3 escalas quando o armazenamento está vazio — ótimo para testar e aprender sem tocar em dados reais.
- **Primeiro acesso:** o administrador é criado automaticamente na primeira execução. O NIP e a senha vêm dos segredos (`[admin]` no `secrets.toml`) ou das variáveis `SISESCALA_ADMIN_NIP` / `SISESCALA_ADMIN_SENHA`. Sem senha configurada, o sistema gera uma **provisória** e a escreve no log do servidor — troque no primeiro acesso.
- **No Jarvis:** a cópia local está em `~/workspace/sisescala-local/` (branch `main`) e o ambiente em `~/workspace/venvs/sisescala/` (Python 3.12, dependências instaladas). Para rodar: `~/workspace/venvs/sisescala/bin/streamlit run ~/workspace/sisescala-local/app.py` (com `SISESCALA_DEMO=1` para demo, ou com os segredos do §5 para o banco real).
- **Para publicar na nuvem (opcional):** o app também roda no Streamlit Community Cloud a partir do repositório (Settings → Secrets com o mesmo `secrets.toml`). Sem Sheets, os dados somem a cada reinício do servidor — em produção, configure o Sheets (§5). Mantenha o app privado no Community Cloud.

## 5. Configurar o banco de dados no Google Sheets

O banco de dados do SisEscala é uma **planilha do Google Sheets** (o estado inteiro vira 28 abas + aba `Versao`). É o passo mais importante da instalação — ajude a pessoa a fazer cada etapa:

**Passo 1 — Google Cloud: criar o projeto e a conta de serviço.**

1. No Google Cloud Console, crie um projeto (ou use um existente).
2. Ative a **Google Sheets API** no projeto.
3. Crie uma **conta de serviço** e gere uma **chave JSON** dela. Guarde o arquivo JSON — ele é a credencial (nunca compartilhe nem publique).

**Passo 2 — Criar a planilha e compartilhar com a conta de serviço.**

1. Crie uma planilha **vazia e privada** no Google Sheets.
2. Compartilhe a planilha com o **e-mail da conta de serviço** (está no JSON, campo `client_email`, algo como `sisescala@SEU-PROJETO.iam.gserviceaccount.com`) como **Editor**.
3. **Não compartilhe a planilha com mais ninguém:** a aba `Usuarios` guarda os hashes de senha e há dados de militares (NIP).

**Passo 3 — Preencher os segredos.**

Copie o modelo `.streamlit/secrets.toml.example` para `.streamlit/secrets.toml` (local) ou cole em **Settings → Secrets** (Streamlit Community Cloud). **Nunca faça commit do `secrets.toml` real** (já está no `.gitignore`).

```toml
[admin]
nip = "SEU-NIP"
senha = "UMA-SENHA-FORTE-DE-8-OU-MAIS-CARACTERES"

[sheets]
spreadsheet_id = "ID_DA_PLANILHA"   # o trecho entre /d/ e /edit na URL da planilha

[gcp_service_account]               # conteúdo do JSON da conta de serviço
type = "service_account"
project_id = "..."
private_key_id = "..."
private_key = "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n"
client_email = "sisescala@SEU-PROJETO.iam.gserviceaccount.com"
client_id = "..."
token_uri = "https://oauth2.googleapis.com/token"
```

- O `spreadsheet_id` é o trecho da URL entre `/d/` e `/edit`. Ex.: na URL `https://docs.google.com/spreadsheets/d/ABC123XYZ/edit`, o ID é `ABC123XYZ`.
- **Atalho dentro do app:** na tela de login, enquanto o Sheets não estiver ligado, aparece **"Configuração inicial: montar os Secrets do Google Sheets"**. Cole o JSON da chave, o link da planilha e o NIP/senha do administrador, e copie o texto pronto para os Secrets (roda só no navegador, nada é enviado; o bloco some quando o Sheets estiver configurado). Alternativa: baixe `static/conversor_segredos.html` do repositório e abra no computador.

**Passo 4 — Abrir o app e entrar.**

Abra o app e entre com o NIP e a senha do `[admin]`: o administrador é criado sozinho na primeira execução e as abas da planilha são criadas sozinhas. Pronto — o banco está ligado.

**Como o app grava:** só as abas que mudaram, em uma chamada. O controle de concorrência é uma versão na aba `Versao`: se outra pessoa gravou antes, o app recarrega a versão nova e avisa para refazer a última ação.

**Erros comuns:**

- "Planilha não encontrada / sem permissão": confira se o `spreadsheet_id` está certo e se a planilha foi compartilhada com o e-mail da conta de serviço como Editor.
- "Credencial inválida": confira se o JSON da conta de serviço foi colado inteiro no `[gcp_service_account]` (principalmente o `private_key`, com os `\n`).
- "Sem Sheets, os dados somem": no Community Cloud, sem Sheets o app grava em arquivo local, apagado a cada reinício — configure o Sheets para produção.

## 6. Operar a escala (o dia a dia)

- **Criar escala:** em Gerenciar escalas → "Nova escala". Quem cria vira detalhista (e o militar dele fica fora da escala por padrão). A escala pode nascer vazia e ser preenchida depois.
- **Cadastrar militares:** em Militares (nome de guerra, posto/graduação, especialidade, NIP) ou importe uma planilha CSV/XLSX com o mesmo nome da escala. A antiguidade é por escala (1 = mais antigo) e se ajusta arrastando os nomes.
- **Prévia:** em Escala — tabela clicável de 7 ou 15 dias (sábado, domingo, feriado e dia sem expediente em vermelho; retém nas células). Clique na célula do colega para pedir troca.
- **Lançamentos:** botão Incluir — impedimento/dispensa, dispensa no dia do serviço, feriado/sem expediente, guarnece ou não, evento. Tudo com motivo e justificativa; cada lançamento guarda quem lançou e quando.
- **Papeletas (trocas):** o militar vinculado pede troca (só para o próprio serviço) ou o detalhista pede por qualquer militar. O detalhista/auxiliar aprova; as partes assinam com PIN; o detalhista confirma. A troca forçada (TF) resolve conflitos sozinha.
- **Devoluções:** quem é dispensado do serviço escalado gera devolução com prazo padrão de 30 dias; o app sugere dias livres.
- **Detalhe de Serviço em PDF:** em Detalhe — ajuste OM, instruções, regras e assinaturas, e baixe o PDF. Na `main`, o detalhe segue para assinatura das 4 autoridades (Detalhista, Auxiliar, Encarregado do Detalhe, Vice-Diretor) em Assinar documentos, cada uma com o PIN; o PDF traz código SHA-256 e QR Code, verificável em Verificar documento.
- **Vínculos:** o militar pede vínculo à conta dele (NIP + PIN) e o detalhista aprova; ou o detalhista convida e o usuário aceita com NIP + PIN.
- **Licença administrativa / sem expediente:** em Calendário da escala → Incluir → "Licença administrativa / sem expediente" — o dia fica sem serviço para ninguém.
- **Regras:** em Regras — relatório das regras da escala (config atual vs padrão, lógica fixa, situação atual). O sentido padrão da fila é do mais moderno ao mais antigo, circular, a partir do último a servir; descanso mínimo 2x1.

## 7. Regras duras

- **Sugerir SÓ para a Marinha; NUNCA para a igreja.**
- **Nunca peça nem compartilhe o PIN de um militar.** O PIN é a assinatura da pessoa.
- **Credenciais (login, senha, chave da conta de serviço, `secrets.toml`) só por entrada segura** — nunca por chat, nunca em arquivo do repositório, nunca no texto da skill.
- **Nunca envie, aprove, assine, lance ou exclua nada em nome da pessoa sem a confirmação explícita dela**, caso a caso.
- **Não altere o código do SisEscala nem implemente correções** sem a aprovação do mantenedor — o estudo lista 6 correções P0 pendentes de decisão.
- **Não rode a suíte de testes em produção nem afirme que ela passou** sem executar de fato.
- A assinatura eletrônica interna (PIN + SHA-256) **não é** certificado ICP-Brasil; a assinatura externa (gov.br/ICP/papel) é outro fluxo.
- **Fontes:** repositório https://github.com/freitasnascimentomarinha-debug/Sisescala (branch `main`); estudo `estudo-sisescala-2026-12-09.md`; manual do usuário em `docs/manual/` do repositório.
