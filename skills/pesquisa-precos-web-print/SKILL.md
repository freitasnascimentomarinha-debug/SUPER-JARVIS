---
name: pesquisa-precos-web-print
description: "Pesquisa preços de produtos na internet com prova por captura de tela. Use quando o usuário der uma lista de itens e pedir para pesquisar os preços em lojas na web, entrar nas páginas, tirar print de cada uma como evidência, montar um mapa comparativo e entregar um relatório em PDF com o mapa e os prints anexados. Método principal: Firecrawl keyless com termos de busca variados (várias consultas por item) para achar os preços rápido; o navegador entra como reserva para tirar os prints e ler páginas que o Firecrawl não lê. Dispara para 'pesquisa preço na internet', 'cotação web', 'preço com print', 'comparar preços de lojas', 'orçamento com captura de tela'. NÃO use para preços de compras públicas no Compras.gov.br (isso é a skill atacotada-pesquisa-precos), nem para uma consulta avulsa de um preço sem relatório."
---

# Pesquisa de Preços na Web com Print

> **v1.6 — atualizado em 10/12/2026.** Regra de reposição do print (ideia do Marcus): se a página de um preço do mapa não abrir para tirar o print, descarte esse preço e busque outro com o Firecrawl, e tente o print do novo — até 3 tentativas. Se depois de 3 tentativas não conseguir o print, o item fica com menos de 3 preços e o relatório diz isso, sem inventar. O ideal é que todo preço tenha print. Método principal: **Firecrawl keyless com termos de busca variados** (ideia do Marcus) — várias consultas por item (ampla, específica, marca, palavra solta) em vez de uma só fixa, o que achou mais lojas e mais preços nos testes (fita 1→3, papel 2→3, caneta 1→3; 9 preços em ~5 min, contra 7 preços em 28 min no navegador). O navegador fica como reserva para tirar os prints e ler páginas que o Firecrawl não lê. A aba Web Scraping do AtaCotada NÃO é usada (decisão do Marcus, 09/12/2026: "esquece o AtaCotada"). Lojas especializadas primeiro (v1.2). Memória de lojas (`memoria-lojas.json`) + regra de reposição (v1.1). Criada a pedido do Marcus: ele dá uma lista de itens e o Muse pesquisa cada um no Google, entra nas lojas, tira print da página como prova do preço, monta o mapa comparativo e fecha tudo num relatório em PDF. Método baseado na aba Web Scraping do AtaCotada (repositório público de pesquisa de preços), adaptado para o jeito do Muse: em vez de um robô que lê HTML, o Muse usa o próprio navegador — pesquisa, abre a página, lê o preço como ele aparece na tela e captura a imagem. **Privacidade:** skill genérica/sanitizável — zero nomes de órgãos, pessoas, credenciais ou dados privados. A memória de lojas é dado do usuário e não vai para o repositório público.

## Quando usar (e quando NÃO usar)

**Use quando:**
- O usuário der uma lista de itens (com ou sem quantidade/unidade) e pedir a pesquisa de preços na internet, em lojas, com print como evidência
- O usuário pedir "mapa comparativo" de preços de lojas, "orçamento com captura de tela" ou "pesquisa web com print"
- O usuário quiser o relatório em PDF com o mapa, as lojas, os preços, a data/hora e os prints anexados
- A pesquisa for de produtos de consumo/escritório/material, compráveis em lojas na internet

**NÃO use quando:**
- Os preços forem de compras públicas (licitações, atas, Compras.gov.br) — isso é a skill `atacotada-pesquisa-precos`, que usa a API pública do governo, sem print
- For uma única consulta avulsa de preço, sem lista e sem relatório — faça a consulta direta, sem criar o PDF
- O usuário pedir só o preço de um item "de cabeça", sem prova — não force o fluxo completo
- O item for um serviço com preço sob consulta, ou um produto que não se vende em loja na internet

## O workflow

### Passo 0 — Receber a lista e confirmar o escopo

Peça (ou confirme) antes de começar:
1. A lista de itens, um por linha, com a descrição mais completa possível (ex.: "fita isolante elétrica 19mm x 20m" — não só "fita").
2. Quantidade e unidade de cada item, se houver (ex.: 5 UN, 5 caixas com 50 unidades). Sem quantidade, o mapa traz só o preço unitário.
3. Quantos preços por item (padrão: **3**, igual ao relatório web do sistema; no máximo 5).
4. Alguma loja que ele queira incluir ou evitar, se houver preferência.

