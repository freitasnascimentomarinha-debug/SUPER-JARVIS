# email-trabalho-marcus

Skill do e-mail de trabalho (Zimbra / COpAb / Marinha): como escrever, para quem, quem vai em cópia, quais trabalhos chegam e como consolidar. Criada a partir do estudo de enviados e recebidos no webmail. Objetivo: quando pedir para redigir, responder, encaminhar, anexar, criar pasta ou arquivar, não sair do zero — escrever no estilo certo, com os destinatários e as cópias certas.

> **Versão para o repositório público.** Os identificadores pessoais foram trocados por placeholders (`<...>`) — substitua pelos seus antes de usar. Os nomes dos colegas ficam, pois são os mesmos para quem usa. Nenhuma credencial, semente ou dado consolidado de trabalho acompanha esta skill. A tabela consolidada de metas SGM 2027 não vai no repositório — cada um consolida as suas.

## Acesso

- Webmail: https://webmail.marinha.mil.br/ — conta <seu-email>@marinha.mil.br (senha no cofre seguro, nunca no chat).
- Login é por usuário + senha, sem SSO e sem certificado. Versão "Padrão", marcar "Permanecer conectado".
- **Cloudflare Turnstile:** o Environment 1 é rejeitado (o checkbox "Confirme que é humano" volta sempre); o **Environment 2 passa direto** para a tela de login. Usar sempre o Environment 2 para o webmail.
- **2FA por aplicativo autenticador:** o código (TOTP) expira em ~30 s. Pedir um código fresquinho e passar na hora; se vencer, pedir outro. Não reutilizar código anterior. (Opção: guardar a semente do autenticador no cofre seguro do Muse para gerar o código automaticamente — nunca em conversa nem em arquivo do repositório.)
- Sessão fica aberta na aba do navegador. Não deslogar.

## Quem é você no trabalho

- <SEU NOME COMPLETO>, <seu posto/graduação>, Secretário do Vice-Diretor do Centro de Operações do Abastecimento (COpAb).
- Chefe direto: Vice-Diretor do COpAb, CMG (IM) Roma. Cadeia de TI: 1º Ten Gustavo Saraiva e SO-PD Rogério.
- Assinatura padrão (sempre no fim):
  ```
  Respeitosamente,
  <SEU NOME COMPLETO>
  <seu posto/graduação>
  Secretário do Vice-Diretor
  Centro de Operações do Abastecimento
  Ramal: <seu ramal>
  ```
- Em carta formal a cidadão, o fecho é "Atenciosamente," e a assinatura leva o telefone <seu telefone>.

## Regras de ouro

1. **Nunca enviar, responder, encaminhar, excluir ou mover nada sem a confirmação do usuário.** Rascunhos podem ser preparados; o envio é sempre dele.
2. **E-mail não lido que for aberto volta a ser marcado como não lido** depois da leitura, para ele não perder.
3. **E-mails curtos são a regra:** 1–3 frases + assinatura. Encaminhamentos muitas vezes vão só com a assinatura, sem texto.
4. **Conferir destinatários e cópias antes de qualquer envio** (ver § Contatos). Errar o Cc aqui é errar com o chefe e com setores inteiros.
5. **Assuntos em maiúsculas**, com o contexto entre parênteses (mês, CNPJ, número do documento). Ex.: `RELAÇÃO DE ESTÁGIARIOS - ATIVOS - novembro/26 - CENTRO DE OPERAÇÕES DO ABASTECIMENTO (00394502034120)`.
6. Manter as cadeias `Fwd:` / `Re:` e os postos/siglas militares (2ºSG-PL, 1º Ten, CMG (IM), SO-PD, SG-PL). Datas no formato militar (`03DEZ/2026`).

## Estilo de escrita

