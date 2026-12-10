---
name: jogos-de-mesa
description: "Instala os três jogos de mesa — Xadrez, Dominó e Uno — como espaços de trabalho (apps fullstack) no Muse do usuário, sempre no modo só-contra-a-máquina: sem salas online, sem códigos de sala/mesa, sem chat, sem clãs e sem rankings de jogadores. Use quando o usuário pedir para instalar os três joguinhos (ou um deles) no Muse dele, ou quando ele copiar um repositório que traga esta skill e pedir para instalar os jogos."
metadata:
  origin: jogos Xadrez, Dominó e Uno criados no Muse em 09-10/12/2026 e reformulados para só-contra-a-máquina em 10/12/2026
  version: 1.1
---

# Jogos de Mesa — Xadrez, Dominó e Uno (só contra a máquina)

> **v1.1 — criada em 10/12/2026; sons adicionados em 10/12/2026. Cópia-mãe no Muse (`~/workspace/custom-skills/jogos-de-mesa/`).**
>
> **REGRA DE OURO — SÓ CONTRA A MÁQUINA:** os três jogos são **exclusivamente** jogador contra a máquina. **Nunca** adicione: salas online, procurar jogador/matchmaking, código de sala/mesa, lista de salas/mesas abertas, chat dentro da partida, modo dois jogadores no mesmo aparelho, espectadores, clãs (criar/entrar/sair, placar de clã, exibição de clã) ou rankings de jogadores (Geral, Semanal, Diário/Hoje). Essas funções existiram nas primeiras versões e foram **removidas por decisão expressa** porque não há como jogar com outros jogadores: o app fullstack não tem link público e não há mecanismo verificado de compartilhar o espaço com outra pessoa. Estatísticas são **só contra a máquina**. Se o usuário pedir qualquer função multiplayer, explique que ela não existe nesta versão e não a implemente.
>
> **Sanitização:** esta skill não contém nenhuma referência a instituições, trabalho, dados pessoais, nomes de pessoas, nem credenciais. Os apelidos náuticos são gíria genérica (ex.: Cabo Velho, Contra Mestre) e não identificam nenhuma instituição ou pessoa.

## Quando usar (e quando NÃO usar)

**Use quando:**
- O usuário pedir para instalar os três joguinhos (Xadrez, Dominó e Uno) no Muse dele — por padrão, instale os três.
- O usuário pedir só um deles — instale só o pedido, com a especificação daquele jogo abaixo.
- O usuário copiar um repositório que traga esta skill e pedir para instalar os jogos — o fluxo é o mesmo.

**NÃO use quando:**
- O pedido for outro jogo (pôquer, damas, truco, etc.) — esta skill cobre só Xadrez, Dominó e Uno.
- O usuário pedir modo online, jogar com amigo, clã ou ranking — explique que não existe nesta versão e **não** implemente (ver Regra de Ouro).
- O usuário pedir só uma página estática dos jogos — os jogos precisam de estado salvo (partidas, estatísticas), então são sempre fullstack; página estática não salva nada.

## O que a skill instala

Três espaços de trabalho (apps fullstack, cada um com seu próprio banco de dados — partidas e estatísticas persistem entre reinícios e atualizações):

| Jogo | Slug do espaço | Nome |
|---|---|---|
| Xadrez | `xadrez` | Xadrez |
| Dominó | `domino` | Dominó |
| Uno | `uno` | Uno |

Cada espaço é criado com `artifact.create_web_fullstack`, com o `verbatim_request` da especificação do jogo abaixo. **Nunca** crie os jogos como página estática e **nunca** reconstrua por cima de um espaço existente com um segundo create — mudança em jogo já instalado vai por `artifact.edit`.

## Workflow de instalação

1. **Confirme o escopo:** os três por padrão; se o usuário pediu só um, instale só ele. Não pergunte o óbvio — "instalar os três joguinhos" significa os três.
2. **Crie um espaço por jogo**, na ordem Xadrez → Dominó → Uno, passando a especificação completa daquele jogo como `verbatim_request` (copie a seção correspondente, sem cortar detalhes).
3. **Verifique cada jogo após o build:** abra o espaço e confira — (a) o jogo abre no modo contra a máquina; (b) o seletor de dificuldade existe e funciona; (c) o apelido pode ser salvo e sorteado; (d) uma partida contra a máquina registra estatísticas; (e) **nenhum** botão de sala online, código, chat, clã ou ranking aparece em lugar nenhum. Se qualquer item (e) aparecer, é defeito: mande corrigir com `artifact.edit` antes de entregar.
4. **Entregue** os três espaços com os cards e um resumo curto do que foi verificado em cada um.

