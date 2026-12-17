# Mapa de APIs do sistema AtaCotada (auditoria do código-fonte, 17/12/2026)

Auditoria feita lendo o código-fonte do aplicativo (app Streamlit multipágina:
`Home.py`, `streamlit_app.py`, `pages/*.py` e módulos da raiz) e testando os
endpoints de adesão ao vivo. Todas as APIs de dados são públicas e sem chave,
exceto onde indicado (IA e busca web, que usam chave do próprio usuário no app).

## Páginas do sistema × o que cada uma chama

| Página | Função | APIs que chama |
|---|---|---|
| `pages/Adesões.py` | Buscador de atas para adesão (carona), mapa por UF, cesta de adesão → ofício | Compras.gov.br `modulo-arp` (2, 2.1, 3, 5); PNCP `pncp-api/v1/orgaos/.../arquivos`; SICAF via `modulo-fornecedor` |
| `pages/Cotação_Rápida.py` + `cotacao_rapida.py` | Preço de referência de até 50 itens + PDF | `modulo-pesquisa-preco/1_consultarMaterial`, `3_consultarServico` |
| `Cotação.py` / `streamlit_app.py` | Cotação por item, CATMAT, dossiê | pesquisa-preco 1/3; OpenCNPJ; catálogo CNBS (link) |
| `pages/Cotação_Direta.py` + `cotacao_direta.py` | Pedido de cotação por e-mail a fornecedores | BrasilAPI (CNPJ/CEP), ViaCEP; envio de e-mail só com credencial do usuário |
| `pages/CATMAT_CATSERV_Automatico.py` + `catmat_busca.py` | Sugestão de código CATMAT/CATSERV | catálogos locais (JSON/CSV) + `modulo-material/6_consultarMaterialUnidadeFornecimento` |
| `pages/Banco_de_Fornecedores.py` | Fornecedores por CNAE + contatos | `modulo-fornecedor/1_consultarFornecedor`; OpenCNPJ; BrasilAPI; ReceitaWS |
| `pages/Consulta.py` | Consulta CNPJ: contratos, atas, compras, sanções | PNCP `api/search/`; Portal da Transparência (sanções) |
| `pages/Detalhes_Compra.py` | Detalhe de compra/licitação, itens, resultados, atas | PNCP `api/search/`, `api/consulta/v1`, `pncp-api/v1`; Comprasnet fase externa (SERPRO); Contratos.gov.br (link) |
| `pages/Radar_de_Licitacoes.py` + `licitacoes_pncp.py` | Editais abertos/encerrados por objeto/UF/UASG | PNCP `api/search/`, `api/consulta/v1`, `api/pncp/v1` |
| `pages/Notas_Fiscais.py` + `nf_lote.py` | Preços reais de NF-e | CSVs do Portal da Transparência; consulta NF-e Fazenda (link) |
| `pages/Calculo_IPCA.py` | Correção pelo IPCA | Banco Central SGS série 433 |
| `pages/O_Babilaca_(IA).py` | Assistente de IA: documentos da Lei 14.133, análises | OpenRouter (chave do usuário); ARP 2; fornecedor 1; OpenCNPJ/BrasilAPI; PNCP consulta |
| `pages/Web_Scraping.py` + `web_precos.py` | Preços na web | Tavily / Serper (chave do usuário); DuckDuckGo HTML; Google/Bing (links) |
| `pages/Aprendendo_a_usar.py`, `Sobre_o_projeto.py`, `Suporte_ao_sistema.py` | Tutoriais e suporte | — |

Módulos de apoio: `servicos_publicos.py` (HTTP genérico, SICAF, dossiê CNPJ,
sanções), `vantajosidade.py` (análise de vantagem da adesão), `fracionamento.py`,
`lista_itens.py`, `relatorio_*.py` (PDFs no visual do sistema: cabeçalho azul
`#001A4D`, faixa dourada `#D4AF37`, título "AtaCotada").

Dados locais do sistema (pasta do projeto de Adesões): `catalogo_pdm.json`
(descrição → PDM), `catalogo_catmat.csv.gz`, `catalogo_servicos.json`,
`uasgs.json` (21.498 UASGs: código, nome, UF, município), `esfera_uasg.json`
(UASG → esfera F/E/M), geojson de estados/municípios para o mapa.

## Compras.gov.br — Dados Abertos (`https://dadosabertos.compras.gov.br/`)

