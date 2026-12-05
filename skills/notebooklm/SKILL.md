# NotebookLM (Gemini Notebook) — skill

Uso do NotebookLM pelo navegador, para gerar resumos, áudios, vídeos, mapas mentais e infográficos a partir das fontes do usuário. Método testado e aprovado em 2026-12-05.

## Regras de ouro

- **Nunca há conector nem app de computador.** O Google não faz aplicativo de NotebookLM para Windows, Mac ou Linux. O acesso é só pelo site (https://notebook.google.com/ — o endereço antigo notebooklm.google.com redireciona para lá) e pelos apps de celular (Android/iOS, mais limitados: sem criar nota, sem mapa mental, sem tabela).
- **Sempre pelo navegador**, com a conta Google do usuário (a conta que ele indicar). O login costuma funcionar sem 2FA adicional.
- **Nunca criar, excluir ou alterar notebook ou fonte sem o usuário pedir.** Geração de conteúdo no Studio (infográfico, áudio, vídeo, mapa mental) só quando ele pedir, dentro do notebook que ele indicar.
- **Verificar o resultado visualmente** antes de entregar (abrir o arquivo baixado e conferir texto, números e gráficos). Num teste, as fatias de um gráfico de rosca gerado somavam **103%** em vez de 100%. **Sempre conferir se os números somam 100%** e avisar o usuário quando houver erro.

## Como gerar um infográfico (receita testada 2026-12-05)

1. Abrir o notebook pedido.
2. No painel **Studio** (à direita), clicar em **"Infográfico"**.
3. No diálogo "Personalizar infográfico", manter os padrões: idioma **português (Brasil)**, orientação **Paisagem**, **"Seleção automática"** de fontes, estilo **Padrão**.
4. Clicar em **"Gere agora mesmo"**. A geração leva **cerca de 2 a 3 minutos** ("Gerando infográfico… com base em N fontes") e termina com "O conteúdo Infográfico … está pronto".
5. Baixar pelo menu **"Mais opções" → "Baixar"** do item criado no Studio (também há "Compartilhar" no topo). O arquivo sai em PNG paisagem (o teste saiu 2752×1536, 5,0 MB).
6. Copiar o download para `~/workspace/your_files/` com nome limpo (ex.: `infografico-gestao-financeira-igreja.png`), **abrir e conferir visualmente**, e entregar ao usuário como anexo.

## Outros formatos do Studio

Dentro de um notebook, o Studio também gera: **Resumo em Áudio**, **Apresentação de slides**, **Resumo em Vídeo**, **Mapa mental**, **Relatórios**, **Cartões didáticos**, **Teste** e **Infográfico**. Há ainda "Resumo" e "Guia do notebook" e o campo "Faça perguntas sobre este notebook".

## Fontes

Dentro de um notebook, **"Adicionar fonte"** aceita: Pesquisa na Web, Enviar arquivos, Sites, Play Livros, Google Drive, Livros didáticos e Texto copiado. Em "Sites", dá para colar link de site ou do YouTube. Upload aceita PDF, texto, áudio e vídeo (.mp3, .mp4, .mp4a, .mpeg, .mpga, .m4a, .wav, .webm, .pdf, .csv, .md, .txt, .doc), **limite de 200 MB por arquivo**. Também há "Descubra fontes" (sugestões da Web).

## Limites do plano gratuito (verificado 2026-12-05)

- **Resumo em Áudio: 10 por dia. Resumo em Vídeo: 24 por mês.**
- **100 notebooks, até 50 fontes por notebook.** Upgrade para o AI Plus dobra o limite; há também "Remover marcas-d'água (Fazer upgrade)".
- Os limites de uso atual e semanal redefinem periodicamente (o painel do NotebookLM mostra os horários); conferir no painel antes de prometer uma geração.

## Super memória (padrão recomendado)

Monte para o usuário uma "super memória" em três camadas:

1. **Pasta no Google Drive** com notas `.md` (uma por tema: trabalho, projetos, igreja, etc.).
2. **Caderno no NotebookLM** com essas notas do Drive como fontes — o caderno responde perguntas com citação.
3. **Memória do Muse** (`~/MEMORY.md`) para preferências, decisões e compromissos do usuário (não o caderno).

Roteamento:

- **Pergunta sobre os documentos/notas dele** → perguntar no caderno do NotebookLM (as fontes respondem com citação).
- **Gerar algo a partir das notas** (resumo em áudio, vídeo, mapa mental, infográfico, teste, slides) → Studio do caderno.
- **Guardar um fato, decisão ou aprendizado novo** (de uma conversa, e-mail ou pesquisa) → escrever/atualizar a nota .md certa na pasta do Drive (nunca só no chat) e depois reenviar a nota ao NotebookLM (as fontes são estáticas — sem reenvio, o caderno não vê a mudança).
- **Lembrança do Muse sobre o usuário** (preferências, decisões, compromissos) → `~/MEMORY.md` (memória do Muse, não o caderno).
- **Escrever/organizar notas à mão com links** → Obsidian no celular dele (opcional; o Muse trabalha direto nos arquivos .md do Drive e não precisa do app).
- **Método avançado do cofre** (reescrever páginas em vez de só acrescentar, reconciliar contradições, manutenção programada) → skill **obsidian-second-brain**.

## Combo com Obsidian + Google Drive ("super memória")

- **Obsidian** guarda as anotações em arquivos Markdown (.md) no aparelho dele — grátis para uso pessoal; o Sync oficial custa US$ 4/mês, mas dá para sincronizar pela pasta do Google Drive de graça.
- **Google Drive** sincroniza o cofre (vault) entre os aparelhos.
- **NotebookLM** vira a camada de IA em cima: perguntas com citações, resumos em áudio, mapas mentais.

**Limitações honestas (pesquisado 2026-12-05):** as fontes do NotebookLM são **fotos estáticas** — quando a nota muda no Obsidian, é preciso **reenviar manualmente** (e o histórico do chat com a versão antiga se perde); **não dá para importar uma pasta inteira** (é arquivo por arquivo, ou juntar as notas num .txt só com um script); **os links `[[nota]]` e o grafo do Obsidian se perdem** (o NotebookLM só vê o texto); **máximo de 50 fontes por notebook** (um cofre grande não cabe num caderno só); as notas vão para os servidores do Google.

**Recomendação:** vale a pena — Obsidian para escrever/organizar, Drive para sincronizar, NotebookLM para perguntar e gerar resumos — com a expectativa certa (análise profunda periódica, não sincronização ao vivo). E o melhor: **o Muse pode alimentar o cofre** escrevendo as notas em .md no Drive a partir dos e-mails e documentos dele, sem ele precisar digitar tudo. O Obsidian no celular fica opcional — dá para começar só com Drive + NotebookLM.
