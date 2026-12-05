#!/usr/bin/env bash
# VOICE_ID: troque pelo ID da SUA voz oficial (exemplo abaixo: Honest Log).
# OFFICIAL_VOICE_ID="avocado_v2:vd2_r8_rep1k_a042_v068_28k_g5k"

# Verifica se o serviço de voz nativo do Muse voltou ao normal.
# Renderiza uma frase curta de teste; exige 2 sucessos seguidos, porque o
# serviço está instável e um acerto isolado não prova recuperação.
set -euo pipefail
source "$HATCH_HOOK_RUNTIME"

STATE_FILE="$HOME/hooks/state/tts-recovery-count.json"
TMP_AUDIO="/tmp/tts-hook-test.mp3"

if printf '%s' "Teste de voz." | /opt/hatch/bin/tts speak --voice avocado_v2:vd2_r8_rep1k_a042_v068_28k_g5k --output "$TMP_AUDIO" --text-stdin --language pt_BR >/dev/null 2>&1 \
  && [ -s "$TMP_AUDIO" ]; then
  ok=1
else
  ok=0
fi
rm -f "$TMP_AUDIO"

count=0
if [ -f "$STATE_FILE" ]; then
  count=$(jq -r '.count // 0' "$STATE_FILE" 2>/dev/null || echo 0)
fi

if [ "$ok" = "1" ]; then
  new_count=$((count + 1))
  log "observation" "{\"tts\":\"ok\",\"consecutive\":$new_count}"
  if [ "$new_count" -ge 2 ]; then
    if [ "$HATCH_HOOK_DRY_RUN" != "1" ]; then
      rm -f "$STATE_FILE"
    fi
    disable_after_run
    wake "tts-recovered" "{\"consecutive\":$new_count}"
  else
    if [ "$HATCH_HOOK_DRY_RUN" != "1" ]; then
      mkdir -p "$HOME/hooks/state"
      printf '{"count":%s}' "$new_count" > "$STATE_FILE"
    fi
    silent "tts-ok-once" "{\"consecutive\":$new_count}"
  fi
else
  log "observation" "{\"tts\":\"failed\"}"
  if [ "$HATCH_HOOK_DRY_RUN" != "1" ]; then
    rm -f "$STATE_FILE"
  fi
  silent "tts-still-down" '{}'
fi
