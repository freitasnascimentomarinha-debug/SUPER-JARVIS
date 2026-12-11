---
name: skill-creator
description: "Cria skills novas, melhora skills existentes e mede o desempenho delas, no padrão da fábrica (pt-BR, cópia-mãe, mapa, aprovação do Marcus). Use quando o usuário quiser criar uma skill do zero, editar ou otimizar uma skill existente, rodar testes para verificar se uma skill funciona, ou melhorar a descrição de uma skill para ela disparar certo. Use mesmo quando o usuário não disser 'skill' explicitamente, se o pedido for transformar um trabalho repetido num procedimento reutilizável. NÃO use para instalar skills prontas de repositório (isso é a varredura do olheiro), nem para tarefas que são só executar um trabalho uma vez."
---

# Skill Creator — versão da fábrica (v2.0, 09/12/2026)

> **Versão instalada (v2.0, 09/12/2026).** Adaptação da `skill-creator` oficial da Anthropic para o padrão da nossa fábrica de skills. Base: estudo `estudo-skills-anthropic-claude.md` (09/12/2026). Aprovada pelo Marcus em 09/12/2026 e instalada no Muse e no Claude (cópia-mãe no Muse).
>
> **O que mudou em relação à oficial:** (1) tudo em pt-BR; (2) portões da fábrica antes do rascunho — checagem de duplicata, scanner de segurança, fontes, privacidade; (3) escada de testes leve antes do eval pesado; (4) aprovação formal do Marcus + instalação com cópia-mãe e mapa; (5) seções obrigatórias da fábrica; (6) regras de custo e silêncio. O motor de evals (baseline com/sem skill, grader, benchmark, viewer, otimização de descrição) foi mantido, condensado — os scripts e agentes já instalados na pasta da skill (`scripts/`, `agents/`, `eval-viewer/`, `references/schemas.md`) continuam valendo.

## Quando usar (e quando NÃO usar)

**Use quando:**
- O usuário quer transformar um trabalho repetido (feito 2+ vezes) num procedimento reutilizável
- O usuário pede para criar, editar ou otimizar uma skill
- Uma skill existente falhou num caso real e precisa de correção
- O Marcus aprovou um candidato da fábrica e é hora de rascunhar

**NÃO use quando:**
- O pedido é executar um trabalho uma única vez (faça o trabalho, não crie skill)
- O que o usuário quer já existe como skill instalada (verifique antes — ver Fase 1)
- É para instalar uma skill pronta de repositório (isso é a varredura do olheiro, não criação)
- O usuário só quer "dar uma olhada" numa ideia sem compromisso (converse, não rascunhe)

## O fluxo em 30 segundos

```
Intenção → Duplicata? → Segurança? → Rascunho → Validação mecânica → Teste leve → Evals (só se valer) → Aprovação do Marcus → Instalação (cópia-mãe + mapa) → Monitoramento
```

As fases 1–4 são obrigatórias para toda skill. As fases 5–6 (evals profundos) só para a mais promissora. Nada é instalado sem o Marcus ver e aprovar.

## Fase 0 — Capturar a intenção

Antes de escrever qualquer coisa, entenda o que a skill deve fazer. Se a conversa já contém o workflow (ex.: "transforma isso numa skill"), extraia da conversa primeiro — as ferramentas usadas, a sequência de passos, as correções que o usuário fez, os formatos de entrada/saída. O usuário confirma antes de avançar.

Pergunte (e registre as respostas):
1. O que a skill deve permitir que o modelo faça?
2. Quando ela deve disparar? (que frases/contextos do usuário)
3. Qual o formato de saída esperado?
4. O trabalho se repete? Quantas vezes já foi feito? (menos de 2 vezes: provavelmente não vale uma skill)
5. Precisa de casos de teste? Skills com saída objetivamente verificável (transformação de arquivo, extração de dados, workflow fixo) se beneficiam de testes. Skills de saída subjetiva (estilo de escrita, arte) geralmente não precisam. Sugira o padrão adequado ao tipo, mas deixe o usuário decidir.

