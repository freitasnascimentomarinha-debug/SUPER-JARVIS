# Cotação Direta — pedir cotação por e-mail a fornecedores

## Regra de segurança (leia primeiro)

**Nunca envie e-mail a fornecedor sem aprovação explícita do usuário.** O fluxo desta skill é: preparar tudo (fornecedores, proposta, comprovante), mostrar ao usuário e só enviar depois que ele aprovar — com o texto exato do e-mail na frente dele.

## Como funciona no sistema

1. **Escolha até 2 fornecedores por item.** Use o fluxo de Fornecedores (por CNAE) e o dossiê de CNPJ para confirmar que o fornecedor está ativo e habilitado a licitar antes de indicá-lo.
2. **Case o item com o fornecedor** por similaridade de texto (≥70%).
3. **Gere a proposta** em Word (modelo com: identificação do órgão, item, quantidade, unidade, prazo de entrega, validade da proposta) e o **comprovante** em Excel (quem recebeu, quando, o quê).
4. **Envie por e-mail** (SMTP do Gmail, com cópia oculta) em lotes de até **45 destinatários**.
5. **Prazo de resposta: 5 dias úteis. Validade da proposta: 60 dias.**

## O que o usuário precisa configurar (fora da skill)

O envio precisa de credencial de e-mail configurada **pelo usuário, no ambiente dele** — a skill não pede, não guarda e não contém nenhuma credencial:

- **Gmail + senha de app:** na conta Google, ative a verificação em duas etapas e gere uma senha de app; use-a como senha SMTP. No aplicativo completo, essas credenciais vão em `st.secrets` (`GMAIL_USER`, `GMAIL_APP_PASSWORD`, `COTACAO_DIRETA_SENHA`).
- Sem credencial configurada, **não há envio** — entregue a proposta pronta (Word) e o comprovante (Excel) e diga ao usuário o que falta configurar.

## O que entregar ao usuário

- A lista de fornecedores escolhidos (com CNPJ, contato e situação no SICAF).
- A proposta em Word, pronta para enviar.
- O comprovante em Excel.
- O texto exato do e-mail que será enviado, para aprovação.
- Depois do envio (só com aprovação): a confirmação de envio e o prazo de resposta (5 dias úteis).

## Se o usuário não tiver e-mail configurado

Entregue a proposta e o comprovante prontos e explique: "Para enviar, configure uma senha de app do Gmail no seu ambiente; sem ela, eu deixo tudo pronto mas não envio." Não improvise outro meio de envio.
