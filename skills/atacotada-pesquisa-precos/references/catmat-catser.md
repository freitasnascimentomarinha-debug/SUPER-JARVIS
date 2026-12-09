# CATMAT / CATSERV — sugerir o código pela descrição

## O que são

- **CATMAT** (Catálogo de Materiais): código de um item de material específico (ex.: CATMAT 416146, uma fita isolante específica). Cada CATMAT pertence a uma família **PDM** (ex.: PDM 7592 = "FITA ISOLANTE ELÉTRICA").
- **CATSER** (Catálogo de Serviços): o equivalente para serviços.
- **PDM** (Padrão Descritivo de Material): a família. A consulta de preços por PDM traz todos os itens da família; a consulta por CATMAT traz só aquele item — e devolve 0 registros para muitos códigos.

## Como sugerir o código

1. **Descubra a família PDM.** A API pública **não** faz busca por descrição (o parâmetro `descricaoItem` devolve 0 resultados mesmo para descrições exatas — verificado em 09/12/2026). Para descobrir o PDM a partir de uma descrição:
   - use o **catálogo local** do repositório do aplicativo (`catalogo_pdm.json` e `catalogo_catmat.csv.gz`, na pasta do projeto de Adesões) e procure a descrição nele; ou
   - use o site do Compras.gov.br (catálogo) e busque a descrição lá; ou
   - pergunte ao usuário — ele costuma saber a família do item que compra sempre.
2. **Liste os itens da família** pela API pública (sem chave):
   ```
   GET https://dadosabertos.compras.gov.br/modulo-material/4_consultarItemMaterial?codigoPdm=<PDM>&pagina=1&tamanhoPagina=500
   ```
   (Pagine com `pagina` até `totalPaginas`.)
3. **Ranqueie por similaridade** da descrição do item com a descrição pedida. O script `scripts/sugerir_catmat.py` faz isso:
   ```bash
   python3 scripts/sugerir_catmat.py --pdm 7592 --descricao "fita isolante eletrica 19mm x 20m"
   ```
   A similaridade combina sobreposição de palavras (peso 60%) com `SequenceMatcher` (peso 40%), ignorando acentos e maiúsculas/minúsculas.
4. **Aplique os limiares do sistema:**
   - **≥70% = alta confiança** — pode usar o código.
   - **45–70% = revisar** — mostre a lista ao usuário e deixe ele escolher.
   - **Abaixo de 45% = descartar.**
5. **Para detalhar um código:** `python3 scripts/sugerir_catmat.py --codigo 416146`.

## Limiares de aceitação na pesquisa de preços

- **Materiais:** o CATMAT entra na Cotação Rápida com similaridade **≥75%**.
- **Serviços:** o CATSER entra com similaridade **≥65%**.
- **Cotação Direta:** o item casa com o fornecedor a partir de **≥70%**.

## Serviços (CATSER)

O fluxo é o mesmo, mas a consulta de preço usa outra rota, cuja assinatura **não** mudou:
```
GET https://dadosabertos.compras.gov.br/modulo-pesquisa-preco/3_consultarServico?codigoItemCatalogo=<CATSER>&dataCompraInicio=<AAAA-MM-DD>&dataCompraFim=<AAAA-MM-DD>&tamanhoPagina=500
```

## Detalhe de um PDM

```
GET https://dadosabertos.compras.gov.br/modulo-material/3_consultarPdmMaterial?codigoPdm=<PDM>&pagina=1&tamanhoPagina=10
```
Devolve a descrição da família, o grupo e a classe (ex.: PDM 7592, grupo 59, classe 5970).