| Rota | Parâmetros (como o sistema chama) | Devolve |
|---|---|---|
| `modulo-arp/2_consultarARPItem` | `codigoPdm` (material) **ou** `codigoItem` (serviço) **ou** `niFornecedor`; `dataVigenciaInicialMin/Max` (janela de 360 dias); `pagina`, `tamanhoPagina=100` | Itens de ata: `numeroAtaRegistroPreco`, `numeroItem`, `descricaoItem`, `valorUnitario`, `quantidadeHomologadaItem`, `maximoAdesao`, `dataVigenciaInicial/Final`, `codigoUnidadeGerenciadora`, `nomeUnidadeGerenciadora`, `nomeRazaoSocialFornecedor`, `niFornecedor`, `numeroControlePncpAta/Compra`; envelope `totalRegistros`, `paginasRestantes`, `resultado[]` |
| `modulo-arp/2.1_consultarARPItem_Id` | `numeroControlePncpAta` | Todos os itens daquela ata (mesmo fornecedor) |
| `modulo-arp/3_consultarUnidadesItem` | `numeroAta`, `unidadeGerenciadora`, `numeroItem`, `pagina`, `tamanhoPagina=10` | Unidades do item; na linha `tipoUnidade=GERENCIADORA`: `saldoAdesoes`, `qtdLimiteAdesao`, `aceitaAdesao`, `quantidadeRegistrada`, `saldoRemanejamentoEmpenho` |
| `modulo-arp/5_consultarAdesoesItem` | `numeroAta`, `unidadeGerenciadora`, `numeroItem`, `pagina`, `tamanhoPagina=100` | Adesões já aprovadas (`unidadeNaoParticipante`, `quantidadeAprovadaAdesao`, `dataAprovacaoAnalise`); **HTTP 404 = nenhuma adesão** (tratar como lista vazia) |
| `modulo-arp/1_consultarARP` | `codigoUnidadeGerenciadora` etc. | Atas de um gerenciador (usado em testes/dossiê) |
| `modulo-pesquisa-preco/1_consultarMaterial` | `tipo=codigoPdm&codigo=<PDM>` ou `tipo=codigoItemCatalogo&codigo=<CATMAT>`; `dataCompraInicio/Fim`; `tamanhoPagina=500` | Preços praticados de materiais |
| `modulo-pesquisa-preco/3_consultarServico` | `codigoItemCatalogo=<CATSER>`; datas; página | Preços praticados de serviços |
| `modulo-material/3_consultarPdmMaterial` | `codigoPdm` | Detalhe da família PDM |
| `modulo-material/4_consultarItemMaterial` | `codigoPdm` ou `codigoItem`; página | Itens da família / detalhe do CATMAT |
| `modulo-material/6_consultarMaterialUnidadeFornecimento` | código do item | Unidades de fornecimento do material |
| `modulo-fornecedor/1_consultarFornecedor` | `cnpj=<14 dígitos>` ou `cpf`, ou `codigoCnae`; **`ativo=true` obrigatório** (sem ele, 404) | SICAF: ativo, habilitado, razão social, CNAE, porte, município/UF |
| `modulo-contratos/1_consultarContratos` | CNPJ/UASG, página | Contratos (dossiê) |
| `modulo-contratacoes/3_consultarResultadoItensContratacoes_PNCP_14133` | item/órgão | Resultados de contratações Lei 14.133 |
| `modulo-legado/6_consultarCompraItensSemLicitacao` | — | Compras sem licitação (legado) |

Regras aprendidas: `tamanhoPagina` mínimo 10 (menor → HTTP 400); formato antigo
de preços sem `tipo=` → 404; OpenAPI em `/v3/api-docs` (Swagger em
`/swagger-ui/index.html`).

**Estado do `modulo-arp`:** HTTP 404 em todas as rotas em 09/12/2026; **voltou a
responder HTTP 200 em 17/12/2026**, porém lento (leituras de 30–120 s e timeouts
intermitentes são normais — timeout longo + retries, concorrência baixa).
Sem os parâmetros `dataVigenciaInicialMin/Max` a consulta fica muito mais
pesada; o sistema sempre manda a janela.

## PNCP (`https://pncp.gov.br/`)

