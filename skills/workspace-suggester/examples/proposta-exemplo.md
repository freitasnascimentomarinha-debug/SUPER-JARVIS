# Exemplo de proposta — painel de clima (formato exato da saída)

> Gerado por `scripts/generate_preview.py` a partir de uma proposta com
> confiança 0,70 (tema "vai chover?" 5x em 14 dias, última há 1 dia).
> Use este formato como modelo — não invente outro.

# Clima Rio — Penha

**Ação:** Criar um espaço novo

**Por quê:** Você pediu sobre 'clima-chuva' 5x nos últimos 14 dias.

**Confiança:** 0.70 (mínimo para propor: 0,60) | **Prioridade (ganho/esforço):** 3.0

**Evidência (o que você perguntou):**
- “vai chover hoje?”
- “temperatura agora”

**O espaço teria:**
- Agora (weather_current) — fonte: open-meteo
- Alerta de chuva (precipitation_forecast) — fonte: open-meteo
- Resumo do dia (weather_daily) — fonte: open-meteo

**Privacidade:** 100% local; nenhuma chave obrigatória. Open-Meteo é gratuito e sem cadastro.

**Responder:** [Aceitar] [Editar] [Adiar 7d] [Dispensar]

---

## Como apresentar no Painel dos Jarvis (lote semanal)

> **Sugestão da semana:** Vi que você pergunta sobre chuva todo dia, sempre
> por volta das 7h. Quer um painel de clima? (confiança 0,70 — 5 perguntas
> nos últimos 14 dias). [Aceitar] [Editar] [Adiar 7d] [Dispensar]
