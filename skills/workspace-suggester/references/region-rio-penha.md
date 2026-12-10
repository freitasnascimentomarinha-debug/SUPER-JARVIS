# Camada Região — Rio de Janeiro / Penha

A camada 2 de percepção não depende do chat: morar num lugar já diz o que
é útil ali. Este arquivo documenta a região do usuário (configurável —
trocar cidade/bairro muda a camada, não a skill).

## 1. Configuração (padrão do usuário)

```yaml
region:
  city: "Rio de Janeiro"
  neighborhood: "Penha"
  timezone: "America/Sao_Paulo"
  coords: {lat: -22.84, lon: -43.26}   # Penha, RJ (Open-Meteo)
```

## 2. O que a região sugere (sem esperar o chat pedir)

| Necessidade | Fonte | Status |
|---|---|---|
| Chuva / temperatura | Open-Meteo (grátis, sem chave) | Confirmado — usado no Tempo e Notícias |
| Conta de luz | Light — API oficial / Infosimples | **Verificar** — rota de pesquisa do Hermes, não confirmada |
| Conta de água | Águas do Rio — Infosimples | **Verificar** — rota de pesquisa, não confirmada |
| Telefone | Vivo/Claro/TIM — Infosimples | **Verificar** — rota de pesquisa, não confirmada |
| Transporte | SuperVia, MetrôRio, BRT — horários e alertas | **Verificar** — sem API única confirmada |
| Notícias do RJ | Feeds de notícias | Verificar feed por feed |
| Alerta de chuva forte | Defesa Civil / COR-Rio (canais oficiais) | **Verificar** — hoje o Tempo e Notícias não tem boletim oficial; a skill pode propor esse espaço |

## 3. Alertas oficiais (ideia além — §3.3.7 do desenho juntado)

Defesa Civil e COR-Rio para chuva forte no RJ: hoje o Tempo e Notícias não
tem boletim oficial. Quando a camada região detectar que a pessoa mora numa
área de risco de chuva, a skill pode propor um espaço (ou um bloco do espaço
do dia) com os alertas oficiais — **depois de confirmar que o canal oficial
existe e é legível** (não inventar feed).

## 4. Regras da camada

1. A região **sugere**, não impõe: o padrão regional vira sinal (como um app
   identificado), mas a proposta só sai com confiança ≥ 0,6 e aceite da pessoa.
2. Região sozinha não cria espaço: ela combina com a camada 1 (a pessoa
   perguntou sobre chuva 2x + mora no Rio = confiança maior) ou com a camada
   3 (ela usa app de tempo + mora no Rio = o painel de clima é óbvio).
3. Trocar de cidade/bairro: atualizar a configuração acima e os templates que
   dependem de coordenadas/provedores. Nada no código da skill muda.