## Regras comuns aos três jogos

### Tempo da máquina pensando (vale para os três)

- A máquina leva um tempo **aleatório de 5 a 15 segundos** por jogada/turno.
- Esse tempo **consome o tempo da própria máquina**: no xadrez o relógio dela corre enquanto pensa e ela pode perder por tempo pensando; no dominó e no Uno o temporizador de turno corre durante o pensamento dela e, se expirar, vale a jogada automática como para qualquer jogador.
- **Nunca** anuncie quantos segundos ela vai levar (nada de legenda amarela com o tempo de espera). A mesa só mostra de quem é a vez.

### Apelido fixo salvo (vale para os três)

- A pessoa pode escolher e salvar o próprio apelido.
- Se não escolher, o sistema sorteia um apelido fixo de tema náutico, **salva no aparelho** e reutiliza o mesmo nas próximas visitas, para as estatísticas e o histórico pertencerem sempre à mesma pessoa.
- O apelido sorteado pode ter sufixo numérico (multiplica as opções e deixa o nome praticamente único).
- Apelido formado **só por números é recusado/substituído** (confunde mesa, placar, cartas ou relógio).
- Os 15 apelidos de gíria abaixo valem para os três jogos (capitalização padronizada): **Faca Cega, Bola 7, Escamado, Gente Boa, Cabo Velho, Safinho, Imediato, Contra Mestre, Chaleira, Paisano, Subão, Detalhista, Barbudo, Na Voga, OSP**. "Bola 7" vale porque foi pedido expressamente e tem letras — não é apelido só de dígitos.

### Estatísticas (vale para os três)

- **Só contra a máquina.** O cartão "Você contra a Máquina" mostra partidas, vitórias, derrotas (e empates, no xadrez), aproveitamento e o detalhamento por nível de dificuldade.
- O número de partidas jogadas aparece nas estatísticas.
- **Não existe ranking de jogadores nem placar de clã.** A máquina não entra em ranking nenhum.
- O histórico registra as partidas contra a máquina.

### Sons (vale para os três)

- Efeitos sonoros **sintetizados com Web Audio API** no próprio jogo — nenhum arquivo de áudio externo.
- O som é "dispare e esqueça": nunca trava nem atrasa a jogada; só começa depois do primeiro toque/clique, como os navegadores exigem.
- Botão de ligar/desligar o som visível no saguão e na tela da partida, com o estado salvo no aparelho (**ligado por padrão**).
- Os sons valem para as jogadas da pessoa e das máquinas. Cada jogo tem sua lista de sons na própria especificação abaixo.

### Idioma e persistência

- Interface em **pt-BR**.
- Cada jogo salva seus dados no próprio banco de dados do espaço; nada se perde ao recarregar, reiniciar ou atualizar.
- **Sem link público:** app fullstack não tem link público. Não prometa compartilhar o jogo por link.

---

## Especificação 1 — Xadrez

**Modo único:** jogar contra a máquina, em três níveis — **Fácil, Médio, Difícil**.

### Tabuleiro e interação

- Peças animadas com deslizamento, por toque ou arrastar.
- Destaques de lance legal, xeque e último lance.
- Registro de lances numa faixa compacta e discreta no topo da tela da partida.

### Relógios

- Opções: **1 minuto, 3+2, 5, 10 e 15+10** (o `+N` é incremento por lance).
- O relógio mostra décimos perto do fim; há vitória por tempo.
- O tempo da máquina pensando (5–15 s aleatórios) desconta do relógio dela — ela pode perder por tempo enquanto pensa. Em modos sem relógio, vale só o atraso aleatório.

### Regras completas

Roque, en passant, promoção com escolha de peça, xeque-mate, afogamento, repetição, regra dos 50 lances e material insuficiente.

### Ações da partida

Desistir, oferta de empate, desfazer, virar o tabuleiro, revanche e histórico de partidas.

### Sons

- Peça movida: clique de madeira suave.
- Captura: batida mais grave.
- Xeque: alerta de dois bipes.
- Xeque-mate com vitória: fanfarra.
- Xeque-mate com derrota: tom grave descendente.
- Empate/afogamento: dois tons neutros.
- Tentativa de lance ilegal: zumbido curto.
- Jogada da máquina: tique sutil.
- Início da partida e revanche: sino breve.

### Apelido