Se a lista vier incompleta (só "caneta"), pergunte o complemento antes de pesquisar — descrição vaga gera preço de produto errado. Não invente a especificação.

### Passo 1 — Consultar a memória de lojas e descobrir onde o item é vendido (Firecrawl + buscador + busca interna)

**Antes de pesquisar, leia a memória de lojas** (`~/workspace/pesquisa-precos-web-print/memoria-lojas.json`, detalhe em `references/memoria-lojas.md`). Para cada item, identifique a natureza dele (ex.: fita isolante → "material elétrico"; caneta e papel → "material de escritório" / "papelaria") e **comece pelas lojas ESPECIALIZADAS nessa natureza** — elas vendem o próprio produto, com preço visível e sem terceiro (veja a lista-semente por categoria em "Como escolher as lojas"). Dentro da mesma natureza, a ordem é: (a) especializadas que já deram preço, (b) especializadas novas/ainda não testadas, (c) generalistas que já deram preço na categoria, (d) generalistas novas. Lojas com falha recente (captcha, login, erro) ficam no fim da fila. Com o tempo, a pesquisa fica mais rápida: a memória ordena a tentativa.

**Método principal — Firecrawl keyless com termos de busca variados (faça PRIMEIRO, para cada item):** o Firecrawl é um serviço que lê a página da loja e devolve o texto (markdown) — rápido e sem login. Use o endpoint keyless (`https://mcp.firecrawl.dev/v2/mcp`, cliente `~/workspace/custom-connectors/custom.firecrawl/bin/mcp_client.py`, ferramentas `firecrawl_search` e `firecrawl_scrape`): ele não precisa de conta nem de créditos (a conta gratuita do usuário tem 1.000 créditos/mês, 1 crédito por página raspada e 2 créditos por 10 resultados de busca — mas o modo keyless não gasta esses créditos; ele tem só um limite de velocidade, que não foi atingido nos testes). **Não use uma só consulta fixa por item** — a consulta fixa acha pouca coisa. Para cada item, rode **várias consultas com termos diferentes** (3 a 5 por item) e junte os endereços únicos:
1. **Ampla:** o tipo do item + "comprar" (ex.: `fita isolante 18mm x 10m comprar`).
2. **Específica (com marca/modelo):** (ex.: `fita isolante 3M Imperial 18mm x 10m`).
3. **Palavra solta:** só o tipo do item, sem detalhe (ex.: `caneta quadro branco`, `papel A4 resma`).
4. **Marca:** marca + item (ex.: `marcador BIC quadro branco azul`, `pincel quadro branco Pilot`).
5. **Variações/sinônimos:** outros nomes do mesmo produto (ex.: `marcador quadro branco` / `pincel quadro branco`; `papel sulfite A4` / `papel A4 resma`).
- **A cor não muda o preço (regra do Marcus, 09/12/2026):** o mesmo modelo em outra cor (azul, preto, vermelho) tem praticamente o mesmo preço — então um preço de outra cor do mesmo modelo vale como referência, e o relatório anota a cor. Não descarte um preço só porque a cor é diferente.
- **Não confunda o produto:** os termos variados são do MESMO produto — "caneta esferográfica" é produto diferente de "marcador para quadro branco"; não misture.
- Dos resultados, junte os **endereços únicos de páginas de produto** (especializadas primeiro) — ignore marketplaces, agregadores, anúncios de terceiros e páginas de busca/categoria. Raspe até **5 páginas por item** com o `firecrawl_scrape` e extraia os preços do texto (markdown) com regex de `R$`.
- **Verifique cada preço no texto da página antes de usar:** confira que é o produto pedido (nome, marca, medida, embalagem), que está em estoque (descarte se o texto disser "indisponível", "esgotado" ou "sem estoque") e que não é preço de pacote/caixa quando o pedido é avulso. O texto pode trazer preço riscado, de produto relacionado ou de pacote — só vale o preço de venda do produto pedido, avulso.
- **Limites do Firecrawl:** ele devolve texto, **não tira print** (o print vem do navegador, Passo 2). Algumas páginas não devolvem preço no texto (preço carregado por JavaScript) — essas vão para o navegador. Se o Firecrawl não responder ou limitar, espere um pouco e tente de novo; se persistir, pule para o navegador.

