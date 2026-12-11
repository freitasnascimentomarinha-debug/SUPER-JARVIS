---
name: "extensao-do-web-inspector"
description: "Cria ou evolui extensão de navegador (Chrome ou Firefox, MV3) a partir dos zips/relatórios do Web Inspector. Avalia cada oportunidade, separa fato de hipótese e sugere melhorias."
---

# Extensão a partir dos arquivos do Web Inspector

Use quando o Marcus enviar os zips do Web Inspector (`investigacao-<site>.zip` e `extensao-<site>.zip`), ou só o `relatorio-*.md` solto, e pedir uma extensão/plugin para o site ou um ajuste numa extensão já existente. Responda em português do Brasil, com código comentado em português. O Marcus vem de Django/Rails e não domina JavaScript: explique decisões de front-end com analogias de Django/Rails (ex.: catálogo de rotas = `urls.py`, `config.js` = `settings.py`).

Há dois tipos de site, e a arquitetura muda:
- **Site público raspado** (ex.: Radar de Concursos): HTML, Cloudflare, service worker + offscreen. Seções 2, 4 e 5.
- **Sistema autenticado com API JSON e token Bearer** (ex.: SIGAD SUPER POWER, Firefox): SPA que chama um backend JSON. A extensão roda dentro da página e reaproveita a sessão aberta. Seção 2b.

O trabalho costuma ser **iterativo**: muitas rodadas curtas de pedidos ("coloque um filtro", "mude a cor"). Em cada rodada: mude só o pedido, rode todos os testes, suba a versão, entregue o zip e diga o que mudou e o que ainda é palpite.

**O que o Marcus espera de uma extensão (aprendido no Radar de Concursos):**
- **Funciona no site real** na primeira entrega. Simulação não substitui o site.
- **Tudo em segundo plano**: nada de abrir páginas ou abas visíveis para buscar dados.
- **Automático**: os dados aparecem sozinhos, sem depender de ele clicar em botões do site.
- **Tudo estruturado dentro da extensão**: telas próprias, filtros e detalhes, sem mandar para o site.
- **Interface profissional**, não um protótipo.

**O que ele espera (aprendido no SIGAD SUPER POWER):**
- **Funciona para qualquer pessoa logada**, não só para ele. Nada fixo do usuário dele, como id, setor ou nome. Um id fixo fez o chefe ver as tarefas do Marcus.
- **Honestidade em cada entrega**: diga o que foi confirmado na gravação, o que é palpite e o que só foi testado em simulação.
- **Nada que grave no sistema sem gravação real e confirmação** (seção 2b, "Ações que gravam").
- **Visual com significado**: cores por situação, etiquetas pequenas, cartão inteiro clicável. Detalhes na seção 5b.

## 1. Ler os arquivos (nesta ordem)
1. `investigacao-*/relatorio.md`: resumo, estratégia, oportunidades (seção 3), fluxo observado (seção 5), endpoints (seção 6), arquivos baixados (seção 7), DOM/seletores (seção 8).
2. `investigacao.json`: o que o relatório trunca. Olhe sobretudo `paginas[].repeated` (blocos repetidos como cards, com classes), `links`, `looseFields`, `downloads` e `passos`.
3. `eventos-brutos.json` (chave `events`): eventos `clique` com `href`/`texto`, `nav` e `pagina` mostram para onde cada botão leva e quais redirecionamentos acontecem.
4. `extensao-*/`: `content.js` (SELETORES, ENDPOINTS, `chamar`, `aguardar`, `preencher`, `clicar`), `manifest.json`, `PROMPT.md`, `lib/xlsx-lite.js` (leitor de xlsx).

O relatório **não traz o HTML real** (só classes, seletores e ~80 caracteres de texto) e oculta valores de query string. Ele é ponto de partida, não verdade sobre o site. Se o sandbox não alcançar o site (comum: allowlist), diga isso claramente.

**O relatório também não traz os corpos das respostas.** Ele mostra endereço, método, parâmetros (`where`, `populate`…) e o corpo da *requisição*. Os números (`{id}`) vêm ocultos. Portanto:
- **Endereço visto no relatório**: é fato.
- **Nome de campo na resposta**: é palpite. Trate com leitor tolerante (seção 2b) e diga isso na entrega.
- **Endereço não gravado** (ex.: abrir mensagem *enviada*): é palpite forte. Quando der erro, peça uma gravação do fluxo em vez de inventar outro endereço.
- **Antes de responder "vi um POST de X?"**, procure no relatório e no `investigacao.json`. Liste o que existe (método + caminho) e separe busca (POST de pesquisa) de gravação.

