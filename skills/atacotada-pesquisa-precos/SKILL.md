---
name: atacotada-pesquisa-precos
description: "Pesquisa de preços para compras públicas no estilo do sistema AtaCotada, usando só APIs públicas e sem chave: Cotação Rápida e por item no Compras.gov.br (PDM/CATMAT, IQR, faixa de ±30%, preço de referência = média dos selecionados, PDF no formato do sistema); sugestão de CATMAT/CATSERV por similaridade de texto; Cotação Direta por e-mail (só com aprovação); adesões em ARP (limite de 50% por órgão); preços reais de NF-e; fornecedores por CNAE; dossiê de CNPJ (OpenCNPJ, BrasilAPI, SICAF); correção pelo IPCA (Banco Central, série 433); radar de licitações no PNCP; documentos de licitação (DFD, ETP, Mapa de Riscos, Termo de Referência e outros) pela Lei 14.133/2021; e instalação opcional do aplicativo completo. Use quando o usuário pedir pesquisa de preço, cotação, fornecedor, CNPJ, IPCA, licitação ou documento de contratação pública. Não use para compras privadas, para enviar e-mail ou ofício sem aprovação do usuário, nem para inventar artigo ou número de lei."
---

# Pesquisa de preços estilo AtaCotada

> **Versão 1.0 — rascunho, 09/12/2026.** Skill sanitizada para repositório público (sem nomes, órgãos, e-mails ou credenciais). Aguardando aprovação do mantenedor antes de instalar ou publicar. Todas as APIs citadas são públicas e sem chave; a única parte que precisa de credencial é o envio de e-mail da Cotação Direta, que fica fora da skill e só acontece com aprovação explícita do usuário.

## Quando usar (e quando NÃO usar)

**Use quando o usuário pedir:**
- pesquisa de preço ou cotação de material/serviço para compra pública;
- preço de referência para um processo (DFD, ETP, Termo de Referência, dispensa);
- código CATMAT/CATSERV ou PDM para um item;
- cotação direta por e-mail a fornecedores;
- adesão (carona) em Ata de Registro de Preços;
- preço real de nota fiscal (NF-e);
- fornecedor por CNAE ou dossiê de um CNPJ;
- correção de valor pelo IPCA;
- radar de licitações (editais abertos ou encerrados);
- documento de licitação pela Lei 14.133/2021 (DFD, ETP, Mapa de Riscos, TR etc.);
- instalar o aplicativo AtaCotada completo (interface web).

**NÃO use:**
- para compras privadas ou preços de varejo (esta skill é de compras públicas);
- para enviar e-mail a fornecedor, ofício ou qualquer documento a órgão sem aprovação explícita do usuário;
- para inventar artigo, inciso ou número de lei, IN ou acórdão — cite só o que está na base legal (Lei 14.133/2021, IN SEGES/ME 65/2021) ou no texto que o usuário forneceu;
- para prometer preço exato de um item que não existe no Compras.gov.br — diga que não há preço e sugira NF-e ou Cotação Direta.

## Visão geral — as funções

| Função | O que entrega | Script / referência |
|---|---|---|
| Cotação Rápida | Preço de referência de até 50 itens + PDF de 5 páginas | `scripts/buscar_precos.py`, `scripts/gerar_pdf_cotacao_rapida.py` |
| Cotação por item | Estatísticas e PDF de item único por CATMAT | `scripts/gerar_pdf_item.py` |
| CATMAT/CATSERV | Código sugerido por similaridade (≥70% alta, 45–70% revisar) | `scripts/sugerir_catmat.py` |
| Cotação Direta | Pedido de cotação por e-mail (só com aprovação) | `references/cotacao-direta.md` |
| Adesões (ARP) | Atas com saldo, limite de 50% e análise de vantagem | `scripts/buscar_atas.py` |
| Notas Fiscais | Preços reais de NF-e por regex sem acento | `scripts/buscar_nf.py` |
| Fornecedores | Fornecedores por CNAE + contatos | `scripts/buscar_fornecedores.py` |
| Pesquisa CNPJ | Dossiê: cadastro, SICAF, PNCP, ARP, sanções | `scripts/consultar_cnpj.py` |
| Cálculo IPCA | Valor corrigido pelo IPCA (BCB série 433) | `scripts/corrigir_ipca.py` |
| Radar PNCP | Editais abertos/encerrados + calendário de encerramento | `scripts/radar_pncp.py` |
| Documentos (Babilaca) | 13 peças pela Lei 14.133/2021 | `references/babilaca-documentos.md` |
| Instalar o app | Interface web completa (Streamlit) | `references/instalar-app.md` |

