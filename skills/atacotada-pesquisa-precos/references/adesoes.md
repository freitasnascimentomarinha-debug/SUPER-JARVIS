# Adesões (carona em Ata de Registro de Preços)

## O que é

A adesão ("carona") permite que um órgão que **não** participou do pregão use uma Ata de Registro de Preços (ARP) de outro órgão, comprando o mesmo item, pelo mesmo preço, do mesmo fornecedor. Base legal: **Lei 14.133/2021, art. 86**.

## Regras

- **Limite por órgão: 50% do quantitativo registrado** na ata (Lei 14.133/2021, art. 86, §4º). Se a ata registrou 100 unidades, um órgão só pode aderir a até 50.
- **A adesão só vale se for vantajosa:** o preço da ata precisa estar abaixo do preço de referência da pesquisa de preços. Se a ata for mais cara, a adesão não se justifica.
- **O órgão gerenciador da ata precisa ser consultado** e o **fornecedor precisa aceitar** fornecer nas condições da ata.
- A adesão precisa de **ofício formal** ao órgão gerenciador — e o ofício só é enviado com aprovação do usuário.

## Como encontrar atas com saldo

```bash
python3 scripts/buscar_atas.py --pdm 7592 --referencia 10.01
python3 scripts/buscar_atas.py --catmat 416146 --referencia 8.50
python3 scripts/buscar_atas.py --cnpj 33000167000101 --referencia 10.01
```

O script devolve, por ata: número da ata, item, preço registrado, quantidade registrada, saldo, **limite por órgão (50%)**, fornecedor e a análise de vantagem (preço da ata × preço de referência).

## Estado da API (verificado em 09/12/2026)

**O módulo de ARP do Compras.gov.br está devolvendo HTTP 404** em todas as rotas testadas (`1_consultarARP`, `2_consultarARPItem`, `3_consultarUnidadesItem`, `5_consultarAdesoesItem`) — a mesma falha de assinatura que atingiu o módulo de preços em jul/ago de 2026. Por isso o script:

1. tenta a API de ARP e relata o resultado;
2. quando a API falha, usa o **fallback do PNCP** (as atas são publicadas lá: `https://pncp.gov.br/api/search/?q=<termo>&tipos_documento=ata`);
3. avisa que a API está fora do ar e que é preciso re-testá-la depois.

**Não conclua que não há ata só porque a API falhou** — use o fallback do PNCP e, se preciso, o site do Compras.gov.br.

## Rotas da API de ARP (para quando voltar)

| Rota | Para quê |
|---|---|
| `modulo-arp/1_consultarARP?codigoUnidadeGerenciadora=<UASG>&pagina=1&tamanhoPagina=100` | Atas de um órgão gerenciador |
| `modulo-arp/2_consultarARPItem?codigoPdm=<PDM>&pagina=1&tamanhoPagina=100` | Itens de ata por família PDM |
| `modulo-arp/2_consultarARPItem?niFornecedor=<CNPJ>&dataVigenciaInicialMin=<AAAA-MM-DD>&dataVigenciaInicialMax=<AAAA-MM-DD>` | Itens de ata de um fornecedor |
| `modulo-arp/3_consultarUnidadesItem?numeroAta=<n>&unidadeGerenciadora=<UASG>` | Saldos por unidade da ata |
| `modulo-arp/4_consultarEmpenhosSaldoItem?numeroAta=<n>&unidadeGerenciadora=<UASG>` | Empenhos e saldo do item |
| `modulo-arp/5_consultarAdesoesItem?numeroAta=<n>&unidadeGerenciadora=<UASG>` | Adesões já aprovadas para o item |

## O que entregar ao usuário

- A lista de atas com saldo (ata, item, preço, saldo, limite de 50%).
- A análise de vantagem: preço da ata × preço de referência, com a conclusão (vantajosa ou não).
- Se o usuário aprovar, o **ofício de adesão** (modelo em `references/babilaca-documentos.md`, peça "Ofício de adesão a ARP") — **nunca envie sem aprovação**.
