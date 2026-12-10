# MVP — fases 1–6 do Hermes + dedup + espaço do dia

O MVP é o do Hermes (relatório `relatorio-skill-workspace-suggester-hermes-2026-12-10.md`,
§2.9), **mais** dedup contra espaços existentes **mais** o primeiro espaço do
dia (ajuste da junção). Prazo estimado dele: 2 semanas.

## 1. As 6 fases (Hermes)

| Fase | Entregável | Critério de pronto |
|------|------------|-------------------|
| **1. Esqueleto + Cron** | Skill registrada no Hermes, cron 6h rodando, ops_feed publicando `approval_required` | `hermes skill list` mostra workspace-suggester; cron roda sem erro; evento aparece no feed |
| **2. Detecção de Padrões (Weather)** | `detect_patterns.py` detecta "chuva/temperatura" ≥3x/14d → gera proposta | Teste: 5 perguntas simuladas → confiança 0,8 → proposta criada |
| **3. Template Weather + Open-Meteo** | `templates/clima-chuva.yaml` + chamada Open-Meteo (grátis, sem chave) → workspace funcional | Preview abre; widget mostra o tempo real Rio/Penha |
| **4. Feedback Loop Telegram** | Comandos `/ws-accept`, `/ws-dismiss`, `/ws-snooze 7d` funcionando via bot | Marcus aceita → workspace gerado em `~/.hermes/workspaces/` |
| **5. Template Utility Bills (Light)** | `templates/contas-casa.yaml` + wrapper Infosimples | Marcus edita → preenche login/senha na UI → widget mostra a conta real |
| **6. Integração Ponte Jarvis** | Jarvis envia sinal JSON → skill processa → outbox/result | Round-trip: Jarvis deposita inbox → cron processa → outbox tem sugestão |

## 2. O que a junção acrescentou ao MVP

| Item | O que é | Critério de pronto |
|------|---------|-------------------|
| **7. Dedup** | `score_proposal.py` lê `spaces.json` e vira "melhorar" quando o espaço já existe | Proposta de Finanças com Finanças existente → tipo `improve` |
| **8. Primeiro espaço do dia** | `templates/espaco-do-dia.yaml` (clima+agenda+contas+notícias) | Preview do espaço do dia abre com os 4 blocos |

## 3. Ponte Jarvis → Hermes (formato do sinal)

- Jarvis deposita o JSON de sinais em `~/.hermes/ops-center/inbox/workspace-signals-<timestamp>.json`
- O cron `bridge-inbox` (5 min) processa → roda a skill
- Resultado em `outbox/workspace-suggestion-<id>.md` + `results/workspace-suggestion-<id>.json`
- Jarvis lê o outbox e apresenta ao Marcus (Telegram/WhatsApp)

## 4. Recursos estimados (VM Oracle 1 GB RAM)

| Componente | RAM estimada |
|---|---|
| Skill core (Python, heurísticas) | ~30 MB |
| Cron 6h | ~10 MB pico |
| APIs (Open-Meteo, Infosimples) | ~20 MB |
| Armazenamento local (JSON) | ~5 MB |
| **Total adicional** | **~65 MB** |

Nenhum download pesado. Open-Meteo é grátis e sem chave. Infosimples usa
token do usuário (não incluso). Sem modelo LLM — só heurísticas.

## 5. O que falta para o MVP no Hermes (decisão do Marcus)

1. **Aprovação do desenho** — feita (09/12/2026, noite). Falta a aprovação desta skill (v1.0) como rascunho.
2. **Instalação no Hermes via `scp` byte-exato** (nunca pedir ao modelo para reproduzir arquivo grande pela ponte) + verificação de md5 + monitoramento do md5 por ~10 min contra runners órfãos.
3. **Registro no ops-center** — task com as fases 1–8 acima.
4. **Teste real** — primeiro espaço sugerido de verdade (clima ou contas), com o Marcus aceitando ou dispensando.
5. **Verificação das rotas de API** — Infosimples (Light/Águas do Rio/telefonia), HathData e API oficial da Light são rotas de pesquisa, não confirmadas. A fase 5 só anda depois de verificar.
6. **Fora do MVP (fase 2+)** — templates Finanças e Rotina completos, NER avançado, aprendizado de preferências, multi-usuário (família/condomínio), dashboard visual estilo Glance.

## 6. O que esta cópia (Muse) já tem e o que não tem

- **Tem:** SKILL.md, os 5 scripts, os 9 templates, as referências, o exemplo de proposta e o teste de saúde. Tudo validado e testado com fixture (ver relatório de criação).
- **Não tem (só no Hermes):** o cron de 6h, os comandos de Telegram, a ponte de inbox/outbox e o registro no ops-center. Isso é instalação — depende da decisão do Marcus.
