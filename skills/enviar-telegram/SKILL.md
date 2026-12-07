---
name: "enviar-telegram"
description: "Envia mensagens e documentos (PDF, xlsx, docx) pelo bot do usuário no Telegram, via Zapier; decide na hora se vai texto, arquivo ou os dois."
---

# Enviar pelo Telegram (bot via Zapier)

Use quando o usuário pedir para enviar, compartilhar ou postar algo no Telegram, inclusive em tarefa agendada. Por enquanto o envio é só pelo Telegram.

## Decidir o que enviar
Não há mensagem padrão nem assinatura automática. Escreva a mensagem a partir do que o usuário disse: curta, direta, em português do Brasil, sem inventar números nem dados. Só assine ou use cabeçalho se ele pedir.

Decida com base no pedido:
- O arquivo criado é o que ele quer entregar ("manda o relatório", "compartilha isso") → envie o arquivo com uma legenda curta (ou mensagem + arquivo).
- O pedido é só um aviso, lembrete ou resumo → envie só texto, mesmo que exista arquivo na sessão.
- Ficou em dúvida se o arquivo deve ir → pergunte em uma linha antes de enviar (cada envio custa tarefas do Zapier e não dá para desfazer).
- Em tarefa agendada, siga o que a tarefa descreve; se não estiver claro, envie só texto e diga isso no resultado.

## Destinos conhecidos
- Chat privado do usuário: `chat_id` padrão (configurado pelo usuário; **nunca registre o número em arquivos nem na memória** — pergunte quando não souber).
- Grupos: antes de postar num grupo, confirme com o usuário (todos os membros veem e podem encaminhar), exceto em tarefa agendada que já nomeie o grupo.
- Se surgirem outros chats, liste com `inspect_zapier_actions` (selected_api `TelegramCLIAPI`, tool_name `telegram_send_message`, enum_property `chat_id`).

## 1. Mensagem de texto
Chame `execute_zapier_write_action`:
- selected_api: `TelegramCLIAPI`
- action: `send_message`, tool_name: `telegram_send_message`
- params: `chat_id`, `format: "html"`, `text`

Use sempre `format: html` (o Markdown do Telegram quebra com `!`, `.` e `-`). Negrito `<b>`, itálico `<i>`. Escape `&`, `<` e `>` no conteúdo (`&amp;` `&lt;` `&gt;`). Limite de 4096 caracteres. Botões com link: `button_1_label` e `button_1_url`.

## 2. Documento (PDF etc.)
A ação nativa do Zapier não envia documento. Use a ação de código:
- selected_api: `TelegramCLIAPI`
- action: `code_action_telegramcliapi__send_document`, tool_name: `telegram_send_document`
- params: `bot_token`, `chat_id`, `filename`, `caption` (opcional, HTML, até 1024 caracteres), `parse_mode: "HTML"`, `file_base64`

Se a mensagem passar de 1024 caracteres, envie-a como texto (item 1) e mande o arquivo com legenda curta.

Gere o `file_base64` com `base64 -w0 arquivo` (tamanho máximo do Telegram: 50 MB). Resposta de sucesso: `ok: true`, `http_status: 200`, `message_id`.

Se a ação não existir mais, recrie com `write_code_action` (selected_api `TelegramCLIAPI`, code_action_name `send_document`), pedindo: sendDocument da Bot API, entradas bot_token/chat_id/filename/caption/parse_mode/file_base64/document_url, multipart com FormData e Blob, try/catch sem lançar exceção, retorno com ok/http_status/message_id/file_name/error e nunca devolver nem registrar o token. Nunca coloque o token no texto dos requisitos.

## Token do bot
- O token só é necessário para enviar documento (texto não precisa).
- O usuário fornece o token quando for enviar documento. Não grave o token na memória, não o repita na resposta e não o escreva em arquivos.
- Se o envio falhar com 401/404, avise que o token pode ter sido trocado (`/revoke` no BotFather) e peça o novo.

## Depois de enviar
- Informe em uma linha: para onde foi e o `message_id`. Não repita o conteúdo.
- Em caso de erro, mostre o campo `error` e pare; não tente em laço.
- Custo: cada chamada ao Zapier consome 2 tarefas do plano gratuito (100/mês). Texto + arquivo = duas chamadas.

## Tarefas agendadas
Cada disparo começa sem memória da conversa: a tarefa deve conter o pedido completo, o destino e, se for o caso, o que fazer com arquivo. Use `create_trigger` quando o usuário pedir envio recorrente; confirme com ele o que postar, quando e para onde antes de criar.
