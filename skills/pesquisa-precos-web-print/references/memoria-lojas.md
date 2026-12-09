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
- **`categorias`**: a lista é aberta — crie uma categoria nova quando o item não caber em
  nenhuma existente (ex.: "informática", "limpeza", "copa e cozinha"). Use sempre o mesmo
  nome de categoria para itens da mesma natureza.

## Como usar (antes de pesquisar)

1. Leia `memoria-lojas.json`.
2. Para cada item, identifique a **natureza** (categoria): ex. fita isolante → "material
   elétrico"; caneta e papel → "material de escritório" / "papelaria".
3. **Comece pelas lojas com `selecionados > 0` nessa categoria**, ordenadas por
   (a) mais selecionados, (b) sucesso mais recente. Essas são as primeiras a visitar.
4. Depois, se ainda faltar preço, tente lojas que já deram preço em **outras** categorias
   (elas funcionam, só não foram testadas nessa natureza).
5. **Por último**, tente lojas novas (sem registro) ou com falhas antigas. Lojas com falha
   recente (captcha, login, erro) ficam no fim da fila — tente de novo só depois de um
   tempo, sem insistir. Loja que pede login **nunca** é tentada de novo enquanto pedir login.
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