## 2. Conferir o site real ANTES de construir (obrigatório)
Use o navegador do Marcus (Claude in Chrome). Se não estiver conectado, peça para conectar e espere, em vez de construir às cegas. Numa aba nova, com `javascript_tool`, levante:
1. **Como os botões chamam o destino**: `outerHTML` dos botões dos primeiros cards (`onclick`, `href`, `data-*`, dropdowns). Padrão comum: uma função por item sem parâmetros (`onclick="notice_qt()"`) cujo endereço está escrito num `<script>` inline (`function notice_qt(){ window.open('…') }`). Extraia o mapa função → URL.
2. **HTML cru x página montada**: `fetch(location.href)` + `DOMParser`, contando os itens no cru e ao vivo. Se o JS copia ou monta itens (ex.: `populateAllCards`), descubra onde eles estão no cru, porque o segundo plano só vê o cru.
3. **Redirecionamentos**: `fetch(url, {redirect:'manual'})` → `opaqueredirect` indica 302. Navegue e veja a URL final (`tabs_context_mcp` após o redirecionamento).
4. **De onde vêm os dados**: `performance.getEntriesByType('resource')` e um `fetch` direto do endpoint (ex.: `engine.php?class=PageConcursoView`), contando os itens retornados.
5. **Estrutura das páginas de detalhe**: headings (`h1`–`h4`), datas, rodapés a ignorar.

A ferramenta bloqueia textos com query string: devolva só `origin + pathname` e os **nomes** dos parâmetros (ou só números), nunca URLs inteiras com valores. Feche as abas que abriu. Registre na entrega o que foi conferido no site real.

## 2b. Sistema autenticado com API JSON (padrão SIGAD)
Quando o relatório mostra `authorization: Bearer [REDACTED]` e respostas `application/json`:

**Arquitetura**
- **Content script na página**: `world: "MAIN"`, `run_at: "document_start"`, com painel em Shadow DOM, sem service worker.
- **Token**: capture pelo gancho de `XMLHttpRequest.setRequestHeader` e de `fetch` nas chamadas ao backend. O plano B é um JWT no `localStorage`. Guarde só em memória; nunca grave, exiba nem envie para fora.
- **Rede**: as chamadas da extensão usam o `fetch` nativo guardado antes do gancho.
- **Leitura (`pedir`)**: GET com novas tentativas só em 429 e 5xx. Em 401 a sessão caiu. Em 403 a pessoa está sem permissão para aquele item.
- **Gravação (`postar`/`patch`)**: sem repetição automática. Quando o sistema manda o PATCH sem corpo, envie sem corpo e sem `Content-Type`.
- **Arquivos**:
  - `config.js`, o "settings.py": caminhos e limites;
  - `util.js`: funções puras, que rodam no Node;
  - `rotas.js`: o catálogo de rotas;
  - `painel.js`: a interface.

**Leitor tolerante** (o formato real das respostas não é conhecido)
- **`pick(obj, 'a.b', 'c')`**: aceita vários nomes para o mesmo dado.
- **`listaDe(r)`**: aceita lista pura ou `entities`, `itens`, `content`, `data` ou `mensagens`.
- **Elasticsearch**: desembrulhe `{_id, _source}`. O `_id` do índice pode não ser o número do registro; marque de onde veio o id.
- **`limparRaw`**: remove `username`, `cpf`, `senha` e `token` de qualquer cópia.
- **"Copiar diagnóstico" em toda tela**: copia só os nomes dos campos e as contagens, nunca o conteúdo. Peça esse diagnóstico quando algo vier vazio, e use também para pedir o resultado do Web Inspector.

**Quem é o usuário logado**
Nunca deixe fixo no código. Leia das chamadas que o próprio site faz para ele: no SIGAD, o filtro `where` com `"usuario.id":"eq:N"` em `/administrativo/folder` e `/coordenador`. Guarde só o número no `localStorage`. Se ainda não souber, mostre "abra a tela X do sistema uma vez".

