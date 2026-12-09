# Instalar o aplicativo AtaCotada completo (opcional)

Para quem quiser a **interface web** em vez de usar esta skill, o aplicativo completo é um app Python/Streamlit, sem banco de dados e sem login próprio. Todas as APIs que ele usa são públicas e sem chave.

## Repositório

```
https://github.com/freitasnascimentomarinha-debug/pesquisa-preco
```

## Instalação

```bash
git clone https://github.com/freitasnascimentomarinha-debug/pesquisa-preco.git
cd pesquisa-preco
pip install -r requirements.txt
streamlit run streamlit_app.py
```

O app abre em `http://localhost:8501`. Não precisa de login; as APIs são sem chave.

## O que o app tem (as abas)

- **Cotação** (um item por CATMAT), **Cotação Rápida** (até 50 itens), **Cotação Direta** (e-mail a fornecedores), **Adesões** (carona em ARP), **Notas Fiscais** (preços de NF-e), **Fornecedores** (por CNAE), **Consulta CNPJ**, **Cálculo IPCA**, **Radar de Licitações**, **O Babilaca (IA)** (chat + documentos) e outras abas de apoio.
- Todas essas funções estão cobertas por esta skill — o app é só a interface web para quem prefere clicar em vez de pedir ao Muse.

## E-mail (Cotação Direta) — única parte com credencial

O envio de e-mail precisa de credencial configurada **pelo usuário, no ambiente dele** (nunca na skill e nunca no chat):

- **Local:** crie um arquivo `.streamlit/secrets.toml` com `GMAIL_USER`, `GMAIL_APP_PASSWORD` e `COTACAO_DIRETA_SENHA` (a senha de app do Gmail, gerada na conta Google com verificação em duas etapas).
- **Streamlit Cloud:** os mesmos valores vão em **Secrets** (Settings → Secrets), não no código.
- Sem credencial, o app funciona normalmente — só o envio de e-mail fica indisponível.

## Observação sobre a versão publicada

O código do repositório já contém a correção do formato da API de preços (`tipo=codigoPdm&codigo=...`). Se a versão publicada (em nuvem) estiver desatualizada e a consulta de preço falhar com HTTP 404, é porque a implantação está com o código antigo — neste caso, rode o app localmente com o código atual do repositório, ou use esta skill (que já usa o formato correto).
