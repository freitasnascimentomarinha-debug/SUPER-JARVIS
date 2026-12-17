# Adesões (carona em Ata de Registro de Preços) — fluxo do sistema

## O que é

A adesão ("carona") permite que um órgão que **não** participou do pregão use uma
Ata de Registro de Preços (ARP) de outro órgão, comprando o mesmo item, pelo mesmo
preço, do mesmo fornecedor. Base legal: **Lei 14.133/2021, art. 86**.

**Regra de uso:** pesquisa de adesão/cotação pública é feita **pelo sistema
AtaCotada** (esta skill reproduz o fluxo da página de Adesões do sistema) —
não improvisar por outro meio. Mapa completo das APIs: `references/apis-sistema.md`.

## Regras

- **Limite por órgão: 50% do quantitativo registrado** (art. 86, §4º); no total das
  adesões, até o **dobro** do quantitativo de cada item (§5º). Na API, o teto por
  órgão aparece como `maximoAdesao` (item) e `qtdLimiteAdesao` (saldo).
- **Só vale se for vantajosa:** preço da ata abaixo do preço de referência.
- **Gerenciador consultado + fornecedor aceita** (`aceitaAdesao` na API é o aceite
  genérico da ata; o aceite concreto é consultado no processo).
- Órgão federal **não adere a ata estadual/municipal** (art. 86, §8º) — por isso o
  filtro de esfera federal vem ligado por padrão no sistema.
- Ofício formal ao gerenciador — **só enviar com aprovação do usuário**.
- Após autorização, efetivar em até 90 dias, dentro da vigência.

## Como o sistema busca (página de Adesões, auditado em 17/12/2026)

1. **Descobrir o código:** descrição → PDM pelo catálogo local
   (`catalogo_pdm.json`); serviço → código do item (CATSER). Exemplos de PDM:
   COMPUTADOR 5521, MICROCOMPUTADOR 6661/14176, NOTEBOOK 8435,
   MICROCOMPUTADOR PESSOAL NOTEBOOK 9726.
2. **Buscar itens de ata:**
   `GET https://dadosabertos.compras.gov.br/modulo-arp/2_consultarARPItem`
   com `codigoPdm` (material) ou `codigoItem` (serviço),
   `dataVigenciaInicialMin/Max` = últimos **360 dias**, `tamanhoPagina=100`,
   paginando até `paginasRestantes` acabar (concorrência baixa, timeout longo:
   a API é lenta). Contagem rápida = mesma chamada com `tamanhoPagina=10` e
   leitura de `totalRegistros`.
3. **Filtrar:** descartar `maximoAdesao == 0`; conferir `dataVigenciaFinal >= hoje`;
   opcional "somente esfera federal" (`esfera_uasg.json`: UASG → `F`);
   opcional UF da **unidade gerenciadora** (`uasgs.json`: UASG → `siglaUf`) —
   é o filtro do mapa do sistema, **não** é área de entrega.
4. **Saldo por item:** `modulo-arp/3_consultarUnidadesItem?numeroAta=&
   unidadeGerenciadora=&numeroItem=` — ler a linha `tipoUnidade=GERENCIADORA`:
   `saldoAdesoes`, `qtdLimiteAdesao`, `aceitaAdesao`, `quantidadeRegistrada`.
   Se voltar vazio, tentar `numeroAta` sem zeros à esquerda.
5. **Adesões já aprovadas:** `modulo-arp/5_consultarAdesoesItem` (mesmos
   parâmetros, `tamanhoPagina=100`); **404 = nenhuma adesão** (lista vazia).
6. **Outros itens da mesma ata:** `modulo-arp/2.1_consultarARPItem_Id?
   numeroControlePncpAta=<id>`.
7. **Documentos/links:** página da ata `https://pncp.gov.br/app/atas/<numeroControlePncpAta>`;
   arquivos (download direto no campo `url`):
   `https://pncp.gov.br/pncp-api/v1/orgaos/<cnpj>/compras/<ano>/<seq>/atas/<seqAta>/arquivos`.
8. **SICAF do fornecedor:** `modulo-fornecedor/1_consultarFornecedor?cnpj=&ativo=true`.
9. **Cesta → ofício:** agrupar itens por ata (um ofício por gerenciador), análise
   de vantajosidade contra o preço de referência, ofício só com aprovação.

Pelo script da skill (mesmo fluxo):

```bash
python3 scripts/buscar_atas.py --pdm 6661 --uf RJ --federal --dados-sistema <pasta-dos-json-do-sistema> --referencia 3000 --saida atas.json
python3 scripts/buscar_atas.py --pdm 8435 --janela-dias 900   # inclui prorrogadas
```

## Armadilhas verificadas

- **Janela de 360 dias esconde ata prorrogada:** o filtro é pela vigência
  *inicial*. Ata antiga prorrogada (inicial há >360 dias, final no futuro) não
  aparece na busca padrão — amplie a janela (`--janela-dias 900`) e confira
  `dataVigenciaFinal`. Caso real (17/12/2026): ata nacional de notebook vigente
  até 2027 por prorrogação não apareceu na janela padrão.
- **UF ≠ área de entrega:** o filtro é a UF do gerenciador. Ata nacional gerenciada
  em outro estado pode entregar no seu estado; ata do seu estado pode restringir
  entrega. Confirmar condições no edital/ata (documentos no PNCP).
- **Saldo é por item**, não por ata; `maximoAdesao` é o teto teórico, o saldo real
  é `saldoAdesoes`.
- **API lenta/instável:** `modulo-arp` devolveu 404 em 09/12/2026 e voltou (200,
  lento, timeouts intermitentes) em 17/12/2026. Timeout ≥90 s, retries, e nunca
  concluir "não há ata" por falha de API — fallback: busca do PNCP
  (`api/search/?q=<termo>&tipos_documento=ata`) e página do gerenciador.
- Preço muito abaixo do mercado em item de computador costuma ser acessório/
  serviço correlato ou erro de cadastro — ler `descricaoItem` antes de indicar.

## O que entregar ao usuário

- Lista de atas vigentes com saldo: ata, item, gerenciadora/UF, fornecedor, preço,
  `maximoAdesao`, `saldoAdesoes`, vigência final e **link clicável** (página da ata
  no PNCP e, quando houver, download direto do arquivo da ata).
- Análise de vantagem (preço da ata × referência) e o passo a passo da adesão.
- Relatório em PDF no visual do sistema (cabeçalho azul-marinho, faixa dourada,
  tabelas) quando pedido; conferir com `pdftotext` e validar os links.
- Ofício de adesão só com aprovação — **nunca enviar sem aprovação**.
