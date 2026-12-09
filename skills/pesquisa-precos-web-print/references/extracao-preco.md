# Extração do preço e escolha das lojas

> Sumário: como extrair o preço de uma página de loja (ordem de confiança), o que nunca vale como preço, como conferir nome/medida/embalagem, e como escolher as lojas. Baseado no método da aba Web Scraping do sistema (web_precos.py / memoria_lojas.py), adaptado para leitura pelo navegador do Muse.

## Ordem de confiança do preço

Leia o preço como ele aparece na tela, nesta ordem (do mais ao menos confiável):

1. **Dados estruturados da página (schema.org / JSON-LD)** — a oferta do produto, em estoque. É o preço que a própria loja declara para os buscadores. Se houver várias ofertas, vale a mais barata **em estoque**.
2. **Metadados** — `product:price:amount`, `og:price:amount`, `itemprop="price"`.
3. **Preço no texto visível da página** — vale só se for claramente o preço do produto pedido. Confiança baixa: anote a origem como "texto da página".

Em página de **busca/listagem** da loja (vários produtos na tela), só vale o produto da lista que cita o item pedido — nunca a mediana dos valores da página inteira (ela mistura produtos, filtros de faixa de preço e frete).

## O que NUNCA vale como preço

- **Parcela:** "12x R$ 10,00" não é R$ 10,00. Vale o valor à vista; se só houver parcela, o preço é 12 × 10 = R$ 120,00 (anote que foi calculado) — ou descarte.
- **Preço riscado:** "De R$ 50 por R$ 30" — o preço é R$ 30. O valor riscado não entra.
- **Oferta sem estoque:** produto esgotado não tem preço válido.
- **Preço de outro produto:** vitrine, "compre junto", "quem viu também comprou" — não é o item pedido.
- **Frete:** frete não é preço do produto.
- **Preço escondido:** loja que pede CEP, login ou cadastro para mostrar o preço — registre "preço não exibido" e passe para a próxima loja. Não invente o valor.
- **Preço em moeda estrangeira sem conversão:** se só houver dólar/euro, converta com a cotação do dia e anote cotação e data — nunca apresente o valor estrangeiro como se fosse real.

## Conferência do nome, da medida e da embalagem

Antes de anotar o preço, confira na página:
- **Nome:** o produto anunciado é o item pedido? Use sinônimos e nomes usuais de mercado (ex.: "caneta piloto" = marcador para quadro branco; "fita isolante" pode ser "fita isolante elétrica"). Se o nome não bate, descarte.
- **Medida/embalagem:** a embalagem anunciada é a pedida (ex.: caixa com 50 unidades, rolo de 20 m, pacote de 1 kg)? Preço de embalagem diferente só entra para completar, se faltar preço da embalagem igual — e o relatório avisa ("ATENÇÃO: preço(s) de embalagem diferente da pedida").
- **Quantidade por embalagem:** anote a que foi cotada (ex.: "CX c/ 50"), para o mapa não misturar unidade com caixa.

## Escolha das lojas

- **Prefira:** lojas grandes e conhecidas, lojas oficiais da marca, marketplaces com o vendedor identificado e avaliado. O preço precisa ser verificável: qualquer pessoa que abrir o endereço tem que ver o mesmo produto e preço.
- **Evite:** anúncios patrocinados que parecem loja mas são páginas de captura; lojas sem CNPJ/reputação identificável; preços muito abaixo do mercado (provável golpe, erro ou produto diferente); páginas que só mostram o preço depois de cadastro.
- **Variedade:** os 3 preços do item devem vir de **lojas distintas** — nunca 3 preços da mesma loja.
- **Nacional:** para itens em pt-BR, prefira lojas brasileiras (.com.br) e preços em R$.
- **Busca dentro da loja:** se a busca geral não trouxer a loja que o usuário quer, busque dentro do site da loja (campo de busca interno) pelo item.
- **Aprenda com o uso:** anote quais lojas funcionaram bem (preço visível, página estável) e quais bloquearam ou esconderam o preço. Na próxima pesquisa, comece pelas que funcionaram; pule as que falharam repetidas vezes.

## Bloqueios e limites (como agir)

- **Site bloqueou (erro, 403, 429, CAPTCHA):** registre o bloqueio e passe para a próxima loja. Não insista com requisições repetidas — insistir só prolonga o bloqueio. Esperar e tentar de novo depois é aceitável.
- **Buscador sem resposta:** tente outra frase de busca; se persistir, registre e siga. Não trave a pesquisa num item só.
- **Página lenta ou que não carrega:** abandone após um tempo razoável (2 min por página, no máximo) e passe para a próxima.
- **Print sem o preço visível:** role até o preço, espere carregar e capture de novo. Se não for possível, o preço entra sem print e o relatório anota a falta.

## Seleção dos preços (resumo)

- Até **3 preços por item** (padrão; no máximo 5 se o usuário pedir), de lojas distintas, a até **30% da média**.
- Remoção de outliers: fora de 0,3×–3× a mediana, mais IQR. Anote quantos saíram e a faixa válida.
- Preço de referência = **média dos selecionados**. Estatísticas (mínimo, mediana, máximo, desvio, CV) sobre os selecionados.
- Situação: `ok` (3+), `insuficiente` (1–2), `sem páginas` (0), `sem preços` (sem conjunto coerente).
