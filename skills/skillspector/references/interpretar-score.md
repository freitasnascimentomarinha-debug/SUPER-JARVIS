# Interpretar o score 0–100 e os achados do SkillSpector

Fonte: README do SkillSpector v2.13.8 (09/12/2026). Tudo abaixo é do modo
estático (`--no-llm`); com LLM os analisadores semânticos entram e o score
pode mudar — esta skill não usa esse modo.

## Como o score é calculado

Cada achado ativo (depois de aplicar o baseline de supressão) soma pontos
pela severidade, ponderados pela confiança (0 a 1):

| Severidade do achado | Pontos-base |
|----------------------|-------------|
| CRITICAL | 50 |
| HIGH | 25 |
| MEDIUM | 10 |
| LOW | 5 |

Ajustes: dentro de cada ID de regra, só os 3 primeiros achados contam
integralmente — o 1º vale 100%, o 2º 50%, o 3º 25%; os demais aparecem no
relatório mas não somam. Achado num arquivo executável (script) ganha
multiplicador de 1,3×. O total é arredondado para baixo e limitado a 100.
Algumas condições (ex.: conteúdo executável excluído da análise) impõem um
score mínimo.

## Bandas de score, severidade e recomendação

| Score | Severidade | Recomendação do scanner |
|-------|-----------|-------------------------|
| 0–20 | LOW | SAFE |
| 21–50 | MEDIUM | CAUTION |
| 51–80 | HIGH | DO_NOT_INSTALL |
| 81–100 | CRITICAL | DO_NOT_INSTALL |

No JSON: `risk_assessment.score`, `risk_assessment.severity` (banda do
score), `risk_assessment.max_issue_severity` (maior severidade entre os
achados, ou `NONE` sem achados) e `risk_assessment.recommendation`.

**Atenção:** um scan incompleto ou degradado pode mudar uma recomendação
`SAFE` para `CAUTION` mantendo score e severidade. Ou seja: score 0 com
`is_complete: false` NÃO é liberação — é CAUTION até entender o porquê.

## Códigos de saída do CLI

| Exit | Significado |
|------|-------------|
| 0 | Scan completo, score ≤ 50 (SAFE ou CAUTION), nenhum portão estrito disparou |
| 1 | Score > 50, ou `--fail-on-findings` achou algo, ou `--fail-on-incomplete` achou análise parcial, ou `--min-coverage` abaixo do piso |
| 2 | Erro (entrada inválida, fonte ilegível, falha interna) |

Por padrão, 0 agrupa SAFE e CAUTION — por isso o portão desta skill lê o
JSON e decide pela `recommendation`, não só pelo exit code.

## O que fazer com cada severidade de achado

| Severidade | Ação padrão |
|-----------|-------------|
| CRITICAL | Bloquear e descartar. Avisar o usuário com regra, arquivo e linha. Ex.: P5, RA1, AST1/AST8, TT3/TT5, YR1/YR2. |
| HIGH | Bloquear até corrigir e re-escanear. Ex.: P1/P2/P3, E2/E4, SC2/SC3/SC4/SC8/SC9, AST2–AST5/AST9, TT1/TT4. |
| MEDIUM | Avaliar um por um com o usuário; corrigir quando simples. Ex.: P4, E1, PE2, TR1, AST6/AST7. |
| LOW | Anotar no relatório; instalar ou corrigir na próxima revisão. Ex.: SC1, PE1, LP4. |

## Portão de instalação (política de instalação cautelosa)

| `recommendation` | Ação | `gate-install.py` |
|------------------|------|-------------------|
| `SAFE` | permitir | ALLOW (exit 0) |
| `CAUTION` | avisar / perguntar ao usuário | WARN (exit 2) |
| `DO_NOT_INSTALL` | bloquear | BLOCK (exit 1) |

O portão só libera quando o scan executou (`execution_successful: true`),
foi estático (`metadata.llm_requested: false`) e está completo
(`analysis_completeness.is_complete: true`). Qualquer outra coisa é exit 2
— não se libera instalação no escuro.

## Falsos positivos e baseline

Achado conhecido e aceito (ex.: `curl | bash` legítimo e documentado) não
se apaga do relatório — registra-se num baseline e o re-scan só mostra o
que for novo:

```bash
skillspector baseline ./minha-skill/ -o .skillspector-baseline.yaml
skillspector scan ./minha-skill/ --no-llm --baseline .skillspector-baseline.yaml
skillspector scan ./minha-skill/ --no-llm --baseline .skillspector-baseline.yaml --show-suppressed
```

O baseline pode usar regras glob (por ID de regra, caminho ou mensagem) ou
fingerprint exato. Mudar a skill ou a versão do SkillSpector reativa o
achado até nova revisão — é de propósito.

## Por que um scan fica "parcial" (`is_complete: false`)

Causas comuns, vistas no smoke test de 09/12/2026:
- A skill referencia arquivos que só existem em tempo de execução (ex.:
  `memoria-lojas.json`, checkpoint JSON, nome de print) — o scanner marca
  `reference_missing` nas linhas do SKILL.md. É esperado; não é bloqueio
  por si só, mas o portão exige entender o motivo antes de liberar.
- Conteúdo executável excluído da análise (ex.: `.pyc` dentro de
  `__pycache__/`): além de parcial, gera achado HIGH (SC8/SC9) e impõe
  score mínimo. Corrigir é apagar o bytecode, não suprimir o achado.
- Cobertura: `analysis_completeness.coverage_percent` mostra quanto dos
  componentes foi inspecionado; `analyzer_statuses` mostra qual analisador
  completou, falhou ou ficou desabilitado (no modo estático, os semânticos
  aparecem como `disabled` — esperado).