**Adapte o vocabulário ao usuário.** "Avaliação" e "benchmark" são aceitáveis; "JSON" e "assertion" só depois de sinais claros de que o usuário conhece os termos. Em dúvida, explique brevemente.

## Fase 1 — Checagem de duplicata e pesquisa (portão da fábrica)

**Antes de rascunhar, verifique se já existe algo equivalente.** Esta é a regra anti-"já temos" da fábrica.

1. Busque nas skills instaladas (Muse, Claude Code, Hermes, Antigravity) por nome, descrição e função. Use a busca de skills, não a memória.
2. Se existir equivalente:
   - Compare as duas (o que faz, quando dispara, tamanho, manutenção). Se a nova for **melhor**, marque como **SUBSTITUIÇÃO** — instale a nova, **mantenha a antiga**, e leve a comparação ao Marcus para ele decidir se a antiga sai. **Nunca apague a antiga por conta própria.**
   - Se for igual ou pior, descarte e anote o motivo em uma linha. Não crie duplicata.
3. Pesquise fontes e melhores práticas (documentação oficial, repositórios) — de preferência em paralelo, via subagentes quando disponíveis. **Regra sem fonte é apagada:** nenhuma regra, número de versão, preço ou procedimento entra na skill sem a fonte correspondente e a data da coleta. Se a descoberta falhar, recuse-se a inventar.
4. Cheque os MCPs e conectores disponíveis — se algum for útil para a pesquisa, use-o.

## Fase 2 — Escrever o SKILL.md

### Anatomia de uma skill (padrão da fábrica)

```
skill-name/
├── SKILL.md (obrigatório)
│   ├── frontmatter YAML (name, description — obrigatórios)
│   └── instruções em Markdown
└── Recursos empacotados (quando fizer sentido)
    ├── scripts/     — código executável para tarefas determinísticas/repetitivas
    ├── references/  — docs carregados sob demanda (quando ler, indicado no corpo)
    ├── examples/    — exemplos reais de entrada/saída
    └── assets/      — arquivos usados na saída (templates, fontes, imagens)
```

### Divulgação progressiva (3 níveis)

1. **Metadados** (nome + descrição) — sempre no contexto (~100 palavras).
2. **Corpo do SKILL.md** — quando a skill dispara. **Mantenha abaixo de 500 linhas.** Se estiver chegando perto, crie uma camada extra (`references/`) com ponteiros claros de quando ler cada arquivo. Para arquivos de referência com mais de 300 linhas, inclua um sumário.
3. **Recursos empacotados** — sob demanda, sem limite. Scripts executam sem precisar carregar no contexto.

### A descrição é o mecanismo de disparo

Toda a informação de "quando usar" vive na descrição — **não no corpo**. A descrição diz O QUE a skill faz E em que contextos ela dispara, com gatilhos explícitos e exclusões.

- Seja um pouco "insistente" (pushy): modelos tendem a *não* disparar skills quando deveriam. Escreva gatilhos amplos, inclusive para casos em que o usuário não nomeia a skill. Ex.: em vez de "Como criar um dashboard", escreva "Como criar um dashboard. Use esta skill sempre que o usuário mencionar dashboards, visualização de dados ou métricas internas, mesmo que ele não peça explicitamente um 'dashboard'."
- Inclua **quando NÃO usar** na descrição quando houver confusão provável com outra skill ou ferramenta.
- Limites formais (validados pelo `quick_validate.py`): descrição com no máximo 1024 caracteres, sem `<` ou `>`; nome em kebab-case, no máximo 64 caracteres, sem hífen duplo nem nas pontas.

### Seções obrigatórias (padrão da fábrica)

Toda skill da fábrica tem, nesta ordem:

1. **Banner de versão** no topo do corpo: `> **vX — instalada em DD/MM/AAAA…**` (data, aprovação, destino, estado).
2. **Quando usar (e quando NÃO usar)** — logo após o banner.
3. **O workflow** — passos numerados, com comandos exatos quando houver.
4. **Verificar antes de entregar** — como conferir o resultado, com os comandos exatos (renderizar → ler → conferir valores). Nunca entregar sem conferir de volta.
5. **O que NUNCA fazer** — travas de segurança e de processo, em negrito.
6. **Erros comuns** — footguns reais já observados, cada um com a correção exata e, quando possível, o porquê.
7. **Fechamento (resposta ao usuário)** — resumo curto em pt-BR, sem recapitular os passos.
8. **Decisões registradas** — numeradas, com data e motivo.
9. **Padrão mínimo de documento (obrigatório, se a skill produzir documento/planilha)** — título, caixa padronizada, fórmulas `.xlsx` com vírgula (nunca `;`, que dá Erro:508), verificação por recálculo no LibreOffice. Gerar ≠ entregar; conferir ≠ opcional.

### Guia de escrita

- **Imperativo + motivo.** Prefira o imperativo nas instruções, mas explique o *porquê* em uma frase quando o passo não for óbvio. Travas de segurança podem ser rígidas ("NUNCA…"); passos de método ganham o motivo ("Verifique o md5 no disco antes de concluir — o relato do executor não vale como prova").
- **ALWAYS/NEVER em caixa alta é sinal amarelo.** Se você está escrevendo tudo em caixa alta e com estruturas super rígidas, reenquadre: explique o raciocínio para o modelo entender por que aquilo importa. Modelos atuais têm boa teoria da mente — use isso.
- **Generalize, não overfite.** A skill será usada muitas vezes, em muitos prompts diferentes. Se ela só funciona nos exemplos testados, ela é inútil. Em vez de ajustes miúdos e super-restritivos, tente outra metáfora ou outro padrão de trabalho.
- **Mantenha o prompt enxuto.** Remova o que não está puxando peso. Leia os transcripts, não só as saídas finais — se a skill faz o modelo perder tempo com coisa improdutiva, corte essa parte e teste de novo.
- **Exemplos no formato Input/Output.** Exemplos concretos valem mais que parágrafos de explicação. Formato:
```markdown
**Exemplo 1:**
Input: <o pedido do usuário>
Output: <o resultado esperado>
```
- **Defina formatos de saída com template exato** quando a saída for padronizada:
```markdown
## Estrutura do relatório
Use SEMPRE este template exato:
# [Título]
## Resumo executivo
## Achados
## Recomendações
```
- **Defaults a evitar.** Toda skill de produção (documento, planilha, artefato, texto) lista 3–5 defaults genéricos do seu domínio que o modelo deve reconhecer e evitar. Ex.: para planilhas, "somar na mão em vez de fórmula" e "colar valor como texto".
- **Responder em português do Brasil.** Todas as skills da fábrica são em pt-BR, salvo citação literal de fonte em outra língua.
- **Versionamento.** A versão vive no **banner do corpo e no `skill-map.yaml`** — NÃO no frontmatter (o validador oficial rejeita a chave `version`). Incremente a versão a cada mudança de comportamento; correção de texto sem mudança de comportamento não incrementa.

### Compatibilidade

O campo `compatibility` do frontmatter (opcional, no máximo 500 caracteres) declara ferramentas e dependências exigidas. Use-o quando a skill exigir algo que nem todo ambiente tem (ex.: "Requer LibreOffice e pandoc; roda no Muse, não no Hermes"). O modelo de destino (Muse, Claude, Hermes, Antigravity) é registrado no banner e no mapa — não no frontmatter.

## Fase 3 — Validação (portões obrigatórios, antes de qualquer teste)

Nenhum rascunho vai para teste sem passar por estes portões, nesta ordem:

1. **Validação mecânica** — rode `scripts/quick_validate.py` (na pasta desta skill) no diretório da skill. Ele verifica: `SKILL.md` existe; frontmatter abre o arquivo; só as chaves permitidas (`name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`); nome em kebab-case ≤64 caracteres; descrição ≤1024 caracteres, sem `<>`. Se falhar, corrija antes de continuar.
2. **Scanner de segurança** — rode o scanner do Hermes (quando disponível) e faça um grep manual por padrões perigosos: `` !`comando` `` no corpo, `allowed-tools` pré-aprovando comandos, leitura de `.env`/chaves/segredos, `~/.ssh`, `~/.aws`, credenciais embutidas. Resultado DANGEROUS = não instala, sem override.
3. **Vetos da fábrica** — a skill NÃO pode: ler chaves ou dados privados; exigir ferramenta/serviço pago; ser de imagem (no Hermes, zero skills de imagem, para sempre); estourar 30 MB por item (teto do Hermes); subir documento de trabalho sensível para serviço externo (NotebookLM, Google etc.).
4. **Fontes e citações** — cada regra, número e procedimento tem fonte + data da coleta. Regra sem fonte é apagada.
5. **Privacidade** — marque no banner se a skill é privada (nunca vai para o repositório público) ou genérica/sanitizável.
6. **Tamanho** — skill destinada ao Hermes: ≤30 MB, e avalie RAM em execução (o teto real é RAM/CPU, não disco).

## Fase 4 — Teste leve (escada de testes — sempre)

A escada é cumulativa e barata. Suba só até onde o caso justificar:

1. **Comparação no papel (sempre)** — o que a skill faz vs. o jeito antigo, com os dados reais do caso. Anote o que foi medido e como.
2. **Smoke test / tarefa-prova (sempre, na instalação)** — rode a skill uma vez numa tarefa representativa e compare com o jeito antigo. Falhou → volta para a Fase 2 com o erro registrado.
3. **Teste canônico YAML (toda skill nova da fábrica)** — crie `references/health-tests/<skill>.yaml` com o esquema: `skill`, `modelo_alvo`, `input`, `expected` (`deve_conter` + `nao_deve_conter`), `timeout_segundos`, `tipo` (`estatico` | `funcional`). O `nao_deve_conter` precisa ser forte — um teste que sempre passa é pior que inútil (cria falsa confiança). Rode via `skill-health-check.py` ou manualmente.
4. **Teste isolado** — para checagens que mexem em estado (sync, saúde, instalação), use fixture isolada (`_sync-test`, `_health-test`): crie, provoque a condição, verifique, limpe. Nunca teste em produção.
5. **Eval completo com baseline (só na mais promissora)** — ver Fase 5. Não suba este degrau para toda skill: o custo não compensa.

**Regra de custo:** o teste leve usa zero ou quase zero requests do Hermes. Instalação no Hermes é por `scp` (byte-exato), nunca pedindo ao modelo para reproduzir arquivo grande pela ponte (ele reescreve e corrompe). Após corrigir por `scp`, monitore o md5 por ~10 min contra runners órfãos.

## Fase 5 — Evals profundos (só quando valer a pena)

Esta fase é o motor da `skill-creator` oficial, mantido aqui em forma condensada. Os scripts (`scripts/run_eval.py`, `run_loop.py`, `aggregate_benchmark.py`, `generate_report.py`, `improve_description.py`, `package_skill.py`, `quick_validate.py`), agentes (`agents/grader.md`, `comparator.md`, `analyzer.md`), o viewer (`eval-viewer/generate_review.py`) e os esquemas (`references/schemas.md`) já instalados na pasta desta skill continuam valendo — leia-os quando for executar cada passo.

### Casos de teste

