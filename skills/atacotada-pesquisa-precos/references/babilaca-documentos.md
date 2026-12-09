# Documentos de licitação (Babilaca) — as 13 peças

O assistente de IA do sistema (Babilaca) gera as peças do processo de contratação. O Muse faz o mesmo: **gera o conteúdo das peças seguindo a Lei 14.133/2021 e a IN SEGES/ME 65/2021**, usando a pesquisa de preços feita nos fluxos da skill. Não há script para isso — o trabalho é de redação com base nos dados levantados.

## As 13 peças

| # | Peça | O que contém |
|---|---|---|
| 1 | **DFD** (Documento de Formalização da Demanda) | O que o órgão precisa, por quê, quantidade estimada, previsão no plano de contratações e responsável pela demanda |
| 2 | **ETP** (Estudo Técnico Preliminar) | Análise da necessidade, levantamento de mercado, alternativas, estimativa de quantidades e valores, justificativa da solução escolhida |
| 3 | **Mapa de Riscos** | Riscos do processo (planejamento, seleção do fornecedor, gestão do contrato), probabilidade, impacto e medidas de mitigação |
| 4 | **Termo de Referência (TR)** | Especificação completa do objeto, quantidades, critérios de aceitação, obrigações, prazos, sanções e preço estimado |
| 5 | **TJDL** (Termo de Justificativa de Dispensa de Licitação) | Fundamentação da dispensa (art. 75 da Lei 14.133/2021), com o valor e o enquadramento |
| 6 | **TJIL** (Termo de Justificativa de Inexigibilidade de Licitação) | Fundamentação da inexigibilidade (art. 74 da Lei 14.133/2021), quando só um fornecedor pode atender |
| 7 | **Aviso de Contratação Direta** | Publicação da contratação direta (dispensa ou inexigibilidade) para o PNCP |
| 8 | **Ofício de adesão a ARP** | Pedido formal de carona em Ata de Registro de Preços de outro órgão (ver `references/adesoes.md`) |
| 9 | **Ofício de IRP** (Intenção de Registro de Preços) | Manifestação de interesse em participar de um registro de preços como órgão participante |
| 10 | **Mapa Comparativo de Preços** | A tabela com os preços pesquisados, a referência e o total (é o PDF da Cotação Rápida desta skill) |
| 11 | **Relatório de vantajosidade da adesão** | Comparação do preço da ata com o preço de referência, concluindo se a adesão é vantajosa |
| 12 | **Relatório de fracionamento** | Verificação de que a contratação não fraciona indevidamente o objeto para fugir da licitação |
| 13 | **Memória de Cálculo** | O cálculo detalhado que sustenta os valores (preços selecionados, médias, correções pelo IPCA quando houver) |

O **kit ZIP** com todas as peças é opcional — gere só se o usuário pedir.

## Ordem de geração

Comece pelas peças mais pedidas — **DFD, ETP, Mapa de Riscos e Termo de Referência** — e gere as demais na ordem do processo. Cada peça usa os dados das anteriores (o ETP usa o DFD; o TR usa o ETP e a pesquisa de preços; o Mapa Comparativo usa a Cotação Rápida).

## Método (o que o Babilaca faz e o Muse replica)

1. **Monte o contexto jurídico verificado antes de escrever:** Lei 14.133/2021, IN SEGES/ME 65/2021 e, quando o usuário fornecer, INs, decretos e acórdãos do TCU. Use só o que está nessas fontes.
2. **Regra fundamental: cite somente as fontes do contexto. Nunca invente números de artigos, INs ou acórdãos.** Se nenhuma fonte for relevante para um fundamento, diga que não dispõe de referência verificada e peça o texto ao usuário.
3. **Feche cada peça com as fontes consultadas** (e os links oficiais, quando houver).
4. **Use os dados reais da pesquisa de preços** (preço de referência, quantidades, fornecedores) — não invente valores.
5. **Peça os dados obrigatórios antes de gerar:** identificação do órgão, responsável/signatário e os dados do objeto. Sem eles, a peça sai incompleta.

## Limites de dispensa por valor (Lei 14.133/2021, art. 75 — valores de 2026)

- **Art. 75, I** (obras e serviços de engenharia): **R$ 130.984,20**.
- **Art. 75, II** (outros serviços e compras): **R$ 65.492,11**.

Esses valores são atualizados periodicamente — confirme o valor vigente na data da peça antes de usá-lo. O relatório de fracionamento (peça 12) verifica se a contratação respeita esses limites por ramo e subelemento.

## Outras abas do assistente (para contexto)

Além de gerar documentos, o assistente do sistema tem: **chat de IA** (perguntas sobre licitação, com as ferramentas de busca de licitações, atas, CNPJ e fornecedores), **checklist de processo** (montagem do processo), **conferência do processo** (conferência automática) e **limite de dispensa** (verificação de fracionamento). O Muse cobre essas funções com os fluxos desta skill (radar, adesões, CNPJ, fornecedores e este documento).