| Rota | Para quê |
|---|---|
| `api/search/?q=<termo>&tipos_documento=<edital\|ata\|contrato\|compra>&status=&ufs=&pagina=&tam_pagina=&ordenacao=-data` | Busca textual (radar, consulta CNPJ, fallback de atas). Item traz `item_url` → página em `https://pncp.gov.br/app<item_url>` |
| `api/consulta/v1/contratacoes/publicacao?dataInicial=&dataFinal=&codigoModalidadeContratacao=&pagina=` | Contratações publicadas no período |
| `api/consulta/v1/contratos`, `api/consulta/v1/atas`, `api/consulta/v1/orgaos/<cnpj>/compras/<ano>/<seq>` | Contratos/atas/detalhe de compra |
| `pncp-api/v1/orgaos/<cnpj>/compras/<ano>/<seq>/arquivos` | Documentos da compra (cada um com `url` de download) |
| `pncp-api/v1/orgaos/<cnpj>/compras/<ano>/<seq>/atas/<seqAta>/arquivos` | Documentos da ata; `.../arquivos/<seqDoc>` baixa o arquivo (PDF da ata) |
| `pncp-api/v1/orgaos/<cnpj>/compras/<ano>/<seq>/<itens\|resultados\|atas\|partesenvolvidas>` | Itens, resultados, atas e partes da compra |
| `api/pncp/v1/orgaos/...`, `api/pncp/v1/fornecedores/<cnpj>` | Rotas equivalentes legadas |
| `app/atas/<numeroControlePncpAta>` | Página pública da ata (link para o usuário) |
| `app/compras/<cnpj>/<ano>/<seq>` | Página pública da compra |

Do `numeroControlePncpAta` (ex.: `00394502000144-1-000003/2027-000001`) saem:
CNPJ do órgão = antes do 1º `-`; ano = depois da `/`; sequencial da compra =
entre o 2º `-` e a `/`; sequencial da ata = depois do último `-`.

PNCP é intermitente (403, "empty reply", proxy fechando): retries com espera;
HTTP 204 = sem registros.

## CNPJ, contatos e outros

| API | URL | Uso no sistema |
|---|---|---|
| OpenCNPJ | `https://api.opencnpj.org/{14 dígitos}` | Cadastro (1ª tentativa) |
| BrasilAPI | `https://brasilapi.com.br/api/cnpj/v1/{cnpj}` · `/api/cep/v1/{cep}` | Cadastro (fallback) e CEP |
| ReceitaWS | `https://receitaws.com.br/v1/cnpj/{cnpj}` | Cadastro (último recurso, 3/min grátis) |
| ViaCEP | `https://viacep.com.br/ws/{cep}/json/` | Endereço por CEP |
| Banco Central | `https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=&dataFinal=` | IPCA mensal |
| Portal da Transparência | `https://portaldatransparencia.gov.br/download-de-dados/{ceis\|cnep\|cepim}/<data>` e CSVs de NF-e | Sanções e preços de NF-e |
| IBGE | `https://servicodados.ibge.gov.br/api/v2/cnae/subclasses` | Tabela CNAE (geração local) |
| Comprasnet fase externa | `https://cnetmobile.estaleiro.serpro.gov.br/comprasnet-fase-externa/v1` | Detalhes de pregão (Detalhes da Compra) |
| OpenRouter | `https://openrouter.ai/api/v1/chat/completions` | IA do Babilaca (**chave do usuário**) |
| Tavily / Serper | `https://api.tavily.com/search` · `https://google.serper.dev/search` | Busca web de preços (**chave do usuário**) |

## Como o sistema filtra adesão (resumo)

1. Busca itens de ata por PDM/CATMAT na janela de vigência inicial de 360 dias.
2. Descarta `maximoAdesao == 0` (ata que não aceita carona).
3. Filtro opcional "somente esfera federal" (`esfera_uasg.json`) — ligado por padrão.
4. Filtro/mapa por UF da **unidade gerenciadora** (`uasgs.json`), não da área de entrega.
5. Enriquece cada item com saldo (`3_consultarUnidadesItem`, linha GERENCIADORA),
   adesões já aprovadas (`5_consultarAdesoesItem`) e situação SICAF do fornecedor.
6. Cesta de adesão por ata → análise de vantajosidade → ofício ao gerenciador
   (nunca enviar sem aprovação do usuário).

Limitações a lembrar: a janela de 360 dias esconde ata antiga **prorrogada**;
UF é a do gerenciador (ata nacional de órgão de outro estado pode entregar no
seu estado e não aparecer no filtro); saldo é por item, não por ata.
