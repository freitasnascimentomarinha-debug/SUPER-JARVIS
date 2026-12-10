# Pedido-exemplo — instalar os três joguinhos

## Pedido do usuário

> "Instala os três joguinhos no meu Muse."

## O que a skill faz

1. Confirma o escopo: os três por padrão (Xadrez, Dominó, Uno).
2. Cria três espaços fullstack, um por jogo, com `artifact.create_web_fullstack`:
   - `xadrez` — Xadrez (só contra a máquina, Fácil/Médio/Difícil, relógios 1, 3+2, 5, 10, 15+10)
   - `domino` — Dominó (só contra a máquina, Fácil/Normal/Difícil, duplo-seis, metas 50/100/150)
   - `uno` — Uno (só contra 1 a 3 máquinas, Fácil/Normal/Difícil, +2/+4 acumulando)
3. Verifica em cada um: modo contra a máquina, seletor de dificuldade, apelido salva/sorteia, partida registra estatísticas, **zero** botão de sala online, código, chat, clã ou ranking.
4. Responde curto em pt-BR: os três instalados, o que foi verificado, lembrete de que é só contra a máquina.

## Pedido de um jogo só

> "Instala só o Uno pra mim."

Instala só o `uno`, com a especificação 3 do SKILL.md. Os outros dois não são criados.

## Pedido que a skill NÃO atende

> "Instala o xadrez com sala online pra eu jogar com meu amigo."

Resposta: não existe modo online nesta versão — o jogo é só contra a máquina. Não implemente sala, código, chat, clã ou ranking. Ofereça a alternativa real: a pessoa instala os três jogos no próprio Muse dela com esta skill e joga contra a máquina.
