# Formato do brief — template e regras

Arquivo de saída: `<out>/brief-diario-AAAA-MM-DD.md`.

## Template

```markdown
# Brief diário — AAAA-MM-DD

Gerado às 07:00 de AAAA-MM-DD (skill daily-ops-brief v1).

## Precisa da sua ação
- ⚠️ <ação em 1 linha, verbo no imperativo> (máx. 5; se nada, "Nada urgente hoje.")

## Boletim
- Última nota de boletim arquivada: **<arquivo>** — <título da nota>
  - <até 3 tópicos, 1 linha cada>
- (Se não configurado: "Boletim não configurado.")
- (Se não houver nota nova desde ontem: "Sem nota nova arquivada desde o último brief.")

## E-mail
- **<remetente>** — <assunto> (máx. 5; só não lidos / últimas 24h)
- (Se não coletado: "E-mail não coletado nesta rodada (ver seção Fontes).")

## Hoje — compromissos
- <hora> — <título> (<local, se houver>)
- (Se nenhum: "Nenhum compromisso hoje.")

## Notas recentes
- <caminho da nota> — <título/primeira linha> (máx. 5, últimas 24h)

## Pendências em aberto
- [<Rótulo>] <pendência>
- [<Rótulo>] DD/MM: <evento próximo>

## Fontes
- Boletim (via notas de estudo no cofre): OK | FALHOU: <motivo> | NAO COLETADO
- E-mail (Gmail): OK | FALHOU: <motivo> | NAO COLETADO
- Calendário (Google Agenda): OK | FALHOU: <motivo> | NAO COLETADO
- Notas recentes (só leitura): OK | FALHOU: <motivo>
- Pendências (<Rótulo>): OK | FALHOU: <motivo>
```

## Regras do formato

- **Tamanho:** no máximo ~40 linhas. O usuário lê o brief em áudio pelo
  agente principal; brief longo vira ruído.
- **Ordem fixa:** `Precisa da sua ação` sempre logo após o cabeçalho — é a
  primeira coisa que ele vê.
- **Ação = verbo no imperativo + objeto + (prazo, se houver):** "Enviar o
  relatório ao gerente", "Confirmar a reunião de amanhã", "Pagar a conta
  de luz".
- **Sem invenção:** cada linha precisa vir de uma fonte listada em `Fontes`.
  Sem fonte = sem linha. Dúvida = "sem informação" ou fora do brief.
- **Sem dados privados:** nunca senha, chave, token, dado de login, endereço
  completo, valor integral de documento interno, nem corpo de e-mail. Só
  remetente + assunto, título + 1 linha.
- **Datas no padrão local** (DD/MM/AAAA no Brasil) e horas na hora local.
- **Se uma fonte falhar:** a seção dela diz que não foi coletada e o motivo
  curto vai para `Fontes`. O brief sai parcial — nunca vazio por causa de
  uma fonte.
- **Se todas as fontes falharem:** brief mínimo com o cabeçalho, "Sem dados
  hoje — fontes indisponíveis" e a seção `Fontes` com os motivos, para o
  agente principal saber que a rodada rodou.
