# Como configurar o trabalho — BONO, Zimbra, pesquisa de preços e AtaCotada

> **Versão 1.0 — 11/12/2026.** Guia de configuração de trabalho para quem
> instala o repositório SUPER-JARVIS no COpAb (ou em outra OM da Marinha).
> Faça primeiro o guia geral ([`primeiros-passos.md`](primeiros-passos.md)):
> conta Google, GitHub, skills instaladas, Obsidian e NotebookLM. Este guia
> acrescenta só a parte de trabalho — e nada aqui exige cartão de crédito.
>
> **Regra de ouro: tudo que é credencial é a SUA.** NIP, data de nascimento,
> login e senha do Zimbra, semente do autenticador, contas do Google e do
> Canva — tudo é da pessoa que está configurando. **Nada do Marcus está
> neste kit:** nenhuma conta, senha, semente, mensagem ou e-mail dele.
> Nunca cole senha, semente ou chave no chat — use o cofre seguro do seu
> Muse ou digite na tela oficial do serviço.

---

## 1 — BONO (Boletim de Ordens e Notícias da Marinha)

**O que é:** o boletim diário da Marinha, com ordens, transmissões de cargo,
portarias, prazos e notícias das OMs. A skill `rotina-estudo-bono` lê a
edição do dia e uma edição antiga (backfill), estuda e arquiva no Obsidian.

**Como configurar:**

1. Abra o site `https://bono.marinha.mil.br/bono/` no navegador do seu Muse.
2. O login pede **NIP + data de nascimento + CAPTCHA** (imagem). Digite os
   **seus** dados — o seu NIP e a sua data de nascimento.
3. **Os seus dados de login não são armazenados em lugar nenhum.** Não
   estão em nenhum arquivo, memória ou log — e nunca devem ser escritos em
   nenhum deles. Se a sessão expirar e o site pedir login de novo, o Muse
   pede os dados a você na hora e encerra sem ler nada, em vez de inventar.
4. Se a página travar na verificação "Confirme que é humano" (Cloudflare)
   em loop, peça ao Muse para trocar de ambiente de navegador e tentar de
   novo. Se nenhum passar, encerre e tente mais tarde.
5. Peça ao Muse para carregar a skill `rotina-estudo-bono` e diga a ele onde
   está o seu cofre do Obsidian — é lá que ficam as notas de estudo (uma por
   edição lida) e o controle de edições lidas.

**O que a rotina faz (todo dia útil):** lê a edição do dia (só a seção
GERAL), lê uma edição antiga em backfill (primeiro todas as de 2026, depois
2025, depois 2024), escreve a nota de estudo no Obsidian e avisa você com
um resumo curto (número e data da edição + 2 ou 3 destaques).

**Custo:** grátis. **Obrigatório:** só se você trabalha com o BONO.

---

## 2 — Zimbra (e-mail institucional)

**O que é:** o webmail do trabalho (`https://webmail.marinha.mil.br/`). Com
acesso a ele, o Muse lê os e-mails, aprende o seu jeito de escrever, redige
respostas e organiza contatos, orçamentos e anexos. A skill
`email-trabalho-marcus` registra estilo, contatos e rotinas de e-mail —
peça ao seu Muse para carregá-la quando for trabalhar com e-mail.

**Como configurar:**

1. Diga ao seu Muse qual é o sistema de e-mail (Zimbra) e o endereço do
   webmail (`https://webmail.marinha.mil.br/`).
2. Ele abre o webmail e pede para você fazer o login — você digita o **seu**
   usuário e a **sua** senha na tela oficial do serviço (nunca no chat).
   Versão "Padrão", marcando "Permanecer conectado".
3. Se a página travar na verificação "Confirme que é humano" (Cloudflare),
   peça ao Muse para trocar de ambiente de navegador — um dos ambientes
   passa direto para a tela de login.
4. **Autenticação em dois fatores (código de 30 segundos):** o Zimbra pede,
   além da senha, um código gerado por um aplicativo autenticador no seu
   celular. Você tem duas opções:
   - **Guardar a semente no cofre seguro do Muse:** ele gera o código
     sozinho na hora do login. A semente é como uma senha: quem tem ela,
     entra na conta. **Nunca cole a semente no chat** — passe pelo cofre
     seguro do Muse.
   - **Guardar a semente com você:** você não entrega nada ao Muse. Cada
     vez que ele precisar entrar no e-mail, ele avisa e você digita o código
     do seu aplicativo autenticador na hora.
5. Depois do login, a sessão fica aberta na aba do navegador. **Não
   deslogue** — o Muse reusa a sessão nas próximas leituras.

**Regras de ouro (valem para todo mundo):**

- **O Muse nunca envia, responde, encaminha, exclui ou move e-mail nenhum
  sem a sua confirmação.** Rascunhos podem ser preparados; o envio é sempre
  seu.
- **E-mail não lido que for aberto volta a ser marcado como não lido** depois
  da leitura, para você não perder.