- Seção **"Seu apelido"** no topo da aba Jogar, com botões **Salvar** e **Sortear outro**.
- O apelido persiste na chave de armazenamento local `xadrez-name`.
- Apelido sorteado: base náutica + número de 2 a 999.
- O nome é opcional em todo lugar; sem nome digitado, vale o apelido sorteado e salvo.

### Estatísticas e histórico (só contra a máquina)

- Aba de estatísticas: partidas, vitórias, empates, derrotas, aproveitamento, sequência (streak), últimas cinco (forma recente) e detalhamento por modo.
- Cartão **"Contra a máquina"**: total e por nível (Fácil/Médio/Difícil) de partidas, vitórias, empates, derrotas e aproveitamento.
- Histórico de partidas contra a máquina, com o nível registrado (partidas antigas sem nível salvo aparecem com nota explicativa "sem nível registrado").
- **Sem ranking de jogadores e sem clã.**

---

## Especificação 2 — Dominó

**Modo único:** jogar contra a máquina, em três níveis — **Fácil, Normal, Difícil**.

- **Fácil:** joga qualquer pedra que encaixe.
- **Normal:** joga a pedra mais pesada.
- **Difícil:** considera as pontas e a própria mão.

### Visual e mesa

- Dominó duplo-seis brasileiro, com feltro verde, moldura de madeira, pedras de marfim com pontos, pino de latão e detalhes dourados.
- Mesa **centralizada**. As pedras formam uma serpente contínua em L: a fileira chega à borda, uma pedra desce na vertical fazendo a curva e a fileira volta em zigue-zague, sempre conectada — nunca uma fileira inferior desconectada.
- Indicação de vez: **"🎯 Vez da Máquina"** ou **"🎯 Vez de fulano"**, com destaque no placar de quem é a vez. Sem legenda anunciando quantos segundos a máquina vai levar.

### Regras

- Sete pedras por jogador; compra no monte; passe quando travado; rodada travada decidida pela contagem (vence quem tem menos pontos na mão); vencedor da rodada soma os pontos das mãos dos oponentes.
- Metas de partida: **50, 100 ou 150 pontos**.

### Sem dicas, compra sempre liberada

- **Sem dicas:** as pedras da mão não brilham nem indicam qual encaixa. Tocar só seleciona; o jogador escolhe em qual ponta jogar; jogada inválida só é recusada **após** a tentativa.
- **"Comprar pedra" fica disponível durante todo o turno do jogador, mesmo com pedra jogável na mão** (especificamente "para atrapalhar" o adversário). Passar só é permitido quando nenhuma pedra encaixa e o monte está vazio.

### Temporizador de turno

- Opção de **20 segundos ou 1 minuto**, escolhida no saguão e salva por modo; vale para todo mundo, inclusive para a máquina.
- O tempo da máquina pensando (5–15 s aleatórios) consome o tempo dela; se o tempo expirar, vale a jogada automática, como para qualquer jogador.

### Registro da partida

- Registro (log) num **cartão preto no rodapé** (não no topo). Narra cada lance em detalhe: compras com contagens de mão/monte, pedra jogada, ponta, número encaixado, pontas abertas, motivo do passe e pontos da mão.
- Jogada automática por tempo vira um resumo em vermelho dizendo tudo o que o sistema fez (compras, pedra/ponta, abertura da mesa ou passe).

### Sons

- Pedra jogada (pessoa ou máquina): estalido "clack" de dominó.
- Compra no monte: clique suave.
- Passe: tom baixo e abafado.
- Rodada vencida: sino.
- Partida vencida: fanfarra.
- Partida perdida: tom descendente.
- Jogada automática por tempo esgotado: alerta distinto.
- Mudança de vez: tique sutil.

### Apelido

- O jogo abre com o apelido fixo já no campo, com **"Salvar apelido"** e **"Sortear outro apelido"**. Persiste após recarregar.
- Mesmas regras de apelido da seção comum (base náutica + sufixo numérico, 15 apelidos de gíria, sem apelido só de dígitos).

### Estatísticas e histórico (só contra a máquina)

- Cartão **"Você contra a Máquina"**: partidas, vitórias, derrotas e aproveitamento **por nível** (partidas antigas contam como Normal).
- Número de partidas jogadas exibido.
- Histórico de partidas contra a máquina.
- **Sem ranking de jogadores e sem clã.**

---

## Especificação 3 — Uno

**Modo único:** jogar contra **1 a 3 máquinas**, em três níveis — **Fácil, Normal, Difícil** (cada nível joga de um jeito diferente).