**Descoberta por buscador (se o Firecrawl não estiver disponível):** pesquise o item no DuckDuckGo (`duckduckgo.com`) e no Google Shopping (`shopping.google.com`) e anote os links de produto das lojas (especializadas primeiro) — ignore marketplaces, agregadores e anúncios de terceiros. O buscador e o Google Shopping servem só para **descobrir** a loja e o link do produto: **o preço e o print vêm sempre da página do produto no site da loja** (Passo 2), nunca da página de resultados do buscador. Se o buscador bloquear (verificação de tráfego, captcha) ou não conectar, registre e pule para a busca interna — não insista nem tente burlar.

**Busca interna da loja (por último, para o que faltar):** para cada loja da memória que ainda não deu preço (especializada primeiro), use a **busca interna do site** (caixa de pesquisa da loja) com a descrição do item. Se a busca do buscador já rendeu o link direto do produto, abra o link — não precisa refazer a busca interna.

- Abra os resultados que forem **páginas de produto de loja** (não páginas de busca, comparadores ou anúncios genéricos).
- Priorize lojas conhecidas e confiáveis — veja "Como escolher as lojas" abaixo.
- Registre, para cada página visitada: endereço (URL), loja/site (domínio), data e hora do acesso.
- Se a busca não trouxer loja nenhuma, tente uma segunda frase (sinônimo ou nome usual de mercado, ex.: "caneta piloto" para marcador de quadro branco). Se ainda assim não houver, registre o item como sem páginas e siga para o próximo — não trave a pesquisa num item só.

### Passo 2 — Entrar na página do produto e tirar o print

**O print só sai do navegador.** O Firecrawl lê o texto da página e devolve o preço — ele NÃO tira print. Então, para cada preço do mapa que veio do Firecrawl, **abra a página do produto no navegador e tire o print lá** (o navegador do Muse captura a tela e salva o arquivo). O print é a evidência do preço: ele precisa mostrar o preço visível na tela. Se o preço estiver mais abaixo na página, role até ele antes de capturar.

Para cada página de produto aberta no navegador:
1. Confirme que a página é do produto pedido (nome, marca, embalagem). Em página de busca/listagem da loja, só vale o produto da lista que cita o item — nunca o preço de outro produto da vitrine.
2. **Tire o print da página no ato** (o navegador do Muse captura a tela e salva o arquivo). O print é a evidência do preço: ele precisa mostrar o preço visível na tela. Se o preço estiver mais abaixo na página, role até ele antes de capturar.
3. Salve o print com nome que identifique item e loja (ex.: `print_item01_loja-exemplo-a.png`) e anote a data e hora da captura — ela vai no rodapé do print no PDF e na tabela de páginas consultadas.
4. Se a loja pedir CEP, login ou cadastro para mostrar o preço, **não invente o preço**: registre "preço não exibido (pede CEP/login)" e passe para a próxima loja.

**Reposição do print (regra do Marcus, 09/12/2026):** se a página de um preço do mapa **não abrir** para tirar o print (site fora do ar, erro de conexão, página que não carrega), **descarte esse preço** e **busque outro com o Firecrawl** para completar o item, e tente o print do novo preço. Repita **até 3 vezes** (3 tentativas de reposição por preço descartado). Se depois de 3 tentativas nenhum substituto render o print, o item fica com menos de 3 preços e o relatório diz isso honestamente — nunca invente um print nem um preço. O ideal é que todo preço do mapa tenha print. **Atenção:** algumas páginas não devolvem preço no texto do Firecrawl (preço carregado por JavaScript) — nesses casos o preço pode ser lido na tela do navegador e o print sai no mesmo ato; o preço usado é o que aparece em destaque na página.

**Esta skill é para o agente com navegador.** Subagentes não operam o navegador: se o trabalho for delegado, quem executa a pesquisa e os prints é o agente com acesso ao navegador; o resto (mapa, PDF) pode ser delegado.

### Passo 3 — Extrair o preço de cada página

