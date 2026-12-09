# Fornecedores — buscar por CNAE e completar contatos

## Como funciona no sistema

1. **Busque fornecedores por CNAE** no Compras.gov.br (módulo de fornecedores, API pública, sem chave):
   ```bash
   python3 scripts/buscar_fornecedores.py 4744099 --limite 20 --contatos --saida fornecedores.json
   ```
   A rota é `modulo-fornecedor/1_consultarFornecedor?codigoCnae=<CNAE>&ativo=true&pagina=1&tamanhoPagina=100` (o parâmetro é `codigoCnae`, e a consulta exige `ativo=true` — sem ele, a API devolve HTTP 404). A resposta já traz e-mail para parte dos fornecedores; o `--contatos` completa os demais por OpenCNPJ → BrasilAPI → ReceitaWS.
2. **Complete os contatos** na ordem **OpenCNPJ → BrasilAPI → ReceitaWS**, com uma pausa de **0,35 s** entre as consultas de contato (é o ritmo do sistema).
3. **Confirme a situação** de cada fornecedor com o dossiê de CNPJ (fluxo 8 do SKILL.md) antes de indicá-lo para cotação ou contratação.

## As três fontes de contato

| Fonte | URL | Observação |
|---|---|---|
| OpenCNPJ | `https://api.opencnpj.org/{cnpj}` | Primeira tentativa; traz e-mail e telefone quando disponíveis |
| BrasilAPI | `https://brasilapi.com.br/api/cnpj/v1/{cnpj}` | Fallback; costuma ser a melhor para e-mail/telefone |
| ReceitaWS | `https://receitaws.com.br/v1/cnpj/{cnpj}` | Último recurso; **3 consultas por minuto** no plano gratuito |

Por causa do limite da ReceitaWS, com muitos fornecedores a consulta fica lenta — use `--limite` pequeno primeiro (ex.: 10) e amplie se precisar.

## O que o resultado traz

Por fornecedor: CNPJ, razão social, ativo (sim/não), habilitado a licitar, porte, município/UF e, com `--contatos`, e-mail, telefone e a fonte que respondeu.

## Como escolher o CNAE

O CNAE é o código da atividade econômica do fornecedor (ex.: 4744099 = comércio varejista de materiais de construção). Se o usuário não souber o CNAE do ramo, descubra-o pelo CNAE do item no dossiê de um fornecedor conhecido, ou pergunte o ramo e use a tabela de CNAEs. Não invente um CNAE — um código errado traz fornecedores do ramo errado.

## Antes de indicar um fornecedor

- Confira se está **ativo** e **habilitado a licitar** (SICAF).
- Rode o dossiê de CNPJ: se houver **sanção vigente (CEIS/CNEP/CEPIM)**, avise o usuário e não indique o fornecedor sem a decisão dele.
- Para a Cotação Direta, escolha **até 2 fornecedores por item**.