**Rotas que se adaptam (`rotas.js` + tela 🩺 Conexões)**
- **Catálogo**: cada consulta tem papel, método, modelo com `{n}`, formato esperado (`lista`/`objeto`) e se grava.
- **Observar**: anote só método + caminho-modelo das chamadas do próprio site. Nada de filtro, número, corpo ou token. Ignore `OPTIONS` e arquivos estáticos; limite de 400.
- **Curar**: só leituras, e só em 404, 405, 410 ou resposta não-JSON.
  - Procure o candidato entre os endereços observados: mesmo método, mesmos `{n}` na mesma posição, palavras em comum (com radical, ex.: tarefas → tarefa) ou troca de versão `/v1` → `/v2`.
  - Adote só se a resposta tiver o formato esperado. Guarde a troca e mostre uma faixa fixa avisando.
- **Rota com `{n}`**: um 404 costuma ser só aquele item. Trate como "endereço mudou" só se um número que já funcionou também falhar.
- **Gravação nunca troca de endereço sozinha.**
- **🩺 Conexões**: lista as funções com situação, "Verificar agora" (só leitura), "Copiar relatório", "Voltar ao padrão" e "Esquecer aprendizado". O botão fica vermelho com falha e amarelo com adaptação nova.

**Erros por item numa carga em lote**
Um 403 num item é pulado e contado ("N sem acesso"); não pare a carga. Pare só em 401 ou depois de ~15 403 seguidos. Um 404 conta como falha daquele item. Isso já derrubou a aba inteira no perfil do chefe, que tinha mensagens restritas.

**Dados que a lista não traz** (ex.: setor atual só vem no detalhe)
- **Leia o detalhe em segundo plano**: um por vez, ~250 ms de pausa, com limite (~300).
- **Andamento visível**: mostre "carregando…" (nunca "não informado" antes de ler), redesenhe a cada N itens e cancele quando houver busca nova (contador de geração).
- **Guarde o que leu**, e aproveite a leitura para descobrir outros dados (ex.: 403 = sem acesso).

**Downloads e datas**
- **Lista compartilhada**: duas abas pedindo a mesma lista grande baixam uma vez só (promessa compartilhada).
- **DTG militar** (`R111138Z/NOV/2026`): o filtro aceita `NOV/2026` e `11/2026`. No Firefox não há `<input type=month>`; use caixas de mês e ano.
- **Prazo só com data**: chega como meia-noite (UTC ou local) mais alguns minutos de diferença de relógio. Vale até 23:59:59 daquele dia (tolerância de 10 minutos depois da meia-noite). "Hoje" é a data local.

**Ligar registros relacionados** (ex.: mensagem com prazo → minuta → resposta transmitida)
- **Pesquisa dirigida**: a pesquisa geral do servidor devolve só uma página. Pesquise item por item: pelo assunto sem "RE:" e pelo núcleo do DTG citado no texto (`R-101812Z` cita 101812Z).
- **Guarda de data**: a resposta tem de ser posterior à mensagem.
- **Vínculo guardado no navegador**: só números, por 90 dias. Quando o item muda de lista (minuta → transmitida), leia pelo número e mostre o novo estado: vermelho "MINUTA" vira verde "RESPONDIDO". Mostre "Sem resposta ainda" só depois que a procura terminar.

**Ações que gravam** (ciência, encaminhar, comentar, apor ciência)
- **Nunca deduza o endereço.** Peça ao Marcus que grave a ação real com o Web Inspector, numa mensagem ou tarefa em que ele faria a ação de qualquer jeito.
- **Com a gravação**: confirmação dentro do painel mostrando método, caminho e corpo exatos; uma por vez; sem lote; sem nova tentativa automática ("confira no sistema antes de tentar de novo").
- **Onde mostrar o botão**: só onde a ação cabe. Ex.: "Dar ciência" só para ids da caixa Para Conhecimento, e "Encaminhar" só para os da "Minha caixa".
- **Depois de gravar**: marque o item como feito e releia as caixas.
- **Ações automáticas do site** (ex.: `marcar-lido` ao abrir) nunca devem ser repetidas pela extensão.

