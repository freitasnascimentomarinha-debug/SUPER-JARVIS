---
name: diagnostico-voz-nativa
description: Diagnóstico e recuperação da voz nativa do Muse quando o serviço de TTS embutido fica instável — teste de estabilidade entre vozes, regras de contorno para renders, voz temporária com aviso, e monitoramento automático da volta da voz oficial. Use quando os áudios do Muse começarem a falhar (recusa ou corte no meio), quando o usuário disser que a voz não é a dele ou está estranha, ou quando for preciso descobrir qual voz está estável no momento.
---

# Diagnóstico da voz nativa

## Quando usar
- Os áudios do Muse começam a falhar: o TTS recusa o render ("refused", sem áudio) ou corta no meio ("stopped partway").
- O usuário diz que a voz não é a dele, que a voz está estranha, ou pergunta se a voz voltou.
- É preciso descobrir se o problema é só da voz dele ou do serviço inteiro — e qual voz está estável no momento.

## A voz oficial e as vozes conhecidas
- **Voz oficial do usuário: Honest Log, brasileira** — ID `avocado_v2:vd2_r8_rep1k_a042_v068_28k_g5k` (masculina, brasileira, grave, sincera). É a voz de todas as respostas normais em áudio — substitua pelo ID da sua voz oficial. **Nunca trocar a voz escolhida por ele sem ele pedir.**
- Outras vozes brasileiras conhecidas (amostras entregues em 2026-12-04):
  - **Devoted Bowl** — `avocado_v2:vd2_tender_keepsake` (terna, tom médio). Exemplo de voz temporária aprovada em 2026-12-05.
  - **Genial Custard** — `avocado_v2:vd2_r82_rep5k_2498_v068_28k_g5k` (grave, composta).
- **Helio** — `avocado_v2:MAI_03`. Outra voz nativa, mas NÃO é brasileira e NÃO é a voz dele. Nunca usar para os áudios dele nem para os testes de monitoramento.

## Sintomas da instabilidade (verificado 2026-12-05)
- O backend de TTS da plataforma degradou a partir das 10:54 de 2026-12-05: um texto idêntico, que renderizava bem às 08:44, falhou 2x às 11:30 cortando em pontos diferentes.
- Medido: 11 chamadas, 8 OK; até 36 palavras 8/9; ~50 palavras 0/2.
- As falhas são **intermitentes e aleatórias por voz**: a mesma voz falha 4x seguidas e depois renderiza; outra voz funciona na hora. Uma única recusa NÃO prova que a voz está fora — e um único acerto NÃO prova que voltou.

## Comando de render
```bash
/opt/hatch/bin/tts speak --voice <ID> --output <arquivo.mp3> --text-stdin --language pt_BR
# texto via stdin; --speed 1–200 (padrão 100). Não há controle de emoção/intensidade.
```

## Regras de contorno do TTS (enquanto o serviço estiver instável)
1. **Responder primeiro, trabalhar depois** — bolha curta de confirmação imediata ao receber um áudio, e só então o trabalho pesado.
2. **Uma ideia por bolha, no máximo ~25 palavras por render** (até 36 passou 8/9; ~50 falhou 0/2).
3. **"Stopped partway": nunca repetir o texto idêntico** — dividir em duas metades e renderizar cada uma separada.
4. **"Refused": tentar de novo uma vez** (é intermitente); se recusar 2x, encurtar o texto.
5. **Nunca juntar pedaços com ffmpeg** — a emenda zera o tom no começo das frases.
6. **Não trocar a voz** — a voz pedida é a Honest Log; trocar só com o procedimento de fallback abaixo, com aviso.