- **Conferir destinatários e cópias antes de qualquer envio.** Errar o Cc
  aqui é errar com o chefe e com setores inteiros.

**Custo:** grátis. **Obrigatório:** não — só se você tiver e-mail
institucional e quiser essa ajuda.

---

## 3 — Pesquisa de preços (web + navais)

**O que é:** a skill `pesquisa-precos-web-print` (v1.6) pesquisa preços na
web e monta um mapa comparativo com prints como prova, fechando tudo num
relatório em PDF. Para itens navais, use `pesquisa-precos-navais`; para
orçamentos, `pesquisa-web-orcamentos`.

**Como funciona (método):**

- **Só preços em reais, de lojas brasileiras.** Preço em moeda estrangeira
  (dólar, euro) é descartado, mesmo com conversão — não se converte nem se
  anota como referência no mapa.
- **Firecrawl sem chave, com termos de busca variados** (ampla, específica,
  marca, palavra solta) — várias consultas por item, em vez de uma só fixa.
  O navegador fica como reserva para tirar os prints e ler páginas que o
  Firecrawl não lê.
- **Lojas especializadas primeiro**, por natureza do item — e nunca
  marketplaces.
- **Todo preço tem print** da página da loja como prova. Se a página de um
  preço não abrir para tirar o print, esse preço é descartado e outro é
  buscado — até 3 tentativas. Se depois de 3 tentativas não conseguir o
  print, o item fica com menos de 3 preços e o relatório diz isso, sem
  inventar.
- **Nunca inventar preço nem print.**

**Como usar:** dê ao Muse a lista de itens e peça o mapa comparativo em PDF.
Ele pesquisa, tira os prints, monta o mapa e entrega o relatório.

**Custo:** grátis (Firecrawl sem chave, sem login). **Obrigatório:** não —
só quando precisar pesquisar preço.

---

## 4 — AtaCotada (aplicativo de cotação)

**O que é:** um aplicativo web (Python/Streamlit) de pesquisa de preços e
cotações, com as abas Cotação, Cotação Rápida (até 50 itens), Cotação
Direta (e-mail a fornecedores), Adesões (carona em ARP), Notas Fiscais
(preços de NF-e), Fornecedores (por CNAE), Consulta CNPJ, Cálculo IPCA,
Radar de Licitações e O Babilaca (IA). A skill
`atacotada-pesquisa-precos` cobre as mesmas funções sem o aplicativo — o
app é só a interface web para quem prefere clicar em vez de pedir ao Muse.

**Como instalar (na sua máquina):**

```bash
git clone https://github.com/freitasnascimentomarinha-debug/pesquisa-preco.git
cd pesquisa-preco
pip install -r requirements.txt
streamlit run streamlit_app.py
```

O app abre em `http://localhost:8501`. Não precisa de login; as APIs que ele
usa são públicas e sem chave.

**E-mail (Cotação Direta) — única parte com credencial:** o envio de e-mail
precisa de credencial configurada **por você, no seu ambiente** (nunca na
skill e nunca no chat). Crie um arquivo `.streamlit/secrets.toml` com
`GMAIL_USER`, `GMAIL_APP_PASSWORD` e `COTACAO_DIRETA_SENHA` (a senha de app
do Gmail, gerada na sua conta Google com verificação em duas etapas). Sem
credencial, o app funciona normalmente — só o envio de e-mail fica
indisponível.

**Custo:** grátis. **Obrigatório:** não — é opcional; a skill já cobre as
funções.

---

## Checklist final — trabalho configurado

- [ ] BONO: login feito com os **seus** dados; skill `rotina-estudo-bono`
  carregada; cofre do Obsidian indicado ao Muse
- [ ] Zimbra: login feito com os **seus** dados; 2FA resolvido (semente no
  cofre seguro ou código digitado por você); sessão aberta
- [ ] Pesquisa de preços: skill `pesquisa-precos-web-print` instalada; 1
  mapa de teste gerado em PDF
- [ ] (Opcional) AtaCotada instalado e abrindo em `http://localhost:8501`
- [ ] Nada do Marcus no seu sistema: nenhuma conta, senha, semente ou dado
  dele — tudo que o kit pede é **seu**

## O que é seu e o que não está no kit

| Item | De quem é | Onde fica |
| --- | --- | --- |
| NIP e data de nascimento (BONO) | Seu | Só na sua cabeça — nunca em arquivo |
| Login e senha do Zimbra | Seu | Tela oficial do webmail / cofre seguro |
| Semente do autenticador (2FA) | Sua | Cofre seguro do Muse, ou só no seu celular |
| Conta Google, Canva, GitHub | Sua | Suas contas, conectadas por você |
| Contas, mensagens e e-mails do Marcus | Dele | **Fora do kit — não vêm junto** |
| Chaves e segredos do Hermes/Oracle | Dele | **Fora do kit** (a parte do Hermes não faz parte deste guia) |

---

*Versão 1.0 — 11/12/2026. Guia de configuração de trabalho do SUPER-JARVIS.*