Leia o preço como ele aparece na tela e anote, para cada página:
- **Preço** (valor à vista, em R$), **loja/site**, **endereço (URL)**, **data e hora do acesso**, **título da página** e **origem do preço** (como o preço foi identificado: dados estruturados da página, metadado, ou texto visível).

Ordem de confiança (detalhe em `references/extracao-preco.md`):
1. **Dados estruturados da página (schema.org / JSON-LD)** — a oferta do produto, em estoque. Mais confiável.
2. **Metadados** (ex.: `product:price:amount`).
3. **Preço no texto visível da página** — menos confiável; vale só se for o preço do produto pedido.

**Nunca considere:** preço parcelado (só a parcela), preço riscado ("de R$ X por R$ Y" — vale o Y, o preço de venda), oferta sem estoque, preço de outro produto da mesma página, frete como se fosse preço, **preço em moeda estrangeira (mesmo convertido para R$ — só vale preço em R$ de loja brasileira, regra do Marcus, 10/12/2026)**. Se a página for de busca/listagem e não houver o produto pedido, descarte a página.

### Passo 4 — Selecionar os preços de cada item

Para cada item, com todos os preços coletados:
1. **Remova os outliers:** descarte preços inexequíveis ou extremos (abaixo de 30% ou acima de 300% da mediana) e os atípicos pelo intervalo interquartil (IQR). Anote quantos foram removidos e a faixa válida.
2. **Selecione até 3 preços** (o padrão; no máximo 5 se o usuário pedir), priorizando **lojas distintas** e de modo que cada preço listado não se afaste mais que **30% da média** dos preços listados.
3. Prefira preços da **mesma embalagem/medida** pedida. Preço de embalagem diferente só entra para completar, se faltar preço da embalagem igual — e o relatório avisa ("ATENÇÃO: preço(s) de embalagem diferente da pedida").
4. **Regra de reposição (não desista no primeiro descarte):** se um preço for descartado (fora da faixa de ±30% ou embalagem diferente), **busque mais lojas para substituí-lo — até 5 lojas adicionais por preço descartado**, começando pelas lojas da memória que ainda não foram tentadas para esse item. Só depois de esgotar essas tentativas o item fica como `insuficiente`. Anote no relatório quantas lojas a mais foram tentadas.
5. **Preço de referência do item = média aritmética dos preços selecionados.** Calcule também mínimo, mediana, máximo, desvio padrão e CV.
6. **Situação do item:** `ok` (3+ preços), `insuficiente` (1–2 preços — sinalizar para complementar com outras fontes, IN 65/2021 art. 5º), `sem páginas` (nenhuma página com preço) ou `sem preços` (preços sem conjunto coerente).

### Passo 5 — Montar o mapa comparativo

O mapa é uma tabela: uma linha por item, com descrição, páginas/lojas, unidade, Preço 1–3 (um por loja), média unitária, número de preços e CV. Se houver quantidade pedida, inclua o valor total do item (média × quantidade) e o total geral do orçamento. O formato exato está em `references/formato-relatorio.md`.

### Passo 6 — Gerar o PDF do relatório

Use o script `scripts/gerar_pdf_web.py` (fpdf2; `python3 scripts/gerar_pdf_web.py --teste` gera um PDF de exemplo para conferir o layout). O relatório tem, nesta ordem:
1. **Capa/mapa:** cartões de resumo (itens pesquisados, com 3+ preços, com menos de 3, sem preço válido) + mapa comparativo.
2. **Uma página por item:** faixa do item, estatísticas (mínimo, média, mediana, máximo, desvio, CV), tabela de preços (loja, acesso em, preço, origem, título) e notas (universo, outliers, faixa válida, banda de ±30%).
3. **Anexo "Páginas consultadas":** endereço e data/hora de acesso de cada preço do mapa (com link clicável).
4. **Anexo de prints:** **uma página por print** — cabeçalho com item, loja e preço, endereço, data/hora da captura, e a imagem da página embaixo.
5. **Justificativa (IN 65/2021) e Metodologia** — textos padrão no final.

Os prints entram no PDF a partir dos arquivos de imagem salvos no Passo 2 (o script aceita caminho de arquivo ou bytes). Se algum preço do mapa ficar sem print mesmo depois das 3 tentativas de reposição (Passo 2), o relatório segue sem aquele print e anota a falta — nunca invente um print.