## 3. Triagem das oportunidades (antes de construir)
Nunca implemente as oportunidades automáticas sem avaliar. Para cada uma, diga **vale / não vale / vale com ressalva** e o porquê, com a evidência nos dados:
- **Não vale**: telemetria e infraestrutura tratadas como ação de negócio, como `/cdn-cgi/rum`, `/cdn-cgi/challenge-platform/*`, `statistics.php`, `datatables/i18n/*.json`, favicon. Repeti-las não serve a nada e distorce as estatísticas do site.
- **Não vale (falsos positivos recorrentes)**:
  - "Enviar em lote" apoiado em `POST /…/node/{id}` ou URLs com `__cf_chl_*`: é o retorno do desafio Cloudflare.
  - "Ação em massa" apoiada em caixas de seleção de um formulário de cadastro/interesse (com `name`/`email`/`phone`): dados pessoais, nada a automatizar.
  - "Repetir sequência de N passos" que são só cliques de abas, filtros ou menu.
- **Cuidado**: envio em lote que altere dados no sistema, ou formulário com dados pessoais. Só com modo "simular", confirmação e pausa entre envios; por padrão, não automatize.
- **Vale**: leitura estruturada de listas/cards, exportação para planilha, monitor de mudanças com notificação, acompanhamento de documentos novos, agenda de datas.
- **Não vale (falsos positivos em sistemas JSON)**: "cadastrar em lote" apoiado em `POST /log_collector` (registro de erros do site) ou em `POST …/pesquisar` (é busca, não gravação). Também não vale `POST …/relatorio` gerando relatório no servidor sem pedido.
Se o Marcus não disse o objetivo, escolha a leitura mais sustentada pelos dados, diga no início qual escolheu e siga; pergunte só se o erro for caro de refazer.

## 4. Coleta: em segundo plano, automática, sem abrir páginas
Ordem para resolver o destino de cada botão (pare na primeira que funcionar):
1. `href` / `data-*` / atributos que parecem URL.
2. `onclick` literal (`location.href='…'`, `window.open('…')`).
3. **Mapa de funções inline** do próprio documento (`function nome(){…window.open('URL')}`), lido também do HTML baixado em segundo plano. Assim os itens novos já vêm com link.
4. Modelo aprendido (argumentos do `onclick` / `data-*` → partes da URL), quando as funções recebem parâmetros.
5. Último recurso: acionar o botão com um gancho no MAIN world (`window.open`, `form.submit`, Navigation API `navigate` + `preventDefault`) com a navegação bloqueada, um clique por tipo e no máximo 1 tentativa por botão a cada 24 h.

Busca dos dados no service worker com `fetch(url, {credentials:'include'})`:
- Siga redirecionamentos (`redirect:'follow'`, use `r.url` como URL final) e declare em `host_permissions` **todos os hosts da cadeia** (ex.: `concursos` → `www.inscricao` → `areadocandidato`).
- Reproduza a sequência que a página faz (ex.: Adianti: `engine.php?…&method=onSelectConcurso&id=…` e depois a página indicada em `__adianti_load_page(...)`), com `x-requested-with: XMLHttpRequest`. Lembre que ids podem estar presos à sessão: sistemas que guardam o item selecionado na sessão exigem coleta **um item por vez**.
- Interprete HTML no documento `offscreen` (razão `DOM_PARSER`, porque o service worker não tem DOMParser). Ele não executa scripts do site.
- **Nunca trate 0 resultados como sucesso**: se esperava documentos e veio vazio, lance erro com o host/caminho final. Erro silencioso foi o que fez a primeira entrega do Radar parecer quebrada.
- Detecte desafio da Cloudflare por `<title>Just a moment` ou `_cf_chl_opt`. Não use "challenge-platform" como sinal, porque ele aparece em páginas normais. Páginas atrás de Cloudflare podem só ser legíveis com a página aberta: registre o erro e avise.
- Agende tudo: alarme periódico (verificar lista → coletar itens vencidos) e coleta logo após cada leitura nova. Pausa de ~700 ms entre chamadas.
- Novidades: a primeira leitura é linha de base, sem alerta. Se ainda não há referência da mesma origem (página x segundo plano), compare com a da outra. Deduplique por chave + detalhe em 48 h. Link que passa de vazio para preenchido não é novidade.
- Páginas de detalhe: separe por headings, pare no rodapé ("Notícias…", "Links úteis", "Serviços"), mantenha títulos que contêm datas e mande datas de títulos e linhas para a agenda.
- Mesmo item em várias abas/painéis do site é um só (um por painel; repetidos no mesmo painel são distintos). MutationObserver com debounce nas páginas montadas por AJAX.