### Visual e mesa

- Mesa de feltro verde, quatro cores clássicas, 2 a 4 jogadores no total (você + 1 a 3 máquinas).
- Mesa, monte de compra e carta do topo **centralizados** no meio da tela.
- Indicação de vez: **"Vez de Máquina — aguardando a jogada dela…"**. Sem legenda amarela anunciando quantos segundos ela vai levar.

### Regras da casa

- **Sem dica** de qual carta jogar; carta inválida só é recusada **após** a tentativa.
- **Comprar é sempre permitido** no turno do jogador.
- **+2/+4 acumulam** (stack) para atrapalhar os adversários.

### Temporizador de turno

- Opção de **20 segundos ou 1 minuto**, no saguão; vale para todo mundo, inclusive para a máquina.
- O tempo da máquina pensando (5–15 s aleatórios) consome o tempo dela; se expirar, vale a jogada automática, como para qualquer jogador.

### Registro da partida

- Registro (log) num **cartão preto no rodapé com borda dourada**, mostrando os últimos cinco lances. Narra cada lance: quem jogou qual carta sobre qual carta da mesa, quantas cartas restam, quem comprou uma carta ou acumulou +2/+4, quem foi pulado, inversão de sentido, cor escolhida no coringa e de quem é a próxima vez.
- Jogadas automáticas usam a mesma narração; a narração de timeout é em vermelho/negrito.

### Mão grande encolhe

- As cartas da mão encolhem conforme a quantidade, para nunca cobrir os botões de cor do coringa, o temporizador nem os segundos. Largura por quantidade (`handCardWidth`): até 7 cartas → 52 px; até 10 → 46 px; até 13 → 40 px; até 17 → 36 px; até 22 → 32 px; acima de 22 → 28 px. Com 15 cartas a mão cabe em duas fileiras, não três.
- Monte de compra e carta do topo fixos em 62 px.

### Sons

- Carta jogada: estalo/assobio rápido.
- Compra de carta: clique.
- +2/+4: tom ascendente.
- Pular vez: assobio.
- Inverter sentido: dois tons.
- Coringa com escolha de cor: sino.
- "UNO!" quando alguém fica com uma carta: alerta.
- Vitória: fanfarra.
- Derrota: tom descendente.
- Mudança de vez: tique sutil.
- Vale para todos os modos, porque todos usam o mesmo componente de mão (`HandRow`).

### Apelido

- **"Seu apelido na mesa"**, com **"Salvar apelido"** e **"🎲 Sortear outro apelido"**.
- O apelido persiste na chave de armazenamento local `uno-name`.
- Apelido sorteado: 27 bases náuticas combinadas com sufixo de 2 a 99 em cerca de metade dos sorteios, respeitando o limite de 30 caracteres.
- Jogadores sem nome digitado recebem apelidos sorteados únicos na mesa, em vez de travar a partida.
- Mesmas regras de apelido da seção comum (15 apelidos de gíria, sem apelido só de dígitos).

### Estatísticas e histórico (só contra a máquina)

- Cartão **"Você contra a Máquina"** no saguão e nas estatísticas: partidas, vitórias, derrotas, aproveitamento e detalhamento por nível. Estatísticas pessoais mostram pontos e "Partidas jogadas". **Não existe ranking de jogadores** (Geral/Semana/Hoje) — não inclua nenhuma tabela de ranking.
- Histórico de partidas contra a máquina.
- **Sem clã e sem ranking de jogadores.**

---

## Verificar antes de entregar

1. Rode o validador na pasta da skill: `python3 ~/workspace/custom-skills/skill-creator/scripts/quick_validate.py ~/workspace/custom-skills/jogos-de-mesa` — tem que dar **"Skill is valid!"**.
2. Grep de segurança: `grep -ri "zimbra\|bono\|freitas\|@marinha\|gmail\|senha\|token\|secret" ~/workspace/custom-skills/jogos-de-mesa/ | grep -v "Grep de segurança"` tem que voltar vazio (o `grep -v` exclui a própria linha desta checagem).
3. Depois de instalar os três jogos num Muse, confira em cada um: modo só-contra-a-máquina presente; seletor de dificuldade presente; apelido salva e sorteia; uma partida contra a máquina registra estatísticas; **zero** botão de sala online, código, chat, clã ou ranking visível.

## O que NUNCA fazer

