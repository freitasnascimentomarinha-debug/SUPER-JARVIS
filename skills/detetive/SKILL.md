---
name: detetive
description: Investigação séria e profissional de um tema — pesquisa em várias fontes, verificação na fonte primária, ranking com evidências e relatório honesto. Use quando usuário pedir para pesquisar ou investigar algo a fundo, descobrir alternativas, ou quando uma resposta exige checagem antes de afirmar qualquer coisa.
---

# Detetive — investigação séria e profissional

## Quando usar
- o usuário pede para pesquisar, investigar ou descobrir algo ("pesquisa mesmo, seriamente, profissionalmente").
- A resposta depende de fatos que mudam rápido (preços, modelos, repositórios, ferramentas).
- É preciso comparar alternativas antes de recomendar qualquer coisa.

## Regras de ouro
1. **Veredicto primeiro:** abra o relatório com a conclusão em uma frase, depois o detalhe.
2. **Nunca apresente como testado o que só foi lido:** qualidade de segunda mão é "segundo X", não fato.
3. **Verifique na fonte primária:** README do repositório, documentação oficial, página de preços — não em resumos de terceiros.
4. **Grátis primeiro:** só considere opção paga se o usuário pedir ou autorizar. Nunca crie conta, instale nada, nem gaste dinheiro sem ele pedir.
5. **Diga o que NÃO conseguiu verificar:** lista explícita de lacunas, sem esconder.
6. **Termine com o próximo passo concreto:** o teste mais barato e decisivo, em ordem.

## Método (a investigação)
1. **Defina a pergunta e o alvo a bater** — o que precisa ser verdade para a resposta servir? (ex.: "voz com emoção igual ao ElevenLabs v4, em pt-BR, grátis").
2. **Procure em várias fontes, não em uma só:**
   - Find a Skill / skills.sh (`npx skills find`, `muse.skill_search`) — existe skill para isso?
   - GitHub e Hugging Face — repositórios, estrelas, licença, última atividade.
   - Reddit — relatos de usuários reais (abrir os tópicos, não só o resumo).
   - X / Twitter antigo — o que o pessoal está falando (via navegador; `social.search` NÃO cobre X).
   - Telegram / comunidade chinesa — só o que vaza para a web pública; o grupo é fechado, não invente acesso.
   - Busca na web — preços, documentação, comparações.
3. **Compare com critérios fixos** (definidos antes de olhar os resultados): o recurso principal, pt-BR, licença/custo, hardware necessário, como rodar, evidência de qualidade.
4. **Monte o ranking** (top 3–5) com links exatos + uma lista de "evitar" (pago, sem o recurso, sem pt-BR, abandonado) com o motivo de cada exclusão.
5. **Registre o relatório** em `~/workspace/<tema>-research.md` e resuma para o usuário em áudio, em pt-BR, com o veredicto primeiro.
6. **Proponha o teste decisivo** — o teste mais barato que resolve a dúvida (ex.: colar a fala exata no playground grátis e ouvir).

## Armadilhas comuns (aprendidas na prática)
- O modelo mais barato pode não ter o recurso principal (ex.: Turbo lê as etiquetas de emoção em voz alta em vez de atuar — verificado 2026-12-04).
- "Suporta português" no README pode significar só a API paga; o peso aberto pode não incluir pt-BR (ex.: CosyVoice).
- Preço por caractere ≠ preço por minuto: converter sempre para a unidade que o usuário vai usar.
- Créditos do plano pago: o valor mostrado na geração pode não ser o desconto esperado — confirmar o gasto real (ex.: Turbo marcou 126 créditos, igual ao v4).
- `social.search` cobre Instagram, Threads e Facebook APENAS — nunca X, Reddit, Telegram ou TikTok.

## Formato do relatório
- Veredicto em uma frase.
- Shortlist ranqueado com links.
- Lista de evitar com motivos.
- O que não foi verificado.
- Próximo passo sugerido (aguardando decisão do usuário).