- **Saudações:** "Bom dia,", "Boa tarde,", "Boa Tarde,", "Prezada boa tarde,", "Prezados, boa tarde.", "Boa Tarde Prezados,", "Boa Tarde Comandante,".
- **Tom:** formal administrativo-militar e impessoal nos textos longos; direto e telegráfico nos curtos.
- **Frases típicas:** "Venho por meio deste", "Outrossim", "Participo que…", "solicito", "informo que", "encaminho", "Desde já, obrigado.", "Desde já, agradeço pela atenção e colaboração.", "Conforme contato telefônico", "Chefe conforme solicitado."
- **A superiores:** tratamento pelo cargo — "Boa Tarde Comandante,", "Chefe conforme solicitado.", Vice-Diretor citado como "Vice-Diretor do COpAb".
- **A pares e subordinados:** curtíssimo e direto — "Bom dia, confirmo.", "Boa tarde Pereira, a empresa informou nao recebeu pagamento de OUT/26" (sem acento, tom de cobrança seca).
- **Carta formal a cidadão:** "Atenciosamente,", nome completo (CPF quando for o caso — nunca registrar CPF em memória ou na skill), memória de cálculo em tabela quando houver valores, telefone <seu telefone> na assinatura.
- **Cobrança/confirmação com a AnimaServ:** "Bom dia, confirmo." ou "Boa tarde Pereira, a empresa informou nao recebeu pagamento de OUT/26" — curto, sem rodeios.

## Contatos e quem vai em cópia

- **Pereira** — destinatário mais frequente (finanças/administração interna). Recebe os repasses de relações, faturas e cobranças de pagamento.
- **AnimaServ RH Administrativo (admanimaserv@gmail.com) e AnimaServ Salvador (salvador@animaserv.com.br)** — Emanuela Machado, Coordenadora de RH, agência de estágios. A NF vai por notas@enotasgw.com.br. Portal de avaliação: gea.animaserv.com.br (configure o acesso ao portal do fornecedor com as suas credenciais).
- **tamara nascimento** — colega de TI. Recebe as versões da extensão "SIGAD +" (.zip) e do SISFERIAS (links do GitHub).
- **Kaick - Apoio** — rescisões de estágio (com Eurides e Edilene em Cc).
- **Roma / CMG (IM) Roma** — Vice-Diretor, chefe. Vai em Cc em quiosque e consulta técnica; destinatário direto de "Doc SCAN" ("Chefe conforme solicitado.").
- **Jackson** — metas da SGM. Tratamento: "Boa Tarde Comandante,".
- **Mauricio, Nita, Iracema** — consulta técnica à BAMRJ (com Del Bosco, Roma, Edilene, Eurides, Rachel em Cc).
- **Secretaria.aresrj (Casa do Marinheiro)** — reservas de quiosque/campo (com Mariano, Grasiano, Gerson em Cc).
- **emiliatebalde (Emilia Tebalde)** — diretora da Escola Estadual Araribóia; doação de material e assinatura de recebimento.
- **Quem escreve para ele:** AnimaServ (Emanuela Machado), Emilia Tebalde, Edilene (Seção de Pessoal Civil), Adriana Antunes (1º Ten, ERMRG), Gerson (1º Ten, Casa do Marinheiro), SG Guralski (ERMRG), SO-PD Rogério (TI), Rodrigo Iamim (estagiário), NauticExpo (marketing — ignorar).
- **Quem costuma ir em Cc:** Eurides + Edilene juntas em quase tudo de estagiários/pessoal; "salvador" nos e-mails da AnimaServ; Roma em quiosque e consulta técnica; gustavo.saraiva (1º Ten Saraiva, TI) em assuntos de sistemas e doações.
- **Organizações recorrentes:** COpAb, AnimaServ (franquia Salvador), BAMRJ, ERMRG, Casa do Marinheiro (ARESRJ), Escola Estadual Araribóia, SGM.

## Trabalhos e tarefas recorrentes