## 5. Interface profissional (popup + painel lateral + aba)
Um único `popup.html` serve aos três modos (`?modo=painel|aba`, `side_panel.default_path`, permissão `sidePanel`). Abra o painel lateral com `chrome.sidePanel.open({windowId})`, obtendo o `windowId` ao carregar a página para chamá-lo direto no clique. Inclua:
- **Início**: indicadores clicáveis (total, abertos, prazos em 30 dias, não lidas), próximos prazos, últimas novidades e saúde da coleta.
- **Lista** com busca sem acento, filtros, ordenação e chips de estado (docs, erro na coleta, novidades).
- **Tela do item** com voltar, dados em grade, "⟳ atualizar este", estado da coleta e sub-abas (documentos com NOVO e download direto via `chrome.downloads`, detalhes em acordeão, agenda, novidades, distritos). Links para o site ficam discretos (↗), só se ele quiser.
- **Novidades**: busca, filtros por tipo (com contagem), item e período, "só não lidas", agrupamento por dia, lida/não lida por item e em lote (selo do ícone = não lidas), clique abre o item na sub-aba certa, exportar e limpar.
- **Ajustes**: liga e desliga cada automação, intervalo, avisos, backup/restauração `.json`, exportar tudo, apagar dados e **registro de atividades** com erros de coleta.
- Toasts, esqueleto de carregamento, estados vazios que dizem o que fazer, tema escuro (`prefers-color-scheme`), atalhos `/` e `Esc`. Atualização ao vivo via `storage.onChanged` sem roubar o foco de quem está digitando.
- Notificação clicada → `chrome.action.openPopup()`, com aba da extensão como alternativa.
- Na página do site: painel flutuante em Shadow DOM com exportar e um botão **"Copiar diagnóstico"** (HTML de um item real e dos botões, o que foi lido) para ajuste na rodada seguinte.

## 5b. Convenções de interface que o Marcus aprovou (painel na página)
- **Botão e painel**: botão fixo no rodapé com o nome da extensão. Painel lateral com largura 1/3, 1/2 ou 2/3, fechado com Esc. Abas roláveis; a primeira é **Estatísticas**. Lembre a última aba usada no `localStorage`.
- **Cabeçalho azul**: nome, subtítulo, crédito em letras pequenas ("Extensão feita por …"), contador de novidades e 🩺.
- **Cartões**: cor por situação ou prazo. O cartão inteiro abre o detalhe, e os botões internos usam `stopPropagation`. Texto longo tem "Ler tudo" e "Recolher", e o estado aberto sobrevive ao redesenho.
- **Cores com significado**:
  - azul-marinho no setor;
  - vermelho na minuta aguardando;
  - verde em "RESPONDIDO" e no texto da resposta;
  - azul claro nos botões de ação ("Dar ciência");
  - etiqueta pequena amarela para "🔒 Sem acesso (solicite a SECOM para ver)" (nunca uma tarja grande);
  - roxo em "HOJE".
- **Filtros**: caixas suspensas montadas a partir do que foi carregado ("Todos os setores", espécie, responsável, OM). O filtro local reage na hora. Busca de nome sem acento, em qualquer ordem e ignorando posto ou graduação (CMG, SO, 2SG…). Botões "Limpar pessoa" e "Limpar tudo".
- **Exportar**: CSV com `;` e BOM, e PDF por janela de impressão ("Salvar como PDF") com um hiperlink por item.
- **Sem `window.confirm`**: pode ficar escondido ou bloqueado e parecer travado. Use modal dentro do painel.
- **Erro aparece onde o usuário está olhando**: dentro da tela aberta, não só na barra de status. Se o detalhe falhar, abra a tela com os dados que já existem e um aviso com "Copiar diagnóstico".
- **Estatísticas**:
  - números de hoje e da semana (desde segunda);
  - pendências clicáveis que abrem a aba certa;
  - gráfico SVG de barras dos últimos 14 dias, sem biblioteca, com legenda, dica ao passar o mouse, "Ver tabela" e CSV;
  - antes do gráfico, leia a skill `dataviz` e valide a paleta (azul `#2a78d6`, laranja `#eb6834`, aqua `#1baf7a`);
  - a dica muda de lado na metade direita para não vazar.