Regras que valem para todas as funções: **toda API citada é pública e sem chave**; **nunca envie nada a fornecedor ou órgão sem aprovação do usuário**; **nunca invente número de lei**; **toda pesquisa de preço usa os últimos 12 meses** (IN 65/2021). O detalhe de cada função está em `references/` — leia o arquivo da função antes de executá-la.

## O workflow

### 1. Cotação Rápida (a função principal)

1. Para cada item, descubra a família PDM e a unidade de fornecimento pedida. Se o usuário só deu a descrição, sugira o PDM pelo fluxo 3 e confirme com ele antes de pesquisar.
2. Monte o JSON de entrada (ver `references/formato-pdf.md`): `data_inicio` e `data_fim` cobrindo os últimos 12 meses; por item, `descricao`, `pdm`, `unidade`, `capacidade` (se a unidade for por capacidade, ex.: "CAIXA 50"), `palavra` (filtro, ex.: "AZUL") e `quantidade`.
3. Rode o buscador (ele usa o formato correto da API — `tipo=codigoPdm`, nunca `codigoItemCatalogo` direto, que dá HTTP 404):
   ```bash
   python3 scripts/buscar_precos.py entrada.json --saida resultados.json
   ```
4. O script já aplica a metodologia: filtra pela unidade pedida, remove outliers por IQR para a seleção (a média dos limpos define a banda de ±30%), seleciona até 5 preços a até ±30% da média dos limpos, mais recentes primeiro, e calcula o preço de referência (média dos selecionados) e as estatísticas. Os números de detalhe (outliers e faixa de preços válidos) usam a limpeza do site em dois passos (0,3×–3× da mediana + IQR) — ver `references/metodologia.md`. Item com menos de 3 preços é sinalizado (IN 65/2021, art. 5º).
5. Gere o PDF no formato do sistema (5 páginas):
   ```bash
   python3 scripts/gerar_pdf_cotacao_rapida.py resultados.json saida.pdf --orgao "Nome do órgão"
   ```
   O `--orgao` é opcional; sem ele, o cabeçalho sai só com "AtaCotada".
6. Confira o PDF antes de entregar (ver "Verificar antes de entregar").

### 2. Cotação por item (código CATMAT)

1. Com o código CATMAT, o buscador aceita `--catmat` no lugar de `--pdm` (a API usa `tipo=codigoItemCatalogo&codigo=<código>` — este formato **não** mudou; o que mudou foi o `codigoItemCatalogo` direto, sem `tipo`).
2. Gere o PDF de item único com o mesmo JSON de resultados:
   ```bash
   python3 scripts/gerar_pdf_item.py resultados.json saida.pdf --orgao "Nome do órgão"
   ```
   Uma página por item (caixas de estatísticas + tabela de preços) e uma página final com o resumo e a justificativa da IN 65/2021.
3. Atenção: a consulta por CATMAT devolve **0 registros para muitos códigos** — quando isso acontecer, volte ao PDM da família (fluxo 1), que é a consulta que devolve dados.

### 3. CATMAT/CATSERV — sugerir o código pela descrição

1. Se o PDM já é conhecido, liste os itens da família e ranqueie por similaridade:
   ```bash
   python3 scripts/sugerir_catmat.py --pdm 7592 --descricao "fita isolante eletrica 19mm x 20m"
   ```