## Procedimento — teste de estabilidade (para descobrir qual voz está firme)
Use quando o usuário pedir para verificar se alguma voz está sem oscilação, ou antes de escolher uma voz temporária. Não pule etapas: um teste de uma única chamada não prova nada.
1. Escolha as vozes candidatas: a oficial (Honest Log) + as outras brasileiras conhecidas (Devoted Bowl, Genial Custard) + Helio como controle.
2. Faça **3 rodadas**. Em cada rodada, renderize a **mesma frase curta** em cada voz, em paralelo (uma chamada por voz por rodada). Frase usada em 2026-12-05: "Teste de estabilidade número um / dois / três."
3. Anote OK ou FALHOU por voz e por rodada. Grave os arquivos em `/tmp/voice-stability/<voz>-<rodada>.mp3`.
4. Interprete pela tabela abaixo. Resultado medido em 2026-12-05 13:43–13:44: Devoted Bowl 3/3, Honest Log 2/3, Genial Custard 0/3, Helio 0/3.

### Tabela de interpretação
| Resultado | Leitura | Ação |
|---|---|---|
| 3/3 | Voz mais estável no momento | Pode ser usada como voz temporária (com aprovação do usuário e aviso) |
| 2/3 | Ainda pisca | Não é confiável como temporária; continuar tentando a oficial primeiro |
| 1/3 | Muito instável | Não usar |
| 0/3 | Fora do ar no momento | Não usar; pode voltar sozinha — o serviço oscila por voz e por hora |

## Fallback — voz temporária (só com aprovação do usuário)
1. Apresente o resultado do teste de estabilidade e ofereça a voz 3/3 como temporária.
2. Se o usuário aprovar, use a voz temporária nas respostas em áudio a partir daí.
3. **AVISAR a troca de voz na primeira resposta com a voz reserva:** dizer que o serviço nativo está fora do ar e que a voz diferente é temporária — para ninguém achar que o Muse quebrou, ficou maluco ou mudou de voz sozinho.
4. A voz oficial continua sendo a Honest Log e volta assim que firmar. Continuar testando a voz oficial primeiro em cada resposta.
5. Se nenhuma voz nativa estiver estável (todas 0/3 ou 1/3), o fallback local é um TTS instalado na máquina (Phonon, voz Kauã; alternativa feminina: Isadora) — também temporário e também com aviso.

## Monitoramento — avisar quando a voz oficial voltar
1. Instale o script `scripts/tts-recovery-check.sh` desta skill em `~/hooks/scripts/`.
2. Registre um hook de evento com ele (poll a cada 15 min, 900 s). O script testa **somente a voz oficial** e exige **2 acertos seguidos** para declarar recuperação — um acerto isolado não basta, porque o serviço pisca.
3. Quando recuperar, o hook acorda um agente, que verifica com um render novo e avisa o usuário com o áudio de teste anexado — e a voz oficial volta a ser usada.
4. **Nunca testar ou monitorar com outra voz que não a oficial do usuário** (o erro cometido em 2026-12-05: o monitor testava com Helio e avisou "voltou" com a voz errada).
5. O hook se desativa sozinho ao declarar a recuperação (`disable_after_run`); se a voz voltar a oscilar depois, religue o monitoramento.

## Volta para a voz oficial
- Quando o monitor confirmar a recuperação (2 acertos seguidos + verificação com render novo), volte a usar a Honest Log em todas as respostas e avise o usuário com um áudio de teste nela.
- Se o usuário ouvir o teste e disser que não é a voz dele, pare: confira o voice ID usado no render contra o ID registrado nesta skill antes de qualquer outra hipótese.

## Armadilhas comuns (aprendidas na prática)
- **Um acerto não é recuperação e uma recusa não é morte:** o serviço pisca por voz e por hora. Só o teste de estabilidade (3 rodadas) e o monitor (2 seguidos) dão veredicto.
- **Testar com a voz errada invalida tudo:** o monitor e os testes de estabilidade só valem se usarem a voz oficial para a recuperação — e todas as candidatas para a comparação.
- **Não existe comando para listar vozes** no CLI do TTS — os IDs conhecidos estão nesta skill; voz nova exige buscar no catálogo e entregar amostras para o usuário escolher de ouvido.
- **Áudio gerado não é áudio entregue:** só vale quando o anexo está na resposta enviada.
- **Não tente "consertar" juntando pedaços com ffmpeg** — a emenda zera o tom no começo das frases.
- Se a instabilidade persistir por mais um dia, escalar via feedback à equipe do Muse (skill muse-feedback).