## 6. Estrutura e segurança
- Manifesto MV3 limpo para Chrome: só `background.service_worker`; remova `browser_specific_settings` e `background.scripts`; `minimum_chrome_version` 116. Permissões mínimas: `storage`; `alarms` e `notifications` para monitor; `downloads` para baixar; `offscreen`; `sidePanel`.
- **Firefox** (quando a extensão-base for `-firefox` ou o Marcus usar Firefox):
  - `browser_specific_settings.gecko`: `id` estável, que não muda ao renomear a extensão, `strict_min_version` 128 e `data_collection_permissions: {required: ["none"]}`;
  - `content_scripts` com `world: "MAIN"`;
  - instalação por `about:debugging` → "Este Firefox" → "Carregar extensão temporária", removendo antes a versão anterior.
- **Zip**: nome `nome-da-extensao-X.Y.Z.zip`, com pasta raiz e só os arquivos da extensão (`manifest.json`, `config.js`, `util.js`, `rotas.js`, `painel.js`, `LEIA-ME.txt`). Gere com `zipfile` do Python. Suba a versão no `manifest.json`, no `config.js` (`versao`) e em `painel.js`.
- Arquivos:
  - `lib/parser.js`: SELETORES no topo, leitura, mapa de funções, modelos, comparação, agenda. Sem dependência do Chrome, para rodar na página, no offscreen e nos testes.
  - `lib/exportar.js`: XLSX (ZIP armazenado, `HYPERLINK`, cabeçalho fixo e filtro), CSV com `;` e BOM, e ICS, tudo sem bibliotecas.
  - `lib/painel.js`: painel em Shadow DOM.
  - Content scripts por host e `hook-main.js` (MAIN world, só ativo durante o aprendizado).
  - `background.js`, `offscreen.*`, `popup.*` e ícones PNG.
- Padrões: fila `serializa` para gravar no storage; mensagens com campo `para`. O service worker não recebe mensagem dele mesmo: teste chamando do popup.
- Segurança:
  - texto do site sempre via `textContent`;
  - downloads só do domínio do site;
  - nada enviado a servidores externos;
  - nunca gravar senha, token ou cookie;
  - não ler campos de login nem dados do usuário;
  - só acionar botões do site no aprendizado de links, com a navegação bloqueada e opção de desligar.
- Scripts para o Linux do trabalho: só Python 3 e pacotes do sistema, sem `pip`.

## 7. Testar (não entregue sem isso)
1. `node --check` em todos os JS e validação do manifesto e dos arquivos referenciados.
2. Node + jsdom: parser, mapa de funções, comparação, agenda, ICS e XLSX (validar com openpyxl e/ou LibreOffice).
3. Teste ponta a ponta com `chrome` simulado (service worker + content script).
4. **Servidor simulado que espelha o que foi visto no site real** (seção 2): funções inline por item, itens montados por JS, 302 entre hosts, sessão por cookie sem SameSite, endpoint que devolve o fragmento, página de detalhe com rodapé. Um mock baseado só no relatório já falhou no site real.
5. Chrome real com Playwright (`/opt/npm-tools/node_modules/playwright`, `executablePath: /usr/bin/google-chrome`, `--load-extension`, HTTPS local com certificado autoassinado com SAN de todos os hosts, `--host-resolver-rules=MAP <host> 127.0.0.1:<porta>`, `--ignore-certificate-errors`, `--proxy-server=direct://`). Verifique:
   - nenhuma aba aberta durante a coleta (`ctx.pages().length`);
   - nenhum clique necessário;
   - item novo detectado com a página fechada;
   - novidade ligada ao item certo, filtros e marcar lida zerando o selo;
   - downloads reais e sem erros de JS;
   - capturas de cada tela, olhadas antes de entregar.