2. Limiares do sistema: **≥70% = alta confiança** (pode usar); **45–70% = revisar** (mostre a lista ao usuário); **abaixo de 45% = descartar**.
3. Para detalhar um código: `python3 scripts/sugerir_catmat.py --codigo 416146`.
4. Se o PDM **não** é conhecido, a API não devolve busca por descrição (o parâmetro `descricaoItem` retorna 0 resultados) — descubra o PDM pelo catálogo local ou pelo site do Compras.gov.br, como explica `references/catmat-catser.md`, e só então rode o script.
5. Serviços usam o mesmo fluxo, com limiar de **≥65%** (em vez de 75% para materiais) e a consulta de preço por `3_consultarServico` (assinatura inalterada).

### 4. Cotação Direta — pedir cotação por e-mail

1. **Nunca envie e-mail sem aprovação explícita do usuário.** Prepare tudo e mostre antes.
2. Escolha até 2 fornecedores por item (use o fluxo 7 para encontrá-los) e gere a proposta em Word + o comprovante em Excel (modelo em `references/cotacao-direta.md`).
3. O envio precisa de credencial de e-mail configurada pelo usuário (Gmail + senha de app, ou Secrets do app) — **a skill não pede, não guarda e não contém nenhuma credencial**. Se o usuário não tiver configurado, entregue a proposta pronta e diga o que falta.
4. Prazo de resposta: 5 dias úteis; validade da proposta: 60 dias. Envie em lotes de até 45 destinatários em cópia oculta.

### 5. Adesões (carona em ARP)

1. Rode o buscador de atas:
   ```bash
   python3 scripts/buscar_atas.py --pdm 7592 --referencia 10.01
   ```
2. **Fluxo do sistema (página de Adesões, auditado em 17/12/2026):** `modulo-arp/2_consultarARPItem` com `codigoPdm`/`codigoItem` + janela de vigência inicial de 360 dias, descartando `maximoAdesao == 0`, com filtros de esfera federal e UF do gerenciador; saldo por item no `3_consultarUnidadesItem` (linha GERENCIADORA). A API devolveu 404 em 09/12/2026 e **voltou em 17/12/2026 (lenta — timeout longo e retries)**. Detalhe completo em `references/adesoes.md` e `references/apis-sistema.md`. **Armadilha:** a janela de 360 dias esconde ata antiga prorrogada — amplie com `--janela-dias 900` quando procurar ata nacional/prorrogada.
3. Regras: limite por órgão de **50% do quantitativo registrado** (Lei 14.133/2021, art. 86, §4º); a adesão só vale se for **vantajosa** (preço da ata abaixo do preço de referência); o órgão gerenciador precisa ser consultado e o fornecedor precisa aceitar.
4. Entregue a análise (ata, item, preço, saldo, limite de 50%, vantagem) e, se o usuário aprovar, o ofício de adesão (modelo em `references/adesoes.md`) — **nunca envie o ofício sem aprovação**.

### 6. Notas Fiscais — preços reais de NF-e

1. Baixe os CSVs mensais de NF-e do Portal da Transparência (dados abertos) para o período desejado e rode a busca:
   ```bash
   python3 scripts/buscar_nf.py "fita isolante" ./csvs/ --mes 2026-11 --limpar --saida nf.json
   ```
2. A busca é por regex ignorando acentos e maiúsculas/minúsculas; `--limpar` aplica a mesma limpeza de outliers da Cotação Rápida.
3. Use NF-e quando o Compras.gov.br não tem preço para o item, ou como fonte complementar para confirmar o preço de referência.

### 7. Fornecedores — buscar por CNAE e completar contatos

1. Busque por CNAE:
   ```bash
   python3 scripts/buscar_fornecedores.py 4744099 --limite 20 --contatos --saida fornecedores.json
   ```
2. Os contatos seguem a ordem **OpenCNPJ → BrasilAPI → ReceitaWS**, com pausa de 0,35 s entre consultas. A ReceitaWS gratuita limita a 3 consultas por minuto — com muitos fornecedores, a consulta fica lenta; use `--limite` pequeno primeiro.
3. Confirme a situação do fornecedor com o fluxo 8 (dossiê CNPJ) antes de indicá-lo para cotação ou contratação.