Depois do rascunho, crie 2–3 prompts de teste realistas — o que um usuário real diria. Compartilhe com o usuário antes de rodar ("Aqui estão os casos de teste que quero tentar. Estão certos, ou quer adicionar mais?"). Salve em `evals/evals.json` (só os prompts por enquanto, sem assertions). Ver `references/schemas.md` para o esquema completo.

### Rodar e avaliar (uma sequência contínua — não pare no meio)

Organize os resultados em `<skill-name>-workspace/` como pasta irmã da skill, por iteração (`iteration-1/`, `iteration-2/`…) e por caso (`eval-<ID>/`).

**Passo 1 — Dispare todas as execuções em paralelo, no mesmo turno (com-skill E baseline).** Para cada caso, dois subagentes: um com a skill, um sem (baseline). Para skill nova, o baseline é "sem skill nenhuma". Para melhoria de skill existente, faça um snapshot da versão antiga antes de editar e aponte o baseline para o snapshot. Salve as saídas em `iteration-<N>/eval-<ID>/with_skill/outputs/` e `without_skill/outputs/` (ou `old_skill/outputs/`). Escreva um `eval_metadata.json` por caso (assertions podem começar vazias). Dê a cada eval um nome descritivo — use-o como nome do diretório, não só "eval-0".

**Passo 2 — Enquanto rodam, redija as assertions.** Não espere parado: crie assertions quantitativas e objetivamente verificáveis, com nomes descritivos (elas aparecem no viewer). Skills subjetivas (estilo, design) se avaliam qualitativamente — não force assertion no que precisa de julgamento humano. Atualize os `eval_metadata.json` e o `evals/evals.json`. Explique ao usuário o que ele vai ver no viewer.

**Passo 3 — Capture os dados de tempo na hora.** Quando cada subagente termina, a notificação traz `total_tokens` e `duration_ms`. Salve imediatamente em `timing.json` no diretório da execução — essa é a única oportunidade de capturar esses dados.

**Passo 4 — Grade, agregue e abra o viewer.** Grade cada execução com `agents/grader.md` (o `grading.json` usa exatamente os campos `text`, `passed`, `evidence` — o viewer depende deles). Para assertions verificáveis por programa, escreva um script em vez de conferir no olho. Agregue com `scripts.aggregate_benchmark` → `benchmark.json`/`benchmark.md` (pass_rate, tempo, tokens, média ± desvio-padrão e delta). Faça a análise com `agents/analyzer.md` (assertions que sempre passam nos dois configs não discriminam nada; evals de alta variância podem ser instáveis; tradeoff tempo/token). Abra o viewer com `eval-viewer/generate_review.py` (use `--static <saída>` quando não houver navegador/tela — o feedback vem como `feedback.json`). **Gere o viewer ANTES de avaliar os resultados você mesmo** — o humano vê os exemplos primeiro. Diga ao usuário: "Abri os resultados — a aba 'Outputs' mostra cada caso para você comentar, a aba 'Benchmark' mostra os números. Quando terminar, me avisa."

**Passo 5 — Leia o feedback.** Feedback vazio significa que o usuário achou bom. Concentre as melhorias nos casos com reclamação específica. Encerre o servidor do viewer quando terminar.

### Melhorar a skill (o coração do loop)

1. **Generalize a partir do feedback.** Não faça ajustes miúdos e super-restritivos para passar nos exemplos testados — a skill será usada em muitos prompts diferentes.
2. **Mantenha o prompt enxuto.** Remova o que não puxa peso.
3. **Explique o porquê.** Reenquadre MUSTs rígidos com o motivo (ver "Guia de escrita").
4. **Extraia trabalho repetido para scripts.** Se os 3 casos fizeram o subagente escrever o mesmo helper, escreva o script uma vez, ponha em `scripts/` e mande a skill usá-lo.

Depois de melhorar: aplique, rode todos os casos de novo numa nova `iteration-<N+1>/` (incluindo baselines), abra o viewer com `--previous-workspace` apontando para a iteração anterior, espere o review, leia o feedback, melhore de novo. Pare quando o usuário disser que está bom, quando o feedback vier vazio, ou quando não houver progresso significativo.

