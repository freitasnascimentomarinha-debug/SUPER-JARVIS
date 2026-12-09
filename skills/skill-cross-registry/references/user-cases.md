# Casos do usuário — lista para detecção de lacunas

Cada caso tem palavras-chave (o `inventory.py` testa contra os nomes das
skills) e um status que muda a cada rodada: a lista aqui é o ponto de
partida, não um veredito permanente. Quando um caso mudar de status,
atualize este arquivo (e o `references/user-cases.json`, que é o que o
script lê) com a data e a skill que o cobriu.

Legenda: **coberto** = existe skill que resolve o trabalho de ponta a
ponta; **parcial** = existe skill genérica, falta o fluxo específico do
usuário; **lacuna** = nenhuma skill cobre.

## Como escrever os seus casos

1. Liste os trabalhos que você faz repetidamente e que uma skill poderia
   cobrir (ex.: ler um boletim oficial todo dia, gerenciar uma escala,
   atualizar uma planilha de finanças, preparar material de estudo).
2. Para cada caso, escolha 1–4 palavras-chave que apareceriam no nome de
   uma skill que cobrisse aquele trabalho (ex.: `boletim`, `escala`,
   `financas`). O script testa as palavras-chave contra os nomes das
   skills, em minúsculo.
3. Agrupe os casos por área (ex.: Trabalho, Casa, Comunidade, Família,
   Finanças) — a área vira uma coluna do relatório.
4. Escreva os casos no `references/user-cases.json` (é o arquivo que o
   script lê). Este `.md` é a documentação humana da mesma lista.

## Exemplos (substitua pelos seus casos reais)

| Área | Caso | Palavras-chave | Status inicial |
|---|---|---|---|
| Trabalho | Leitura e estudo do boletim oficial | boletim, estudo-boletim | a verificar |
| Trabalho | E-mail de trabalho | email-trabalho | a verificar |
| Trabalho | Minutas e documentos oficiais | minuta | a verificar |
| Trabalho | Consolidar metas e recursos por unidade | consolidarmetas | a verificar |
| Trabalho | Gestão de estagiários | estagio, estagiario | a verificar |
| Trabalho | Escala de plantão e fainas | escala, plantao, faina | a verificar |
| Casa | Manutenção e laudos do condomínio | condominio, sindico, vazamento, laudo | a verificar |
| Casa | Comunicação e cobrança com moradores | morador, assembleia | a verificar |
| Casa | Atas e registros do condomínio | ata-condominio | a verificar |
| Comunidade | Material de estudo (EBD/aulas) | ebd, aula | a verificar |
| Comunidade | Vídeo narrado para estudo | video-ebd, video-estudo | a verificar |
| Comunidade | Identidade visual da comunidade | identidade-visual | a verificar |
| Comunidade | Boletins da comunidade | boletim | a verificar |
| Comunidade | Cultos e eventos | culto, batismo, evento | a verificar |
| Família | Finanças da família (planilha, dívidas, reserva) | financa, financas | a verificar |
| Família | Cartões de aniversário | aniversario, cartao-aniversario | a verificar |
| Família | Vídeo de apresentação para a família | video-familia | parcial (skills genéricas de vídeo existem) |

## Como propor uma lacuna à fábrica de skills

Para cada lacuna confirmada na rodada, o relatório traz: o caso, em qual
modelo ela dói mais (quem executa aquele trabalho), o que já existe de
parecido (para reaproveitar) e uma frase de proposta ("skill que ...").
A fábrica decide; o Cross-Registry não cria a skill.