6. **Extensão de página (padrão SIGAD)**: `unit.js` (Node, funções puras) e `ui3.js` (jsdom, carregando `config.js`, `util.js`, `rotas.js` e `painel.js` com `w.eval`), com um `fetch` simulado que:
   - **Espelha o servidor de verdade**: aplica os filtros da pesquisa (assunto e texto) como o servidor faria, porque um simulador que devolve tudo para qualquer filtro mascara erros de vínculo.
   - **Usa bandeiras por cenário**: `w.__transmitida`, `w.__saida500`, `w.__proib = [ids]`, `w.__mover = [[de, para]]` (endereço mudado).
   - **Registra tudo**: todas as chamadas (inclusive as que falham) e os PATCH/POST com corpo e `Content-Type`.
   - **Força a aba inicial** dos testes antigos pelo `localStorage`.
   
   Para olhar o resultado, gere a captura serializando o `shadowRoot` em HTML e tirando screenshot com `google-chrome --headless=new`. Veja a imagem antes de entregar.
   
   Verifique sempre:
   - nenhuma gravação antes de confirmar;
   - falha que não se repete sozinha;
   - nada de `username` ou token na tela ou no `localStorage`;
   - 403 num item não interrompe a carga;
   - 404 de um item não aciona a troca de endereço.
7. Armadilhas já vistas:
   - `replaceChildren` com arrays aninhados vira "[object HTMLDivElement]": use `.flat(Infinity)`.
   - `const` usado antes de declarado (ex.: a view de uma aba nova referenciada no `body`): declare as views antes de montar o corpo.
   - Duas telas com a mesma classe (`.det`) confundem testes e estilos: dê classe própria a cada aba.
   - `setInterval` deixa o processo do teste vivo: termine com `process.exit`.
   - Leituras em segundo plano em fila mudam a ordem e o tempo dos testes: rode em paralelo o que é independente e, nos testes, espere pelo resultado, não por tempo fixo curto.
   - O seletor do teste pode achar o elemento de outra aba com o mesmo texto: filtre por `!closest('[hidden]')`.
   - Um script Python de patch que falha no meio pode ter gravado um arquivo e não o outro: confira com `grep` antes de rodar de novo.
   - sandbox de teste com `vm` precisa de `clearTimeout`/`TextEncoder`.
   - mensagem do popup que fecha a página: crie outra página em vez de `reload`.
8. Coloque fixtures e testes em `testes/` dentro do zip, com caminhos relativos (`__dirname`, variáveis `CHROME` e `PLAYWRIGHT`) e um `LEIA-ME.md` curto. A extensão não depende dessa pasta.

## 8. Entrega
Zip com `README.md`: instalar/atualizar (`chrome://extensions` → Modo do desenvolvedor → Carregar sem compactação / ⟳), tabela "como funciona" (cada etapa e se abre página), interface, limites, o que NÃO foi automatizado e por quê, privacidade, como ajustar seletores, estrutura.

A mensagem final é curta e honesta:
- o que faz ou mudou;
- o que foi **conferido no site real**;
- o que foi testado só em simulação e o que ficou sem teste (ex.: chamada feita pela própria extensão no site real, Cloudflare);
- onde ver erros (⚙ → Registro de atividades);
- um passo concreto para ele validar.

Quando algo falhar no uso real, não adivinhe de novo: volte à seção 2 e confira no navegador antes de mexer no código.

**Em rodadas iterativas**:
- **`LEIA-ME.txt`**: ganha um bloco "NOVIDADES DA X.Y.Z" no topo.
- **Mensagem final, nesta ordem**:
  1. versão e zip;
  2. o que mudou;
  3. "passou nos testes automáticos, mas não testei no SIGAD real";
  4. o que é palpite (endereços e nomes de campo);
  5. como validar;
  6. o que ainda falta do Marcus (ex.: gravar com o Web Inspector o fluxo X, mandar o "Copiar diagnóstico").
- **Prints**: quando ele mandar um print, leia a barra de status e os números da tela antes de concluir. Ex.: "HTTP 500" na barra explicou o "nada acontece".
- **Quando ele disser que algo não faz sentido**, procure a causa real (ex.: a lista não traz o campo; só o detalhe traz) e corrija na origem, não na aparência.

## 9. Sempre sugerir melhorias a partir dos dados
Depois de construir, apresente melhorias percebidas nos arquivos e no site real, **separando fato observado de hipótese**. Procure:
- chamadas de dados que dispensam abrir a página;
- ids sequenciais (`id_file`) para ordenar publicações;
- arquivos zip cujo conteúdo dá para listar;
- vários portais/subsistemas no mesmo fluxo (ex.: Edital por Distrito Naval);
- sinais de estado nos botões (ex.: "Inscreva-se" presente ou não) que viram selos;
- integração com as skills do Marcus (ex.: comparar versões de edital original x retificado).