### 8. Pesquisa CNPJ — dossiê do fornecedor

1. Valide os dígitos verificadores do CNPJ e rode:
   ```bash
   python3 scripts/consultar_cnpj.py 33000167000101 --saida dossie.json
   ```
2. O dossiê traz: cadastro (OpenCNPJ, com fallback BrasilAPI), SICAF (ativo, habilitado a licitar, porte, CNAE), PNCP (contratos, atas e compras), itens de ARP como fornecedor e, se houver CSVs baixados, sanções (CEIS/CNEP/CEPIM). Para só o cadastro: `--basico`.
3. **Se houver sanção registrada, avise o usuário antes de qualquer contratação** — não prossiga sem a decisão dele.

### 9. Cálculo IPCA — corrigir um valor

1. Rode com o valor e o mês/ano de origem:
   ```bash
   python3 scripts/corrigir_ipca.py 1000 --origem 2025-11
   ```
   Para vários itens, use um JSON com `origem` e `itens` (ver o cabeçalho do script).
2. Fórmula: fator = produto de (1 + IPCA_mensal/100) do mês de origem até o último mês publicado; valor corrigido = valor original × fator. Fonte: Banco Central, SGS série 433, sem chave.
3. **Atenção à defasagem:** o IPCA de um mês só é publicado no mês seguinte (em 09/12/2026, o último disponível era out/2026, 0,14%). Diga ao usuário até qual mês a correção vai.

### 10. Radar de licitações (PNCP)

1. Busque por objeto e/ou UASG:
   ```bash
   python3 scripts/radar_pncp.py "material de limpeza" --status recebendo_proposta --uf SP --saida radar.json --ics encerramentos.ics
   ```
2. O radar é **busca sob demanda — não há monitoramento contínuo nem alerta automático**. O `.ics` traz os encerramentos com lembrete de 1 dia antes.
3. **A API do PNCP é intermitente** (em 09/12/2026 houve "Empty reply from server" e HTTP 403 no endpoint de consulta): o script tenta até 4 vezes com espera crescente e avisa quando a fonte está fora do ar — nesse caso, tente de novo depois, não invente resultado.
4. Para detalhar uma licitação (valor estimado, homologado e deságio): `python3 scripts/radar_pncp.py --detalhar <numero de controle PNCP> --saida detalhe.json`.

### 11. Documentos de licitação (Babilaca) — gerar as peças

1. O Muse gera o conteúdo das peças seguindo a Lei 14.133/2021 e a IN 65/2021; não há script — o trabalho é de redação com base na pesquisa de preços feita nos fluxos acima.
2. As 13 peças e o que cada uma contém estão em `references/babilaca-documentos.md`. As mais pedidas são DFD, ETP, Mapa de Riscos e Termo de Referência — comece por elas e gere as demais na ordem do processo.
3. **Nunca invente artigo, inciso, número de IN ou acórdão.** Se o usuário pedir um fundamento que você não tem na base, diga que não encontrou e peça o texto ou a referência.
4. O kit ZIP com todas as peças é opcional — gere só se o usuário pedir.

### 12. Instalar o aplicativo AtaCotada completo (opcional)

Para quem quiser a interface web em vez de usar a skill, o passo a passo está em `references/instalar-app.md`: clonar o repositório, `pip install -r requirements.txt`, `streamlit run streamlit_app.py`. Não precisa de login próprio; as APIs são sem chave. O envio de e-mail (Cotação Direta) precisa de credencial configurada pelo usuário.

## Verificar antes de entregar