### Comparação cega (opcional, avançado)

Quando a pergunta for "a nova versão é *realmente* melhor?", use `agents/comparator.md` + `agents/analyzer.md`: um agente independente julga duas saídas sem saber qual é qual. Opcional, exige subagentes, e o review humano geralmente basta.

### Otimização da descrição

A descrição é o mecanismo de disparo — depois de criar ou melhorar a skill, ofereça otimizar.

**Versão leve (padrão da fábrica):** crie 10 queries realistas — 5 que *devem* disparar e 5 que *não devem* (near-misses: compartilham palavras-chave mas precisam de outra coisa). Teste à mão se a descrição dispara certo. Registre no `registro-skills.md`. Não faça queries óbvias demais nos negativos ("escreva uma função fibonacci" como negativo de uma skill de PDF não testa nada).

**Versão completa (só para skills críticas):** 20 queries (10/10), revisão com o usuário via `assets/eval_review.html`, loop automático com `scripts.run_loop` (60% treino / 40% held-out, cada query 3×, até 5 iterações, `best_description` escolhido pelo score de teste). Use o modelo da sessão atual no `--model`. Aplique o resultado e mostre antes/depois com os scores.

**Como o disparo funciona:** o modelo só consulta skills para tarefas que não resolve facilmente sozinho. Queries simples ("leia o arquivo X") não disparam skill mesmo com a descrição perfeita — as queries de eval precisam ser substanciais o bastante para o modelo se beneficiar da skill.

## Fase 6 — Aprovação e instalação (portão do Marcus)

**Nada é instalado sem o Marcus ver e aprovar.** O fluxo:

1. Apresente ao Marcus: o rascunho, o que a skill faz, onde vai morar (cópia-mãe), o resultado do teste leve (e do eval, se houver) e, se for substituição, a comparação com a antiga.
2. Com a aprovação, instale no modelo certo (Muse: `~/workspace/custom-skills/`; Claude Code: `~/.claude/skills/`; Hermes: só o que couber em 1 GB, via `scp` byte-exato + verificação de md5; Antigravity: agentes padrão, nunca custom sem avisar o Marcus).
3. **Cópia-mãe e mapa:** cada skill mora ONDE VAI SER USADA; duplicar só quando dois modelos realmente usam a mesma coisa — aí uma é a cópia-mãe e as outras copiam dela. Registre no `skill-map.yaml` (campos: `name`, `master_owner`, `replicas`, `version`, `last_sync`, `status`, `repo`) e no `registro-skills.md`.
4. **Verificação pós-instalação:** confirme no disco (md5) + tarefa-prova. Nunca diga "instalado" sem as duas. Monitore o md5 por ~10 min após `scp` para o Hermes (runners órfãos).
5. **Memória por skill:** guarde a experiência de uso ao lado da skill (`.memory.md` ou entrada no registro) — o que funcionou, o que falhou, quando revisar.

## Fase 7 — Operação contínua (depois de instalada)

- **Monitoramento:** o `skill-health-monitor` roda a checagem diária (estática + smoke nas críticas). O `skill-sync-bridge` detecta drift entre cópias. Silêncio quando está tudo ok — só log. Alerta urgente só em falha real.
- **Aposentadoria/substituição:** quando uma skill nova substitui uma antiga, mantenha a antiga até o Marcus decidir. Nunca apague por conta própria.
- **Revisão:** revisite a skill quando o trabalho mudar. Se o trabalho mudou, a skill muda — ou morre.

## O que NUNCA fazer

