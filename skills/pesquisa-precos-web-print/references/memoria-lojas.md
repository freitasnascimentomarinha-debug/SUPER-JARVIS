# Memória de lojas — como a skill aprende com o uso

## O que é

A skill guarda, num arquivo JSON, quais lojas já deram preço (e quais falharam) para itens
de cada natureza. Na próxima pesquisa, ela **começa pelas lojas que já funcionaram para
itens da mesma natureza**, antes de tentar outros sites. Com o tempo, a pesquisa fica
mais rápida e mais certeira — e não perde tempo com loja que vive bloqueando ou pedindo login.

## Onde fica

`~/workspace/pesquisa-precos-web-print/memoria-lojas.json`

- É um arquivo de **dados do usuário**, não da skill: ele **não** vai para o repositório
  público e **não** é apagado quando a skill é atualizada.
- Se o arquivo não existir (primeira pesquisa), comece com a memória vazia e crie o
  arquivo ao final da primeira pesquisa.
- Se o arquivo existir mas estiver vazio ou corrompido, recomece do zero e anote a
  reconstrução no relatório — nunca trave a pesquisa por causa da memória.

## Formato

```json
{
  "atualizado_em": "2026-12-09",
  "categorias": ["material elétrico", "material de escritório", "papelaria", "..."],
  "lojas": {
    "kalunga.com.br": {
      "nome": "Kalunga",
      "total_encontrados": 3,
      "total_selecionados": 3,
      "total_falhas": 0,
      "motivo_falha": null,
      "observacao": "Preço visível sem login. Na página do produto, o preço fica ABAIXO da imagem — rolar até o preço antes do print.",
      "categorias": {
        "material elétrico": {
          "encontrados": 1, "selecionados": 1, "falhas": 0,
          "ultimo_sucesso": "2026-12-09"
        }
      }
    }
  }
}
```

- **`encontrados`**: preços que a loja mostrou para a categoria (mesmo os descartados depois).
- **`selecionados`**: preços que entraram no mapa (dentro da faixa e com a embalagem certa).
- **`falhas`**: vezes em que a loja não deu preço (bloqueio, captcha, erro, login, sem produto).
- **`motivo_falha`**: o motivo da última falha (ex.: "captcha", "login (HTTP 401)", "erro ao carregar", "sem produto na busca").
- **`observacao`**: dica prática sobre a loja (onde fica o preço na página, se vende por terceiros, etc.).
- **`tipo`**: `"especializada"`, `"generalista"` ou `"marketplace"`. A loja especializada vende o próprio produto na categoria (ex.: Telhanorte em material elétrico, Kalunga em papelaria). A generalista vende de tudo e mostly de terceiros (ex.: Casas Bahia, Extra, Ponto Frio). Marketplace nunca é usado (registrado só para não tentar de novo).
- **`categorias`**: a lista é aberta — crie uma categoria nova quando o item não caber em
  nenhuma existente (ex.: "informática", "limpeza", "copa e cozinha"). Use sempre o mesmo
  nome de categoria para itens da mesma natureza.

## Lojas especializadas por categoria (lista-semente, v1.2)

A pesquisa começa pela especializada da natureza do item. Lista-semente (a memória
cresce com o uso; lojas novas entram com 0 contagens e nota "ainda não testada"):

- **Material elétrico:** Telhanorte, Leroy Merlin, C&C, Loja do Mecânico, Tenda, Dicico, Ferreira Costa, Obramax.
- **Material de construção:** Telhanorte, Leroy Merlin, C&C, Tenda, Dicico, Ferreira Costa, Obramax.
- **Material de escritório / papelaria:** Kalunga.
- **Ferramentas:** Loja do Mecânico, Leroy Merlin, Telhanorte.
- **Informática:** Kabum, Pichau, Terabyte.

Lojas generalistas (Casas Bahia, Extra, Ponto Frio, Americanas, Carrefour, Magazine Luiza)
só entram se nenhuma especializada tiver o item — e só com produto vendido e entregue
pela própria loja.

## Como usar (antes de pesquisar)

1. Leia `memoria-lojas.json`.
2. Para cada item, identifique a **natureza** (categoria): ex. fita isolante → "material
   elétrico"; caneta e papel → "material de escritório" / "papelaria".
3. **Comece pelas lojas ESPECIALIZADAS nessa categoria** (`tipo: "especializada"`),
   ordenadas por (a) mais selecionados, (b) sucesso mais recente. Essas são as primeiras
   a visitar. Especializadas novas (0 contagens, nota "ainda não testada") entram logo
   depois das que já deram preço.
4. Depois, se ainda faltar preço, tente **generalistas** que já deram preço nessa
   categoria (só com produto vendido e entregue pela própria loja).
5. **Por último**, tente lojas que funcionaram em **outras** categorias e lojas novas.
   Lojas com falha recente (captcha, login, erro) ficam no fim da fila — tente de novo
   só depois de um tempo, sem insistir. Loja que pede login **nunca** é tentada de novo
   enquanto pedir login.
6. Marketplaces (Amazon, Mercado Livre, Shopee, AliExpress) **nunca** entram na lista,
   mesmo que apareçam na memória — estão registrados só para não tentar de novo.

## Como atualizar (depois de pesquisar)

Ao final de cada pesquisa, atualize o arquivo:
1. Para cada loja visitada, some `encontrados` e `selecionados` por categoria, e `falhas`
   quando ela não der preço.
2. Atualize `ultimo_sucesso` (data de hoje) quando a loja der um preço selecionado.
3. Atualize `motivo_falha` e `observacao` quando houver algo novo (ex.: a loja mudou o
   lugar do preço na página, ou passou a pedir login).
4. Atualize `atualizado_em` com a data de hoje.
5. Se uma loja que falhava voltar a funcionar, zere o peso da falha antiga: o que vale é
   o comportamento **recente** (últimas pesquisas), não o histórico antigo.

## O que a memória NÃO faz

- Não guarda preços (o preço muda; só a loja e o comportamento dela são memória).
- Não guarda prints nem relatórios (esses ficam com o trabalho de cada pesquisa).
- Não decide sozinha: se a loja que sempre funcionou falhar, a skill tenta as próximas
  da fila — a memória ordena a tentativa, não dispensa a verificação.