- **Nunca adicionar modo online, sala, código, chat, clã ou ranking** — nem "só o botão", nem "só para testar". A remoção foi decisão expressa.
- **Nunca prometer link público do jogo** — app fullstack não tem link público; quem precisa ver as mudanças dos outros não usa compartilhamento.
- **Nunca prometer que o amigo abre o jogo do usuário** — não há mecanismo verificado para isso. O caminho de "compartilhar" é esta skill no repositório: a pessoa instala os três jogos no **próprio** Muse dela (cópia separada, para jogar contra a máquina).
- **Nunca reconstruir por cima de um jogo já instalado** com um segundo create — mudança vai por `artifact.edit`.
- **Nunca instalar esta skill no Hermes** — jogos não vão para o Hermes (regra da casa: zero skills de imagem/jogo no Hermes).
- **Nunca publicar nada em repositório sem a decisão de quem pediu** — esta skill só entrega os arquivos; publicar no SUPER-JARVIS é decisão do Marcus.

## Erros comuns

- **Confundir "compartilhar o jogo" com "jogar junto".** Não são a mesma coisa: jogar junto precisaria de espaço compartilhado com estado comum, que não existe; compartilhar o jogo é entregar os três jogos (via esta skill) para a pessoa instalar no Muse dela e jogar contra a máquina. Correção: explique a diferença antes de prometer qualquer coisa.
- **Deixar o ranking "porque é só visual".** Ranking sem outros jogadores é função morta que confunde. Correção: remova qualquer ranking de jogadores; estatísticas pessoais bastam.
- **Esquecer o temporizador da máquina.** O tempo dela pensando tem que consumir o tempo dela — se a máquina pensar "de graça", o jogo fica injusto. Correção: o relógio/temporizador corre durante o pensamento dela nos três jogos.
- **Anunciar quantos segundos a máquina vai levar.** Foi removido de propósito. Correção: mostre só de quem é a vez.
- **Apelido só de dígitos.** Confunde mesa, placar, cartas e relógio. Correção: recuse e sorteie outro; "Bola 7" vale porque tem letras.

## Fechamento (resposta ao usuário)

Ao terminar a instalação, responda em pt-BR, curto, com: os três jogos instalados (ou só o pedido), o que foi verificado em cada um e o lembrete de que é só contra a máquina — sem online, sem clã, sem ranking. Nunca recapitule as especificações.

## Decisões registradas

1. **10/12/2026 — Só contra a máquina.** As primeiras versões tinham salas online, matchmaking, códigos, chat, clãs e rankings. Verificação real mostrou que não há botão de compartilhar para apps fullstack, que o link público só vale para página estática e que o `connection.share` da documentação não é uma ferramenta disponível. O Marcus decidiu reformular os três jogos para só-contra-a-máquina e criar esta skill como o caminho de "compartilhar": a pessoa instala os jogos no próprio Muse dela.
2. **10/12/2026 — Tempo da máquina consome o tempo dela.** Correção do Marcus: "O tempo da máquina pensando come o tempo dela sim em todos os jogos. Mas o tempo dela pensar várias de 5 a 15 s é randômico". Vale para xadrez, dominó e Uno.
3. **10/12/2026 — Apelido fixo salvo.** Sem apelido digitado, o sistema sorteia um apelido náutico fixo, salva no aparelho e reutiliza nas visitas seguintes, para estatísticas e histórico pertencerem à mesma pessoa. Sufixo numérico permitido; só-dígitos recusado.
4. **10/12/2026 — 15 apelidos de gíria.** Adicionados aos três jogos a pedido do Marcus: Faca Cega, Bola 7, Escamado, Gente Boa, Cabo Velho, Safinho, Imediato, Contra Mestre, Chaleira, Paisano, Subão, Detalhista, Barbudo, Na Voga, OSP.
5. **10/12/2026 — Sons nos três jogos.** A pedido do Marcus: efeitos sonoros sintetizados com Web Audio API em Xadrez, Dominó e Uno (peça/carta jogada, compra, fim de rodada, vitória/derrota), com botão de ligar/desligar salvo e ligado por padrão. Versão da skill: 1.1.

## Padrão mínimo de documento (obrigatório)

Esta skill não produz documento nem planilha `.xlsx` — ela instala espaços de trabalho. Se uma versão futura produzir documento ou planilha, valem as regras da casa: título, caixa padronizada, fórmulas de `.xlsx` com vírgula (nunca `;`, que dá Erro:508), totais conferidos por recálculo no LibreOffice antes de entregar. Gerar ≠ entregar; conferir ≠ opcional.