### Passo 7 — Guardar o progresso (para retomar) e atualizar a memória de lojas

Salve o andamento num arquivo JSON ao lado do trabalho (ex.: `pesquisa_web_checkpoint.json`): itens, os já feitos, resultados e prints. A cada item concluído, atualize o arquivo. Se a sessão cair no meio, retome do checkpoint em vez de recomeçar — não pesquise de novo o que já foi coletado (o preço muda com o tempo; refazer tudo invalida os prints já tirados).

**Ao final da pesquisa, atualize a memória de lojas** (`~/workspace/pesquisa-precos-web-print/memoria-lojas.json`, formato em `references/memoria-lojas.md`): para cada loja visitada, some os preços encontrados e selecionados por categoria e as falhas (bloqueio, captcha, erro, login, sem produto), atualize a data do último sucesso e o motivo da última falha, e anote qualquer dica nova sobre a loja (ex.: onde fica o preço na página). A memória é o que faz a próxima pesquisa começar pelas lojas certas.

## Como escolher as lojas

- **Especializada primeiro (regra do Marcus, 09/12/2026):** para cada item, identifique a natureza dele e comece pelas lojas **ESPECIALIZADAS** nessa natureza — elas vendem o próprio produto, com preço visível e sem terceiro. Lojas **generalistas** (Casas Bahia, Extra, Ponto Frio, Americanas, Carrefour, Magazine Luiza e similares) **NÃO** são fonte principal para material especializado: a maioria do que vendem é de vendedores terceiros (marketplace), então não faz sentido procurar nelas. Só use uma generalista se **nenhuma especializada** tiver o item — e só se o produto for vendido e entregue pela própria loja. Lista-semente de especializadas por categoria (a memória cresce com o uso; lojas novas entram com 0 contagens e nota "ainda não testada"):
  - **Material elétrico:** Telhanorte, Leroy Merlin, C&C, Loja do Mecânico, Tenda, Dicico, Ferreira Costa, Obramax.
  - **Material de construção:** Telhanorte, Leroy Merlin, C&C, Tenda, Dicico, Ferreira Costa, Obramax.
  - **Material de escritório / papelaria:** Kalunga.
  - **Ferramentas:** Loja do Mecânico, Leroy Merlin, Telhanorte.
  - **Informática:** Kabum, Pichau, Terabyte.
- **Prefira:** lojas grandes e conhecidas e lojas oficiais da marca, que vendam direto e mostrem o preço sem login. O preço precisa ser verificável: qualquer pessoa que abrir o endereço tem que ver o mesmo produto e preço.
- **Descubra lojas novas pelo Firecrawl e pelo buscador:** o Firecrawl (método principal) e o DuckDuckGo/Google Shopping podem mostrar o produto em lojas que a busca interna não mostra — inclusive lojas especializadas que ainda não estão na memória. Anote a loja nova na memória (com 0 contagens e nota "descoberta via Firecrawl/buscador") e visite a página do produto dela. O Firecrawl e o buscador são só descoberta: o preço e o print vêm da página da loja.
- **Evite:** marketplaces (Amazon, Mercado Livre, Shopee, AliExpress e similares) — a pesquisa usa só lojas de varejo que vendem direto; anúncios patrocinados que parecem loja mas são páginas de captura, lojas sem CNPJ/reputação identificável, preços muito abaixo do mercado (provável golpe, erro ou produto diferente), e páginas que só mostram o preço depois de cadastro.
- **Variedade:** os 3 preços do item devem vir de **lojas distintas** — nunca 3 preços da mesma loja.
- **Nacional — só em reais (regra do Marcus, 10/12/2026):** só entram no mapa preços **em R$ de lojas brasileiras (.com.br)**. Preço em moeda estrangeira (dólar, euro) é **descartado, mesmo com conversão** — não se converte nem se anota como referência no mapa. Se só houver preço estrangeiro, o item fica sem preço brasileiro e o relatório diz isso.
- **Aprenda com o uso (memória de lojas):** a skill guarda em `~/workspace/pesquisa-precos-web-print/memoria-lojas.json` quais lojas já deram preço (e quais falharam) para cada natureza de item. Antes de pesquisar, comece pelas lojas que funcionaram para itens da mesma natureza — veja `references/memoria-lojas.md`. Depois de cada pesquisa, atualize a memória. Com o tempo, a pesquisa fica mais eficiente.

