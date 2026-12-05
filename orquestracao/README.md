# Quadro de tarefas da orquestração

O quadro vivo do trabalho do usuário. Uma linha por tarefa em `board.jsonl`, um membro por papel em `members.json`. Qualquer agente (Muse, Claude, Antigravity) lê e escreve aqui — é o estado compartilhado que faltava.

## Estados

- **Ready** — pronta para fazer (tem dono e, se houver, prazo).
- **In flight** — alguém está fazendo agora.
- **Blocked** — travada esperando alguém ou alguma coisa (a nota diz o quê).
- **Done** — terminada, com o resultado anotado na linha.

## Regras (padrão dos profissionais + chineses)

1. **Maker/checker:** quem executa não aprova o próprio trabalho. Outro membro confere antes de marcar Done.
2. **Timeout:** nenhuma tarefa fica In flight por mais de 30 minutos sem atualizar a linha. Travou, volta para Ready ou Blocked com a nota do que aconteceu.
3. **Idempotente:** a tarefa tem que poder ser repetida sem estragar nada (se der errado no meio, recomeça do zero sem prejuízo).
4. **Uma linha por tarefa:** título curto, dono, estado, resultado e custo. Detalhe fica no arquivo do trabalho, não aqui.
5. **Nada sai em nome do usuário sem ele aprovar:** enviar, publicar, gastar e apagar continuam passando por ele.

## Arquivos

- `board.jsonl` — as tarefas (uma por linha, JSON).
- `members.json` — quem é quem no trio + reserva.
- `README.md` — este arquivo (as regras).
