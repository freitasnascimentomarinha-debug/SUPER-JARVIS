---
name: pesquisa-web-orcamentos
description: "Gera o Mapa Comparativo de Orçamentos (.xlsx) em dois modos: (1) Pesquisa Web — dado uma lista de itens, busca na internet até 3 orçamentos por item de fornecedores distintos, com limite de tentativas antes de pular para o próximo item; (2) ZIP de PDFs — dado um arquivo .zip contendo orçamentos em PDF, extrai os dados apenas dos orçamentos presentes no pacote. Sempre use esta skill quando o usuário pedir para 'pesquisar preços na internet', 'cotar itens online', 'fazer mapa comparativo a partir de PDFs', enviar um .zip com orçamentos em PDF, ou pedir uma planilha de cotação com endereço eletrônico da fonte, data de extração, e descrição sem marca conforme a Lei 14.133/2021. Não confundir com a skill pesquisa-precos-navais, que processa e-mails .eml em pacote .tgz — esta skill trata de busca web e PDFs avulsos em .zip."
---

# Pesquisa Web de Orçamentos + Mapa Comparativo

Gera o Mapa Comparativo de Orçamentos em dois modos de entrada. Em ambos, o
entregável final é o mesmo layout de planilha (ver `references/layout.md`),
construído sempre pelo script `scripts/build_mapa.py`.

## Modo A — Pesquisa Web

**Entrada**: lista de itens (nome/especificação, pode incluir marca de
referência informada pelo usuário só para orientar a busca — nunca vai para a
planilha final).

Para cada item, na ordem da lista:

1. Pesquise na web o item por até **3 tentativas de busca com termos
   diferentes** (ex.: nome técnico, código/PI se houver, sinônimo comercial).
   Se depois de 3 tentativas nenhum fornecedor for localizado, marque o item
   como não encontrado (0/3) e **siga para o próximo item** — nunca trave o
   processo em um item difícil.
2. Priorize sites de fornecedores/distribuidores diretos. NÃO utilize
   marketplaces (Mercado Livre, Shopee, Amazon, Magalu Marketplace, OLX
   etc.), mesmo que apareçam bem posicionados na busca.
3. Pare de buscar por aquele item assim que tiver **3 orçamentos de empresas
   distintas** (não repita fornecedor).
4. Para cada orçamento encontrado, registre:
   - `empresa`: razão social ou nome comercial do fornecedor
   - `url`: endereço eletrônico exato da página onde o preço foi visto
   - `data_extracao`: data de hoje, formato `DD/MM/AAAA`
   - `preco_unitario`: valor numérico (sem "R$", sem separador de milhar)
5. Redija `descricao_tr` **sem citar marca**, no padrão da Lei nº
   14.133/2021: `"<descrição técnica objetiva> — SUPERIOR OU IGUAL A
   referência <marca/modelo encontrado no mercado> OU EQUIVALENTE"`. Use a
   marca/modelo do orçamento de melhor especificação encontrado como a
   "referência de mercado" citada — isso é permitido pela lei (parâmetro de
   qualidade), o que não pode é exigir exclusivamente aquela marca.
6. Deixe `quantidade` em branco (`null`) a menos que o usuário já tenha
   informado a quantidade de cada item na lista original.

Monte um JSON no schema de `scripts/build_mapa.py` (ver docstring do script)
com todos os itens processados e rode:

```bash
python3 scripts/build_mapa.py itens.json Mapa_Comparativo_Web.xlsx
python3 /mnt/skills/public/xlsx/scripts/recalc.py Mapa_Comparativo_Web.xlsx
```

Confirme `status: success` e `total_errors: 0` antes de entregar. Ao final,
informe ao usuário quantos itens ficaram 3/3, 1-2/3, e 0/3, para que ele saiba
quais exigem pesquisa manual complementar.

## Modo B — ZIP de PDFs de orçamentos

**Entrada**: `.zip` contendo um ou mais PDFs de orçamentos de fornecedores.

1. Descompacte o pacote:
   ```bash
   mkdir -p work/pdfs && unzip -o pacote.zip -d work/pdfs
   ```
2. Para cada PDF, extraia texto com `pdftotext -layout` (ver
   `/mnt/skills/public/pdf-reading/SKILL.md`; se for PDF escaneado, use OCR).
3. Identifique fornecedor (razão social, geralmente no cabeçalho/rodapé do
   PDF), itens cotados, preço unitário e quantidade cotada por item.
4. **Trabalhe apenas com os orçamentos presentes no ZIP** — não pesquise na
   web neste modo. Se um item tiver menos de 3 PDFs cotando, o mapa reflete
   isso (`X/3`), sem completar com pesquisa externa.
5. Como não há "endereço eletrônico" real neste modo, use o nome do arquivo
   PDF de origem no campo `url` (ex.: `arquivo: cotacao_fornecedorA.pdf`), e a
   data do PDF (ou de hoje, se ausente) em `data_extracao`.
6. Redija `descricao_tr` no mesmo padrão da Lei 14.133/2021 do Modo A,
   baseando-se na descrição do item tal como consta nos PDFs.
7. Monte o JSON e rode o mesmo `build_mapa.py` + `recalc.py` do Modo A.

## Entrega

Copie o `.xlsx` final para `/mnt/user-data/outputs/` e use `present_files`.
Nomeie como `Mapa_Comparativo_<PROCESSO_ou_data>.xlsx` se o usuário informar
um número de processo; caso contrário, `Mapa_Comparativo_Orcamentos.xlsx`.

## Regras fixas (não alterar sem o usuário pedir)

- Sempre no máximo **3 orçamentos por item**, sempre de empresas distintas.
- Sempre **3 tentativas de busca** por item antes de pular (Modo A).
- Sempre grava fórmulas de Excel (nunca valor fixo calculado em Python) nas
  colunas de Preço Total, Menor Preço e Contador — ver
  `references/layout.md`.
- Nunca escreva nome de marca na coluna de descrição fora do padrão "SUPERIOR
  OU IGUAL A ... OU EQUIVALENTE".
- Nunca usar como fonte de orçamento sites de marketplace (Mercado Livre,
  Shopee, Amazon Marketplace, Magalu Marketplace, OLX e afins), pois neles
  o preço é definido por vendedores terceiros e não pela própria loja.
  Priorize sempre o site oficial do fabricante ou de uma loja/distribuidor
  que venda diretamente (ex.: Kalunga, KaBuM!, Pichau, Casas Bahia,
  fornecedores industriais). Se um marketplace aparecer nos resultados de
  busca, pule para o próximo resultado.