## Verificar antes de entregar

1. **Confira o PDF gerado:** abra (ou extraia o texto com `pdftotext`) e confira — número de páginas, todos os itens da lista, os preços do mapa iguais aos das páginas de item, os totais (média × quantidade) e o total geral.
2. **Confira os prints:** cada preço do mapa tem o seu print anexado? O print mostra o preço legível? A data/hora da captura está no print e bate com a tabela de páginas consultadas?
3. **Confira os endereços:** cada preço tem o endereço da página e a data/hora do acesso. Nenhum endereço inventado — só os que foram realmente visitados.
4. **Confira a caixa e os números:** título do relatório, valores em R$ com vírgula decimal, totais conferidos por recálculo. Gerar ≠ entregar; conferir ≠ opcional.
5. Se algum item ficou sem preço ou com menos de 3, o relatório sinaliza — não esconda a falta.

## O que NUNCA fazer

- **Nunca fazer login em site nenhum — e nunca pedir ao usuário que faça login.** Se uma loja pedir login, cadastro ou conta para mostrar o preço, pule-a e passe para a próxima. A pesquisa é totalmente automática: o usuário não intervém em nada.
- **Nunca começar por loja generalista quando o item é material especializado.** A generalista (Casas Bahia, Extra, Ponto Frio e similares) vende mostly de terceiros e raramente tem o item com preço próprio; comece sempre pela especializada da categoria. Generalista só entra se nenhuma especializada tiver o item.
- **Nunca tirar print da página de resultados do buscador ou do Google Shopping.** O print é sempre da página do produto no site da loja, com o preço visível e vendido pela própria loja. O buscador e o Google Shopping servem só para descobrir a loja e o link.
- **Nunca usar marketplaces** (Amazon, Mercado Livre, Shopee, AliExpress e similares). A pesquisa usa só lojas de varejo que vendem direto.
- **Nunca usar preço em moeda estrangeira, nem convertido.** Só vale preço em R$ de loja brasileira — preço em dólar/euro é descartado, sem conversão e sem entrar como referência no mapa (regra do Marcus, 10/12/2026).
- **Nunca inventar preço, loja, endereço ou print.** Sem página visitada, não há preço; sem print, não há prova — registre a falta.
- **Nunca usar o preço de outro produto** (vitrine, "compre junto", listagem) como se fosse o do item pedido.
- **Nunca considerar parcela como preço, nem preço riscado, nem oferta sem estoque.**
- **Nunca forçar a entrada num site que bloqueou** (não insista em requisições repetidas nem tente burlar bloqueio/CAPTCHA para extrair preço): registre o bloqueio e passe para a próxima loja. Esperar e tentar de novo depois é aceitável; insistir até bloquear é que não.
- **Nunca enviar nada a fornecedores ou lojas em nome do usuário** — esta skill só pesquisa e relata.
- **Nunca subir os prints ou o relatório para serviço externo** sem o usuário pedir.
- **Nunca colocar nome de órgão, pessoa, credencial ou dado privado no relatório** — o relatório é genérico.
- **Nunca prometer que o preço continua válido** — o preço é o da data/hora do acesso e pode mudar a qualquer momento; o relatório sempre traz a data/hora.

## Erros comuns

- **Preço da parcela como se fosse o preço do produto.** Ex.: "12x R$ 10,00" não é R$ 10,00 — é R$ 120,00 (ou preço à vista, se informado). Correção: use o valor à vista; se só houver parcela, multiplique e anote, ou descarte.
- **Preço riscado como preço de venda.** "De R$ 50 por R$ 30" — o preço é R$ 30. O R$ 50 não entra.
- **Produto parecido, não o pedido.** "Fita isolante 10m" quando o pedido era "19mm x 20m". Correção: confira nome, medida e embalagem antes de anotar; se for diferente, descarte ou anote como embalagem diferente (e o relatório avisa).
- **3 preços da mesma loja.** O mapa pede lojas distintas. Correção: busque outras lojas; se só houver uma, o item fica como insuficiente.
- **Print sem o preço visível.** O print cortou o preço ou a página ainda estava carregando. Correção: role até o preço, espere carregar e capture de novo.
- **Data/hora ausente.** Sem a data/hora do acesso, o preço não tem validade. Correção: registre sempre; o print leva a data/hora e a tabela também.
- **Pesquisar tudo de novo após uma queda.** Correção: retome do checkpoint; só pesquise o que faltava.

