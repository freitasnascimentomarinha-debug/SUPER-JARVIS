# Memória de casamento fornecedor ↔ código do fornecedor

Cada linha é uma decisão já validada. **Consulte antes de montar o mapa** — o
casamento é feito a mão e por evidência (e-mail do cadastro, CNPJ, domínio),
nunca por similaridade de razão social.

> Os exemplos abaixo são **fictícios**, apenas para mostrar o formato do
> registro. Substitua pelos casos reais do seu processo.

## Decisões registradas

| Nome em quotes.json | Código | Razão social no cadastro | Evidência | Processo |
|---|---|---|---|---|
| EXEMPLO ENGENHARIA S.A. | AAA00 | EXEMPLO ENGENHARIA S/A | domínio exemplo-engenharia.com.br (fictício) | PE-00000/2026 (fictício) |
| FICTÍCIA MOTORES IND. E COM. LTDA | BBB11 | FICTÍCIA MOTORES INDUSTRIA E COMERCIO LTDA | e-mail de contato no cadastro e na proposta | PE-00000/2026 (fictício) |
| COMÉRCIO FICTÍCIO DE EQUIPAMENTOS LTDA | CCC22 | COMÉRCIO FICTÍCIO DE EQUIPAMENTOS LTDA | domínio ficticio-equipamentos.com.br; CNPJ 00.000.000/0001-00 (fictício) | PE-00000/2026 (fictício) |
| EMPRESA SEM CADASTRO COMERCIAL LTDA | *(null)* | — | ausente do cadastro em todos os itens | PE-00000/2026 (fictício) |
| Grupo Fictício (respondeu sem cotar) | DDD33 | OUTRA FICTÍCIA BOMBAS LTDA | mensagem encaminhada por contato@outra-ficticia.com.br (fictício) | PE-00000/2026 (fictício) |

## Regras derivadas

- Razão social no cadastro costuma ser a forma cartorial em caixa alta e sem
  acentos; a assinatura do e-mail usa o nome comercial. Case pelo e-mail ou
  domínio, não pelo nome.
- Grupos econômicos podem responder por remetente diferente do cadastrado
  (um grupo respondendo por outra empresa do mesmo grupo). O código a considerar é o da empresa
  **cadastrada no item**, e a diferença deve ser anotada no relatório.
- Empresa cadastrada com sufixo `S/A` no cadastro e `S.A.` na proposta é a
  mesma — normalize apenas para conferir, nunca para decidir sozinho.
