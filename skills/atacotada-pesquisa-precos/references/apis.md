# APIs públicas usadas pela skill (todas sem chave)

Mapa completo auditado do sistema (páginas × APIs, parâmetros e campos): `references/apis-sistema.md`.

Todas as APIs abaixo são públicas, gratuitas e **não precisam de chave, token ou login**. Se alguma pedir credencial, você está no endereço errado.

## Compras.gov.br — Dados Abertos

Base: `https://dadosabertos.compras.gov.br/`

| Módulo | Rota | Para quê |
|---|---|---|
| Pesquisa de preço | `modulo-pesquisa-preco/1_consultarMaterial?tipo=codigoPdm&codigo=<PDM>&dataCompraInicio=<AAAA-MM-DD>&dataCompraFim=<AAAA-MM-DD>&tamanhoPagina=500` | Preços de materiais por família PDM |
| Pesquisa de preço | `modulo-pesquisa-preco/1_consultarMaterial?tipo=codigoItemCatalogo&codigo=<CATMAT>&...` | Preços de um item CATMAT específico |
| Pesquisa de preço | `modulo-pesquisa-preco/3_consultarServico?codigoItemCatalogo=<CATSER>&...` | Preços de serviços (assinatura inalterada) |
| Material | `modulo-material/3_consultarPdmMaterial?codigoPdm=<PDM>` | Detalhe de uma família PDM |
| Material | `modulo-material/4_consultarItemMaterial?codigoPdm=<PDM>&pagina=1&tamanhoPagina=500` | Itens de uma família PDM (para sugerir CATMAT) |
| Material | `modulo-material/4_consultarItemMaterial?codigoItem=<CATMAT>` | Detalhe de um CATMAT |
| ARP | `modulo-arp/2_consultarARPItem?codigoPdm=<PDM>&dataVigenciaInicialMin=<AAAA-MM-DD>&dataVigenciaInicialMax=<AAAA-MM-DD>&pagina=1&tamanhoPagina=100` | Itens de ata por família (404 em 09/12/2026; **voltou em 17/12/2026, lento** — ver `apis-sistema.md`) |
| ARP | `modulo-arp/3_consultarUnidadesItem?numeroAta=<n>&unidadeGerenciadora=<UASG>` | Saldos por unidade da ata (idem) |
| ARP | `modulo-arp/5_consultarAdesoesItem?numeroAta=<n>&unidadeGerenciadora=<UASG>` | Adesões já aprovadas (idem) |
| Fornecedor | `modulo-fornecedor/1_consultarFornecedor?cnpj=<CNPJ>&ativo=true` | SICAF: situação do fornecedor |
| Fornecedor | `modulo-fornecedor/1_consultarFornecedor?codigoCnae=<CNAE>&ativo=true` | Fornecedores por CNAE (o parâmetro é `codigoCnae` e a consulta exige `ativo=true`; sem ele, a API devolve HTTP 404) |

**Regras da API do Compras.gov.br:**
- `tamanhoPagina` mínimo é **10** (menor que isso dá HTTP 400).
- Paginação por `pagina` e `totalPaginas`; `tamanhoPagina=500` é o máximo prático.
- **Formato antigo `codigoItemCatalogo=<código>` direto (sem `tipo`) dá HTTP 404** desde ~jul/ago de 2026. Sempre use `tipo=codigoPdm` ou `tipo=codigoItemCatalogo`.
- Documentação completa (OpenAPI): `https://dadosabertos.compras.gov.br/v3/api-docs`.

## PNCP — Portal Nacional de Contratações Públicas

Base: `https://pncp.gov.br/api/`

| Rota | Para quê |
|---|---|
| `api/search/?q=<termo>&tipos_documento=edital&status=<recebendo_proposta\|encerradas\|todos>&pagina=1&tam_pagina=100&ordenacao=-data&ufs=<UF>` | Radar de licitações (editais) |
| `api/search/?q=<CNPJ>&tipos_documento=contrato\|ata\|compra&pagina=1&ordenacao=-data` | Contratos, atas e compras de um CNPJ |
| `api/search/?q=<termo>&tipos_documento=ata&pagina=1&ordenacao=-data` | Atas de registro de preços (fallback de Adesões) |
| `api/consulta/v1/orgaos/<CNPJ>/compras/<ano>/<sequencial>` | Detalhe de uma compra |
| `api/pncp/v1/orgaos/<CNPJ>/compras/<ano>/<sequencial>/<arquivos\|itens\|resultados\|atas\|partesenvolvidas>` | Arquivos, itens, resultados e atas de uma compra |

**Atenção:** a API do PNCP é **intermitente** — em 09/12/2026 houve "Empty reply from server" e HTTP 403 no endpoint de consulta. Use até 4 tentativas com espera crescente e avise quando a fonte estiver fora do ar. O PNCP responde HTTP 204 quando não há registros (trate como lista vazia).

## CNPJ e contatos

| API | URL | Para quê |
|---|---|---|
| OpenCNPJ | `https://api.opencnpj.org/{14 dígitos}` | Cadastro completo (primeira tentativa) |
| BrasilAPI | `https://brasilapi.com.br/api/cnpj/v1/{cnpj}` | Cadastro (fallback; melhor para e-mail/telefone) |
| ReceitaWS | `https://receitaws.com.br/v1/cnpj/{cnpj}` | Cadastro (último recurso; 3 consultas/min no plano gratuito) |
| ViaCEP | `https://viacep.com.br/ws/{cep}/json/` | Endereço por CEP |

## IPCA — Banco Central

- Série 433 (IPCA mensal): `https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/MM/AAAA&dataFinal=DD/MM/AAAA`
- Sem chave. O último mês publicado tem ~1 mês de defasagem.

## Sanções — Portal da Transparência

- CSVs diários: `https://portaldatransparencia.gov.br/download-de-dados/{ceis|cnep|cepim}/{AAAA-MM-DD}`
- Baixe o CSV do dia e procure o CNPJ nele (o script `consultar_cnpj.py` faz isso com `--csvs`).

## NF-e — Portal da Transparência

- CSVs mensais de notas fiscais eletrônicas, em `https://portaldatransparencia.gov.br/download-de-dados` (dados abertos). Baixe o mês desejado e use `scripts/buscar_nf.py` para buscar por regex.