## Fechamento (resposta ao usuário)

Ao entregar, responda em pt-BR, curto: quantos itens foram pesquisados, quantos ficaram com 3+ preços, quantos ficaram sem preço (e por quê), o total geral (se houver quantidades) e onde está o PDF. Não recapitule os passos.

## Decisões registradas

1. **09/12/2026 — Nome e escopo.** `pesquisa-precos-web-print`: pesquisa de preços na internet com print como prova. Fluxo do Muse (navegador + print + PDF), diferente da aba Web Scraping do app, que usa robô (DDGS/Serper/Tavily + Playwright + HTML). A pedido do Marcus, que quer dar a lista de itens e receber o relatório com mapa e prints.
2. **09/12/2026 — 3 preços por item (padrão).** Igual ao relatório web do sistema (`PRECOS_POR_ITEM_PADRAO = 3`); a Cotação Rápida usa 5. O usuário pode pedir até 5.
3. **09/12/2026 — Print é a prova, não o enfeite.** Cada preço do mapa tem o seu print anexado, com data/hora. Sem print, o preço entra sem prova e o relatório anota a falta — nunca se inventa print.
4. **09/12/2026 — Cabeçalho neutro no PDF.** O layout segue o do sistema (azul/dourado), mas sem marca de órgão — skill genérica para o repositório público.
5. **09/12/2026 — Sem bloqueio forçado.** Site que bloqueia é registrado e pulado; não se insiste nem se burla bloqueio para extrair preço.
6. **09/12/2026 — Validação do PDF com prints.** Gerador testado com imagens de exemplo: 12 páginas (2 itens, 6 prints), A4 paisagem, 0 caracteres "?" — mapa, itens, fontes, prints, justificativa e metodologia conferidos por texto e por imagem.
7. **09/12/2026 — Regra de reposição.** Depois de descartar um preço (fora da faixa de ±30% ou embalagem diferente), tentar até 5 lojas a mais para substituí-lo antes de declarar o item insuficiente. O Marcus questionou: "qual é a regra para desistir depois que descartou um?" — não havia regra; esta é a regra. Teste de 09/12: fita e caneta ficaram com 2 preços porque o 3º estava fora da faixa e as demais lojas tentadas estavam bloqueadas/com erro/pedindo login.
8. **09/12/2026 — Memória de lojas.** A skill guarda em `~/workspace/pesquisa-precos-web-print/memoria-lojas.json` quais lojas funcionaram (e falharam) por natureza de item, e começa a próxima pesquisa pelas lojas que já deram preço para itens da mesma natureza. Ideia do Marcus: "as lojas que obtiveram sucesso servem de referência para pesquisar outros itens da mesma natureza". A memória é dado do usuário e não vai para o repositório público. Semente inicial: teste de 09/12 (12 lojas; 4 com sucesso — Kalunga, Telhanorte, Casas Bahia, Americanas; 8 com falha).
9. **09/12/2026 — Lojas especializadas primeiro.** O Marcus corrigiu: Casas Bahia, Extra e similares são lojas generalistas, não especializadas nos materiais — a maioria do que vendem é de terceiros, não faz sentido procurar nelas. A pesquisa começa pelas lojas especializadas na natureza do item (lista-semente por categoria em "Como escolher as lojas"); generalista só entra se nenhuma especializada tiver o item, e só com produto vendido/entregue pela própria loja. A memória de lojas passa a registrar o tipo da loja (especializada/generalista/marketplace) para ordenar a tentativa.
10. **09/12/2026 — Descoberta por buscador (DuckDuckGo + Google Shopping).** O teste v1.3 (especializadas) piorou na contagem (7 → 5 preços): a caneta perdeu o BIC da Americanas porque a busca interna da loja buscou só o modelo Pilot, e a Kalunga estava sem a resma avulsa online. O Marcus propôs pesquisar no DuckDuckGo e no Google Shopping para abrir os links dos produtos direto — o buscador acha o produto em lojas que a busca interna não mostra e descobre lojas novas. Regra: o buscador e o Google Shopping são só **descoberta** (loja + link); o preço e o print vêm sempre da página do produto no site da loja, vendido/entregue pela própria loja. Se o buscador bloquear ou não conectar, pular para a busca interna sem insistir.
11. **09/12/2026 — v1.4: Firecrawl keyless com termos de busca variados como método principal.** O Marcus aprovou ("atualiza a skill para essa estratégia aí"). O teste com 1 consulta fixa por item achou só 4 preços (fita 1, caneta 1, papel 2) em 99 s. Com 3 consultas variadas por item (ampla + específica + marca), achou 7 preços (fita 3, caneta 1, papel 3) em ~4 min. Com 5 consultas na caneta (incluindo a palavra solta e a marca), a caneta foi de 1 para 3 preços — os 3 itens ficaram com 3 preços cada (9 preços, ~5 min). O navegador (teste 4) achou 7 preços em 28 min. Regras novas: (a) várias consultas por item, nunca uma só fixa; (b) a cor não muda o preço — outra cor do mesmo modelo vale como referência, e o relatório anota a cor; (c) não misturar produtos diferentes nos termos (caneta esferográfica ≠ marcador de quadro branco); (d) verificar cada preço no texto da página (estoque, embalagem, produto certo) antes de usar; (e) o print vem do navegador, não do Firecrawl. O Firecrawl keyless não precisa de conta nem gasta os créditos da conta gratuita (1.000/mês, 1 por página, 2 por 10 resultados de busca; a conta do Marcus está zerada até 26/12/2026 e o "Smart Upgrade" para o Hobby US$ 19/mês NÃO está ativado). **A aba Web Scraping do AtaCotada NÃO é usada** — o Marcus decidiu em 09/12/2026 ("esquece o AtaCotada"): o método é só Firecrawl + navegador. (A aba foi testada no mesmo dia e achou a fita mais barata, Santec R$ 4,51, mas trazia preço de página de categoria com confiança baixa e produto errado; por decisão do Marcus, fica fora da skill.)
12. **09/12/2026 — v1.5: regra de reposição do print.** O Marcus propôs ("se algum desses preços não abrir para você tirar o print, tem como você descartar esse preço e buscar outro preço com o Firecrawl... até três vezes, porque o ideal é que tenha o print") e aprovou o teste ("Vale a pena sim. Se não gasta muito, então vale a pena. Testa aí"). Regra: se a página de um preço do mapa não abrir para o print, descarte o preço, busque outro com o Firecrawl e tente o print do novo — até 3 tentativas por preço descartado; se não conseguir, o item fica com menos de 3 preços e o relatório diz isso. Teste aplicado no mesmo dia: a fita da Marmota (R$ 8,37) foi descartada (site fora do ar, sem print); o Firecrawl achou 22 URLs novas em ~50 s, mas 10 páginas raspadas não devolveram preço no texto (preço por JavaScript); o navegador leu o preço na tela da Telhanorte (fita Imperial branca 18mm x 10m, R$ 6,32 no Pix) e tirou o print em <1 min. Tempo total do teste de reposição: ~2 min (Firecrawl) + <1 min (navegador) + regeneração do PDF. A reposição funcionou na 1ª tentativa e o relatório final ficou com os 9 preços, todos com print.
13. **10/12/2026 — Só produtos vendidos em reais (v1.6).** O Marcus determinou ("mas tem que ta em reais, em site brasileiro" e "atualize a skill para só pegar produtos vendidos em reais"): só entram no mapa preços em R$ de lojas brasileiras (.com.br). Preço em moeda estrangeira é descartado, sem conversão e sem entrar como referência. Aplicado na pesquisa da Sovol SV07 (10/12/2026): o preço da Creality oficial (US$ 279,00) foi excluído do mapa por ser em dólar; o mapa ficou só com preços BRL brasileiros.

## Padrão mínimo de documento (obrigatório)

Todo relatório em PDF segue o padrão mínimo: título, caixa padronizada, valores em R$ com vírgula decimal, totais presentes e conferidos por recálculo antes de entregar. Gerar ≠ entregar; conferir ≠ opcional.