- **Nunca instalar sem aprovação do Marcus** — nem rascunho "só para testar" em produção.
- **Nunca criar duplicata sem checar o inventário** — fundir antes de criar.
- **Nunca pedir ao Hermes para reproduzir arquivo grande pela ponte** — o modelo reescreve e corrompe; arquivo grande vai por `scp` byte-exato.
- **Nunca dizer "instalado" sem verificação no disco + tarefa-prova.**
- **Nunca reenviar uma tarefa sem conferir no disco o que aconteceu com a anterior** — `timeout` e `failed` na ponte NÃO significam que nada foi feito.
- **Nunca inventar procedimento, API, número de versão ou preço sem fonte** — regra sem fonte é apagada.
- **Nunca incluir leitura de chaves, segredos ou dados privados numa skill** — nem `.env`, nem `~/.ssh`, nem `allowed-tools` pré-aprovando comandos não auditados.
- **Nunca criar agente custom no Antigravity sem avisar o Marcus** — custom queima ~4× a cota do plano Starter grátis.
- **Nunca subir documento de trabalho sensível para serviço externo** (NotebookLM, Google etc.) durante a pesquisa ou o teste.
- **Nunca escrever a skill em inglês** — o padrão da fábrica é pt-BR (salvo citação literal).
- **Nunca prometer eval completo para toda skill** — a escada de testes existe para economizar tokens; eval com baseline é só para a mais promissora.
- **Nunca gerar o viewer depois de avaliar sozinho** — o humano vê os exemplos primeiro.

## Erros comuns

- **Descrição só com "o que faz"** — a skill não dispara. Corrija com gatilhos + exclusões (Padrão 1).
- **SKILL.md com mais de 500 linhas sem camada extra** — divida em `references/` com ponteiros de quando ler.
- **Código inline que deveria ser script** — se o procedimento se repete em 2+ casos de teste, vire script em `scripts/`.
- **Assertion que sempre passa** — não discrimina nada e cria falsa confiança. Use `nao_deve_conter` forte.
- **Testar em produção em vez de fixture isolada** — use `_sync-test` / `_health-test` e limpe depois.
- **Overfit nos casos de teste** — a skill passa nos 3 casos e falha no 4º uso real. Generalize.
- **Esquecer o `timing.json`** — os dados de tokens/duração só chegam na notificação de conclusão; depois, não há como recuperar.
- **`version:` no frontmatter** — o validador oficial rejeita. Versão vai no banner + mapa.
- **Dizer que o eval "provou" que a skill é boa com 1 caso só** — 2–3 casos no mínimo, e baseline em paralelo.

## Fechamento (resposta ao usuário)

Ao terminar um rascunho ou uma melhoria, responda em pt-BR, curto, com: o que foi criado/mudado, onde está o rascunho, o resultado do teste leve (passou/falhou, com números), e o que falta (aprovação do Marcus). Nunca recapitule os passos.

## Decisões registradas

1. **09/12/2026 — Rascunho v2.0 da fábrica.** Adaptação da `skill-creator` oficial (idêntica à instalada) ao padrão da fábrica, a partir do estudo `estudo-skills-anthropic-claude.md`. Mantido o motor de evals; adicionados os portões da fábrica. Aguardando aprovação do Marcus para substituir a instalada.
2. **09/12/2026 — Versão fora do frontmatter.** `version:` não vai no frontmatter (o `quick_validate.py` oficial rejeita a chave); vive no banner + `skill-map.yaml`.
3. **09/12/2026 — Escada de testes.** Eval com baseline só para a mais promissora; o padrão da fábrica é o teste leve (papel → smoke → canônico YAML).
4. **09/12/2026 — Nome preservado.** O `name` continua `skill-creator` — é uma atualização da skill instalada, não uma skill nova.

## Padrão mínimo de documento (obrigatório)

Todo documento ou planilha produzido com esta skill segue o padrão mínimo: título, caixa padronizada, fórmulas `.xlsx` com vírgula (nunca `;`), totais presentes e conferidos por recálculo no LibreOffice antes de entregar. Gerar ≠ entregar; conferir ≠ opcional.