- **Cotação:** confira o JSON de resultados antes de gerar o PDF — cada item tem `precos` (até 5), `stats` (min/média/mediana/máx/desvio/CV) e `status` (`ok`, `insuficiente` ou `sem_precos`). Item com menos de 3 preços precisa ser sinalizado, não escondido.
- **PDF:** abra o PDF gerado e confira com `pdftotext` — número de páginas esperado (Cotação Rápida: 5; item único: 1 por item + 1 de resumo), totais batendo (total = preço de referência arredondado × quantidade; ex.: 10,01 × 5 = 50,05) e **zero caracteres "?"** (sinal de texto fora do latin-1). Gere ≠ entregue; conferir ≠ opcional.
- **CNPJ:** confira se o CNPJ é válido (dígitos verificadores) e se a razão social bate com o que o usuário pediu — um dígito errado é outro fornecedor.
- **IPCA:** confira o último mês disponível na série e diga até onde a correção vai.
- **Radar:** se a API do PNCP falhar, diga que a fonte está fora do ar — nunca entregue lista inventada.
- **Documentos:** releia a peça gerada e confira se todo artigo de lei citado existe na Lei 14.133/2021 ou na IN citada; se não tiver certeza, retire a citação e avise.

## O que NUNCA fazer

- **Nunca envie e-mail a fornecedor, ofício a órgão ou qualquer documento externo sem aprovação explícita do usuário.**
- **Nunca peça, guarde ou escreva credencial, senha, chave de API ou token em nenhum lugar** — a skill não contém nenhuma e não precisa de nenhuma.
- **Nunca use o formato antigo da API de preços** (`codigoItemCatalogo=<código>` direto, sem `tipo`) — ele dá HTTP 404 desde ~jul/ago de 2026. O formato correto é `tipo=codigoPdm&codigo=<PDM>` (materiais) ou `tipo=codigoItemCatalogo&codigo=<código>` (item único).
- **Nunca invente artigo, inciso, número de lei, IN ou acórdão.**
- **Nunca prometa que o preço de referência é o preço final** — ele é a média dos preços selecionados, uma estimativa para o processo.
- **Nunca copie nome de órgão, pessoa, e-mail ou dado pessoal real para dentro da skill** — a skill é pública e genérica.

## Erros comuns

- **HTTP 404 na API de preços:** você usou `codigoItemCatalogo=<código>` direto, sem `tipo`. Corrija para `tipo=codigoPdm&codigo=<PDM>` (família) ou `tipo=codigoItemCatalogo&codigo=<código>` (item único). Por quê: a SEGES mudou a assinatura sem versionar, em ~jul/ago de 2026.
- **HTTP 400 "tamanhoPagina: no mínimo 10":** você passou `tamanhoPagina` menor que 10. Use 10 ou mais (o buscador usa 500). Por quê: o mínimo da API é 10.
- **Consulta por CATMAT devolve 0 registros:** o código pode não ter compras no período, ou a rota por item único devolve pouco para muitos códigos. Volte ao PDM da família (fluxo 1) — é a consulta que devolve dados.
- **Busca por descrição no catálogo devolve 0:** o parâmetro `descricaoItem` da API não funciona como busca de texto. Use o PDM da família e ranqueie por similaridade local (fluxo 3).
- **API de ARP lenta/404:** o módulo de ARP devolveu 404 em 09/12/2026 e voltou em 17/12/2026, lento e com timeouts intermitentes. Use timeout ≥90 s e retries; se cair de novo, fallback do PNCP no `scripts/buscar_atas.py` — não conclua que não há ata.
- **Ata prorrogada não aparece:** a busca filtra pela vigência *inicial* (360 dias no sistema). Ata antiga prorrogada fica fora — amplie a janela (`--janela-dias 900`) e confira `dataVigenciaFinal >= hoje`.
- **PNCP instável (403 ou "Empty reply"):** a API do PNCP é intermitente. O script tenta 4 vezes; se falhar, avise e tente de novo depois.
- **Preço de referência diferente do site:** a diferença costuma ser de metodologia, não de erro — o site casa CATMATs específicos por similaridade ≥75% e usa a unidade do CATMAT, enquanto a Cotação Rápida usa o PDM e a unidade pedida. Explique a diferença ao usuário em vez de "corrigir" o número.
- **IPCA "atrasado":** o último mês publicado tem ~1 mês de defasagem. Não é erro — diga até qual mês a correção vai.
- **PDF com "?" no texto:** algum caractere fora do latin-1 (ex.: aspas curvas, emoji). O gerador já sanitiza com `seguro()`; se aparecer "?", encontre o caractere no JSON de entrada e remova-o.

