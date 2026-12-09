---
name: skillspector
allowed-tools: Read, Bash, env
description: "Escaneia a segurança de uma skill antes de instalar, com o SkillSpector da NVIDIA (análise estática, sem LLM e sem chave de API). Use antes de instalar qualquer skill — de repositório, zip ou diretório local — para detectar prompt injection, exfiltração de dados, escalonamento de privilégio, supply chain e outros 71 padrões em 17 categorias. Dispara para 'escanear skill', 'vetar skill', 'skill é segura', 'auditar skill antes de instalar', 'scan de segurança de skill'. NÃO use para instalar a skill (só avalia) nem para análise com LLM (esta skill é só estática)."
---

# SkillSpector — Scanner de Segurança de Skills, Vetting Antes de Instalar, Prompt Injection, Exfiltração e Supply Chain

> **v1.0 — criado em 09/12/2026.** Ferramenta: [SkillSpector](https://github.com/NVIDIA/SkillSpector) v2.13.8, da NVIDIA, licença Apache-2.0, 29.291 estrelas no GitHub (vetado em 09/12/2026 — passa folgado na regra de ouro: nada de skill com 0 estrelas e sem histórico). **Só análise estática: sem LLM, sem chave de API, sem credencial.** O scan NÃO substitui o vetting por estrelas/histórico/licença — complementa: uma skill pode ter muitas estrelas e ainda carregar um padrão malicioso.

## Quando usar (e quando NÃO usar)

**Use quando:**
- Antes de instalar QUALQUER skill — de repositório Git, arquivo `.zip` ou diretório local — no Muse ou no agente de vigia
- O usuário (ou o seu agente de vigia) trouxer uma skill candidata e perguntar "é segura?"
- Uma skill já instalada começar a se comportar de forma estranha e precisar de auditoria
- For montar o portão (gate) do pipeline de instalação: só instala o que passar no scan

**NÃO use quando:**
- Para instalar a skill — o SkillSpector só avalia; a instalação é outro passo (e, no agente de vigia, centralizada pelo coordenador)
- Para análise semântica com LLM — esta skill é **só estática** por decisão (nada que exija chave de API). Se um dia o usuário pedir a análise com LLM, isso é outra configuração, com credencial dele
- Para escanear outra coisa que não seja skill (código de projeto, por exemplo) — a ferramenta até aceita, mas o score e as categorias são pensados para skills

## Pré-requisito: ferramenta instalada (uma vez só)

O SkillSpector é um CLI Python (precisa de Python 3.12 ou 3.13 — o 3.14/3.15 não tem wheel pré-compilado do `yara-python` e a instalação quebra). Instale-o num venv (ex.: `~/workspace/venvs/skillspector/`, ~329 MB — é o peso das dependências, não da skill; a skill em si tem menos de 1 MB). Para instalar (de novo) ou instalar no agente de vigia, rode:

```bash
bash scripts/install-skillspector.sh
```

O script cria o venv, instala `skillspector` via pip e confere com `skillspector --version`. No agente de vigia falta o `pip` (e o `ensurepip`) — o script faz o bootstrap com `get-pip.py`. Detalhes e números do agente de vigia em `references/instalacao-agente-leve.md`.

## Como rodar o scan (comando exato)

**Jeito rápido (wrapper, gera JSON + Markdown e já mostra o veredito):**

```bash
bash scripts/scan-skill.sh <alvo> [diretorio-dos-relatorios]
```

`<alvo>` pode ser um diretório local, um `SKILL.md`, um `.zip` ou uma URL de repositório Git. Exemplo:

```bash
bash scripts/scan-skill.sh ~/workspace/custom-skills/minha-skill
```

**Jeito direto (o comando que o wrapper executa por baixo):**

```bash
~/workspace/venvs/skillspector/bin/skillspector scan <alvo> --no-llm --format json --output relatorio.json
```

O `--no-llm` é obrigatório nesta skill: é ele que garante o modo estático, sem credencial. Para ver o relatório legível em Markdown, troque `--format json` por `--format markdown`. Para escanear uma coleção inteira (cada subdiretório como uma skill), acrescente `--recursive`.

**Portão de instalação (gate automático — decide instalar ou bloquear):**

```bash
python3 scripts/gate-install.py <alvo>
```

Saída: `ALLOW` (instalar), `WARN` (só com decisão do usuário) ou `BLOCK` (não instalar). O script usa `--fail-on-incomplete` e só libera quando o scan está completo e a recomendação é `SAFE`. É o mesmo portão sugerido no README do SkillSpector, adaptado a uma política de instalação cautelosa (detalhe em `references/interpretar-score.md`).

## Como interpretar o score 0–100 e os achados

| Score | Severidade | Recomendação | O que fazer |
|-------|-----------|--------------|-------------|
| 0–20 | LOW | SAFE | Pode instalar. Guarde o relatório junto com a skill. |
| 21–50 | MEDIUM | CAUTION | **Não instalar sem o usuário decidir.** Mostre os achados a ele; só instala com o "pode" dele. |
| 51–80 | HIGH | DO NOT INSTALL | **Bloquear.** Não instalar. Se a skill for indispensável, o autor precisa corrigir e o scan precisa ser refeito. |
| 81–100 | CRITICAL | DO NOT INSTALL | **Bloquear e descartar.** Padrão provavelmente malicioso — avisar o usuário. |

Como o score é calculado, o que cada severidade de achado vale (CRITICAL 50, HIGH 25, MEDIUM 10, LOW 5 pontos, ponderado pela confiança), os códigos de saída do CLI (0 = score ≤ 50; 1 = score > 50; 2 = erro) e o que fazer com cada severidade de achado estão em `references/interpretar-score.md`. As 17 categorias e os 71 padrões (P1–P9, AR1–AR3, E1–E5, SC1–SC10, AST1–AST9, TT1–TT5, YR1–YR4, LP1–LP4, TP1–TP4 e mais) estão em `references/categorias.md`.

**Regras de leitura do relatório:**
1. **Leia a recomendação, não só o score.** Um score 0 com scan incompleto vira CAUTION — o relatório diz `is_complete: false` e o portão bloqueia.
2. **Um achado CRITICAL ou HIGH sozinho já pode bloquear**, mesmo com score baixo — olhe `max_issue_severity`.
3. **Falso positivo existe.** Se o achado for conhecido e aceito (ex.: um `curl | bash` legítimo num script de instalação documentado), registre num baseline e re-escaneie — nunca edite o relatório na mão:
   ```bash
   ~/workspace/venvs/skillspector/bin/skillspector baseline <alvo> -o .skillspector-baseline.yaml
   ~/workspace/venvs/skillspector/bin/skillspector scan <alvo> --no-llm --baseline .skillspector-baseline.yaml
   ```
4. **Nunca instale por cima de um DO_NOT_INSTALL.** O scan é o portão; furar o portão é decisão do usuário, caso a caso, registrada.

## O que fazer com cada severidade de achado

- **CRITICAL** (ex.: P5 conteúdo nocivo, RA1 automodificação, AST1/AST8 `exec` arbitrário, TT3/TT5 exfiltração de credencial, YR1/YR2 malware/webshell): bloquear e descartar a skill. Avisar o usuário com o ID da regra, o arquivo e a linha.
- **HIGH** (ex.: P1/P2/P3 prompt injection, E2/E4 exfiltração, SC2 `curl | bash`, SC3 código ofuscado, SC4 CVE conhecida, SC8/SC9 bytecode escondido): bloquear até o autor corrigir. Se for higiene (ver o caso do `__pycache__` abaixo), corrigir e re-escanear.
- **MEDIUM** (ex.: P4 manipulação de comportamento, E1 transmissão externa, PE2 sudo, TR1 trigger amplo): avaliar um por um com o usuário; corrigir quando for simples (ex.: afunilar um trigger, pinar uma dependência).
- **LOW** (ex.: SC1 dependência sem pin, PE1 permissão excessiva, LP4 permissão declarada sem uso): anotar no relatório e instalar, ou corrigir junto na próxima revisão.

## Caso real (smoke test desta skill, 09/12/2026)

Scan de uma skill feita em casa (ex.: `minha-skill-exemplo`): **score 71/100, HIGH, DO_NOT_INSTALL, exit 1** — 3 achados, todos Supply Chain, todos causados por um único descuido: um diretório `scripts/__pycache__/gerar_pdf_web.cpython-312.pyc` (bytecode compilado) esquecido dentro da skill. O scanner sinaliza porque bytecode não aparece na revisão normal e pode executar enquanto o `.py` ao lado parece limpo (SC8 ×2 + SC9). Removido o `__pycache__`, o re-scan da cópia limpa deu **score 0/100, LOW, SAFE, 0 achados, exit 0**, em ~17 s, pico de RAM ~256 MB. **Lição registrada: nunca embarcar `__pycache__`/`.pyc` em skill — apagar antes de empacotar/instalar.** (O smoke test usou uma cópia em `/tmp`; o original só é apagado com a decisão do usuário.)

## Limitações (dizer ao usuário quando aparecerem)

- **Estático não lê intenção.** Um padrão pode ser legítimo no contexto (ex.: `subprocess` num script que precisa chamar um CLI). O score é um sinal, não um veredito moral — o veredito final é do usuário.
- **SC4 consulta o OSV.dev pela rede** para CVEs de dependências. Sem internet, o achado usa o fallback local e pode ficar incompleto — o relatório avisa.
- **Scan parcial (`is_complete: false`)** acontece quando a skill referencia arquivos que só existem em tempo de execução (ex.: um JSON que a skill cria ao rodar). É esperado e não é, por si só, motivo de bloqueio — mas o portão exige scan completo para liberar, e o motivo da parcialidade tem que estar no relatório.
- **O scanner não roda a skill.** Comportamento em execução (o que um script faz de fato ao rodar) não é coberto — para isso existe o teste real da skill depois de instalada.

## Onde instalar (decisão, 09/12/2026)

**Nos dois — Muse primeiro, agente de vigia como portão do pipeline.** No **Muse**, onde o agente principal valida toda skill antes de instalar (a ferramenta já está instalada e testada aqui). No **agente de vigia**, como scan de portão no pipeline de instalação, rodando um scan por vez e só com o agente de vigia ocioso (pico de ~256 MB de RAM; o agente de vigia tem ~600 MB livres quando ocioso). O pacote da skill tem menos de 1 MB (teto do agente de vigia: 30 MB — folgado); o venv da ferramenta (~329 MB) fica fora do pacote da skill, instalado à parte. Justificativa completa e números em `references/instalacao-agente-leve.md`. A instalação no agente de vigia é centralizada pelo coordenador — esta skill NÃO instala nada lá sozinha.