- **Gestão de estagiários (dominante):** relação mensal "RELAÇÃO DE ESTÁGIARIOS - ATIVOS" (CNPJ 00394502034120); confirmação de ativos para emissão de NF; rescisões e termos; controle de presença/frequência; avaliação de estágio no Portal Animaserv; acertos de bolsa e auxílio-transporte (GRU); consultas técnicas à BAMRJ/PAPEM.
- **Sistemas de TI:** SISFERIAS (instaladores Windows/Ubuntu e manual no GitHub, repositório freitasnascimentomarinha-debug/SISFERIAS; relações de cadastrados e não cadastrados) e extensão "SIGAD +" (versões enviadas à Tamara em .zip).
- **Administrativo-financeiro:** faturas e NFS-e da AnimaServ via ContaAzul, SISMAT (descadastramento de usuário), CADBEM, inventário, dispensa de licitação, metas da SGM.
- **Eventos e logística:** reserva do Quiosque nº 01 e do campo (confraternização de fim de ano), convites, doações de material com assinatura de recebimento.

## Fios de consolidação (como ele trabalha)

- **Relação mensal de estagiários (fio principal):** (1) AnimaServ RH Administrativo (Cc "salvador") pede a confirmação dos ativos do mês para emitir a NF; (2) confirma com "Bom dia, confirmo." (Cc salvador); (3) AnimaServ envia os documentos do mês — Cartão CNPJ, CRF FGTS, Declaração de Isenção, Certidão Conjunta da Receita Federal, SEFAZ Estadual, SEFAZ Municipal e CNDT; (4) repassa tudo a Pereira por encaminhamento, geralmente sem texto próprio; (5) em paralelo, cobrança de pagamento: AnimaServ diz que não identificou o pagamento da NF do mês anterior e repassa a Pereira. O secretário é o elo entre a AnimaServ (Salvador), o Pereira (finanças internas) e os setores de pessoal (Eurides/Edilene em Cc). **Atenção:** há duas notificações idênticas da mesma fatura em sequência (links diferentes do ContaAzul) — conferir antes de pagar ou encaminhar.
- **Metas prioritárias SGM:** o Vice-Diretor pede às OMs subordinadas a indicação de metas; várias unidades respondem no mesmo fio; encaminha o e-mail do Vice-Diretor a Jackson com os anexos do modelo. Consolidar = juntar as respostas das OMs e devolver consolidado. (Os valores consolidados não acompanham esta skill — cada um consolida os seus.)
- **SISFERIAS:** Hugo envia relações de "cadastrados mas não lançaram as férias" e de "não cadastrados"; encaminha e devolve as relações consolidadas e o instalador/manual. Padrão: receber listas, consolidar e redistribuir.
- **Consolidação com o Claude:** o Muse organiza as respostas/planilhas e o Claude (conselheiro imediato) gera a consolidação e a resposta.

## Padrão do Comandante Roma (chefe)

- O secretário é o ponto de concentração: Roma pede às OMs que restituam planilhas/subsídios "para o secretário", com cópia para Roma, prazo curto ("preferencialmente" + data/hora) e **sem alterar a formatação** da planilha (Roma copia e cola para consolidar).
- Roma também encaminha documentos sem texto ou com uma linha: "Sol falar comigo", "SOL consolidar", "O documento está pronto. Vamos lançar no sigad e tramitar."
- Tipos recorrentes: (1) consolidação de planilhas; (2) encaminhamento de documentos; (3) lançar no SIGAD e tramitar OIs; (4) subsídios para apresentações/eventos; (5) pessoal/estagiários.
- Respostas a Roma: curtas e formais ("Chefe boa tarde, CFM SOL TRT DOC.", "Respeitosamente," + assinatura). Ele consolida em documento único.

## Pastas, marcadores e filtros

- **Pastas:** Entrada, Rascunhos, Enviadas, Spam, Lixeira, Arquivo, Confirmação de Leitura, Tarefas Agendadas.
- **Marcadores:** "Importante - Acompanhar" e "Responder". Há botão "Criar etiqueta" na barra lateral.
- **Filtros:** as configurações de filtros do Zimbra ainda não foram inspecionadas — verificar quando pedir para criar um filtro (ex.: pasta por remetente/assunto + exportar em .eml).

## Cobertura do estudo

- Estudo de enviados e recebidos recentes no webmail, lidos via navegador. Nada respondido, encaminhado, excluído ou movido. E-mails não lidos abertos foram remarcados como não lidos.
- Limites: filtros não inspecionados. Aprofundar em passes seguintes quando pedir.