## Fechamento

Responda em pt-BR, direto e com o resultado na mão: o preço de referência por item, o total, o PDF conferido e o que ficou pendente (item sem preço, fornecedor com sanção, API fora do ar). Se algo não deu para fazer, diga o quê e por quê — e o que falta para fazer.

## Decisões registradas

1. **09/12/2026 — Formato correto da API de preços:** `tipo=codigoPdm&codigo=<PDM>` (família) e `tipo=codigoItemCatalogo&codigo=<código>` (item único). O formato antigo (`codigoItemCatalogo` direto) dá HTTP 404 desde ~jul/ago de 2026 (verificado com 1.324 registros para o PDM 7592 e 4.093 para o PDM 99).
2. **09/12/2026 — Metodologia da Cotação Rápida:** últimos 12 meses; mesma unidade de fornecimento; descartar inexequíveis (fora de 0,3×–3× da mediana) + outliers por IQR (quantis inclusivos); até 5 preços a até ±30% da média dos limpos, mais recentes primeiro; referência = média dos selecionados; <3 preços = sinalizar (IN 65/2021, art. 5º).
3. **09/12/2026 — Módulo de ARP fora do ar (superado em 17/12/2026):** `modulo-arp` devolvia HTTP 404 em todas as rotas testadas (1, 2, 3 e 5); em 17/12/2026 voltou a responder 200 (lento). Adesões usam a API com retries e fallback do PNCP.
4. **09/12/2026 — Busca por descrição no catálogo não funciona:** `descricaoItem` devolve 0 resultados mesmo para descrições exatas. A sugestão de CATMAT usa a lista por PDM + similaridade local (≥70% alta, 45–70% revisar).
5. **09/12/2026 — Sanitização para repositório público:** zero nomes, órgãos, e-mails, credenciais ou referências ao ambiente de origem. O nome do órgão no PDF é parâmetro opcional, vazio por padrão. Nenhuma chave de API na skill — todas as APIs são públicas e sem chave.
6. **09/12/2026 — Segurança de envio:** nenhum envio a fornecedor ou órgão sem aprovação explícita do usuário. A credencial de e-mail da Cotação Direta é configurada pelo usuário, fora da skill.
7. **09/12/2026 — Escopo ampliado para todas as abas:** a skill cobre todas as funções do sistema (Cotação Rápida, Cotação por item, CATMAT/CATSERV, Cotação Direta, Adesões, Notas Fiscais, Fornecedores, CNPJ, IPCA, Radar PNCP, documentos e instalação opcional), com o detalhe de cada função em `references/` (progressive disclosure).
8. **17/12/2026 — Usar sempre o sistema:** o usuário determinou que pesquisa de preços/adesão/cotação pública é feita pelo sistema AtaCotada (esta skill, incl. o fluxo da página de Adesões), sem improvisar por outro meio. Auditoria do código-fonte e das APIs registrada em `references/apis-sistema.md`; `scripts/buscar_atas.py` alinhado ao fluxo real (janela de vigência, filtros esfera/UF, saldo por item, links do PNCP).

## Padrão mínimo de documento

Todo documento ou planilha que esta skill produzir (PDF de cotação, proposta, ofício, planilha de preços) precisa ter: **título**, **caixa padronizada** (maiúsculas/minúsculas consistentes), **totais presentes e conferidos** contra a fonte (total = preço de referência × quantidade, com o preço arredondado como aparece na tabela) e **fórmulas de .xlsx com vírgula, nunca `;`** (o `;` dá Erro:508 no LibreOffice). Antes de entregar, **recalcule no LibreOffice** e confira os valores: nenhum valor pode ser erro (`#...`, `Erro:508`) nem `None` onde deveria haver número. **Gerar ≠ entregar; conferir ≠ opcional.**