Termine perguntando qual ele quer primeiro.

## 10. Feedback para o Web Inspector
Registre melhorias para o Web Inspector quando notar:
- filtrar telemetria e desafios Cloudflare das oportunidades;
- salvar HTML de amostra (saneado, com `onclick`/`data-*`) dos elementos repetidos;
- capturar o **corpo das funções chamadas por `onclick`** e o mapa função → URL;
- registrar redirecionamentos 3xx (origem → destino, só caminhos);
- comparar o número de itens no HTML cru e na página montada;
- gerar manifesto separado por navegador (Chrome e Firefox);
- gravar uma **amostra saneada do corpo das respostas JSON** (nomes de campos e tipos, sem valores), pelo menos das telas principais. É a maior fonte de palpite hoje;
- mostrar o **número real do `{id}`** de forma mascarada mas comparável (ex.: "mesmo id da chamada anterior"), para saber se dois endereços usam o mesmo número;
- marcar como "automático" o PATCH disparado só por abrir uma tela (ex.: `marcar-lido`), separado das ações de botão.

## 11. Caso conhecido: SIGAD (prod.sigad.mar.mil.br → API prodbackend.sigad.mar.mil.br)
Extensão "SIGAD SUPER POWER" (Firefox). Fato = visto no Web Inspector; palpite = ainda não confirmado.
- **Leitura (fato)**:
  - `GET /v1/mensagem-entrada/{id}` (detalhe com texto, `tramite.elementoOrganizacionalAtual` = setor atual, `comentarios`);
  - `GET /v1/mensagem-entrada/para-conhecimento`, `/atual` (Minha caixa), `/arquivadas/{tam}/{pag}`, `/quantidade-mensagens`;
  - `GET /v1/mensagem/pendentes` (`minutosParaFim`, `possuiAcesso`);
  - `GET /v1/mensagem-saida/aguardando-transmissao/{atual|para-conhecimento}` e `/{id}/obter-trilha-auditoria`;
  - `POST /v1/mensagem-{entrada|saida}/pesquisar`: corpo `{texto, dataHora, assunto, unidadeOrigem, destino, destinatariosAcao, status, idEtiqueta}`; resposta Elasticsearch `{total, mensagens:[{_id,_source}]}`, sem o setor atual e às vezes sem o texto;
  - administrativo com o DSL `where` (`eq:`, `like:%x%`, `isNull`, `andX`), mais `populate`, `limit`, `offset`, `order` e `context` em JSON: `/administrativo/tarefa`, `/processo`, `/processo/{id}`, `/processo/search`, `/usuario`, `/documento`, `/visualizador/juntadas/{id}`, `/folder` (revela o `usuario.id` logado).
- **Gravação (fato, gravadas em 12/11/2026)**:
  - `PATCH /v1/mensagem/{id}/para-conhecimento/registrar-ciencia` com `{}`;
  - `PATCH /v1/mensagem/{id}/tramite/encaminhar` com `{}` (segue o trâmite; não escolhe setor);
  - `PATCH /v1/administrativo/tarefa/{id}/ciencia` sem corpo.
- **Automáticas do site (não repetir)**: `PATCH …/para-conhecimento/marcar-lido` e `…/tramite/marcar-lido` (`{lido}`), `PATCH /administrativo/tarefa/{id}/toggle_lida`.
- **Palpite**:
  - detalhe de mensagem enviada em `/v1/mensagem-saida/{id}` (deu HTTP 500 no real; a extensão tenta também `/mensagem-entrada/{id}` e `/mensagem/{id}` com os ids alternativos);
  - `POST /v1/mensagem/{id}/comentario` com `{texto}`;
  - `GET /v1/mensagem-saida/arquivadas/{tam}/{pag}`;
  - `isNotNull` no DSL;
  - `setorResponsavel.unidade.sigla` e `processo.NUP` como filtros de tarefa.
- **Pendente do Marcus**: gravar a abertura de uma mensagem enviada já transmitida e o envio de um comentário.

Não altere o Web Inspector a partir daqui sem receber o código dele; proponha apenas o texto para colar na janela onde ele é desenvolvido.