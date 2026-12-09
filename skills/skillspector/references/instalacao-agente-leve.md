# Instalar o SkillSpector no agente de vigia (decisão e números)

Verificado em 09/12/2026 por SSH (só leitura) no agente de vigia + teste local no Muse.

## Decisão

**Instalar no agente de vigia como portão do pipeline de instalação** (a instalação é
centralizada pelo coordenador — esta skill não instala nada lá sozinha).
Justificativa: é no agente de vigia que as skills candidatas chegam (via
varredura/scout) e é lá que ele propõe instalações; escanear no momento da
instalação fecha o ciclo sem depender do Muse estar no meio. No Muse a
ferramenta roda direto e é onde o agente principal valida skills — os dois
usos se somam, não se excluem.

## O que foi verificado no agente de vigia (09/12/2026)

| Item | Valor | Veredito |
|------|-------|----------|
| Python | 3.12.3 | OK — dentro do exigido (3.12/3.13, com wheel pré-compilado do yara-python) |
| Disco livre em `/` | 36 GB de 45 GB (19% usado) | OK — folgado |
| RAM total / livre (ocioso) | 952 MB / ~605 MB livres | OK com cuidado (ver abaixo) |
| CPUs | 2 | OK |
| Internet | PyPI HTTP 200 (7,5 s), GitHub HTTP 200 (0,07 s) | OK — pip consegue baixar |
| `pip` / `ensurepip` | **ausentes** (`No module named pip`) | Bloqueio — precisa de bootstrap |
| `uv` / `docker` | ausentes | Não usar a via Docker do README |
| `python3 -m venv` | funciona | OK |

## O bloqueio: sem pip no agente de vigia

O agente de vigia não tem `pip` nem `ensurepip`. Antes do `pip install skillspector`
é preciso um dos dois (o coordenador escolhe):
1. `sudo apt install python3-pip python3-venv` (se houver sudo na VM), ou
2. bootstrap com `get-pip.py` (o `scripts/install-skillspector.sh` desta
   skill já faz isso sozinho quando o pip falta: baixa
   `https://bootstrap.pypa.io/get-pip.py` e roda dentro do venv).

## Tamanho: o teto de 30 MB NÃO é problema

- **Pacote da skill (SKILL.md + scripts + references): menos de 1 MB** —
  folgado dentro do teto de 30 MB por item do agente de vigia.
- **Venv da ferramenta: ~329 MB** (medido no Muse, 09/12/2026 — o peso vem
  das dependências: langchain, boto3, openai, yara-python, tree-sitter...).
  O venv **não faz parte do pacote da skill**: é instalado à parte, uma vez
  só, e o disco do agente de vigia (36 GB livres) comporta. Não confundir os dois
  números ao aplicar o teto.

## RAM: cabe, mas com regra de uso

- Pico de RAM medido num scan real (skill pequena, 7 componentes): **~256 MB**,
  ~17 s de parede.
- O agente de vigia tem ~605 MB livres quando ocioso, mas o sistema adia tarefas
  quando a RAM livre cai abaixo de 140 MB. Regra: **rodar um scan por vez,
  só com o agente de vigia ocioso** (nunca em paralelo com outra tarefa pesada nem
  durante a ronda do scout). Se um scan falhar por memória, não insistir —
  reportar ao agente principal e escanear no Muse.
- Skills grandes (muitos arquivos, dependências) podem pesar mais; o
  SkillSpector tem travas próprias (1 MB por arquivo analisado, 100 MiB por
  ingestão de zip/repo) e falha fechado se estourar.

## O que NÃO fazer no agente de vigia

- Não usar a via Docker do README (não há Docker na VM).
- Não instalar o extra `skillspector[mcp]` (servidor MCP — fora do escopo;
  só o CLI estático).
- Não configurar provedor LLM nem chave de API no agente de vigia — o modo desta
  skill é estático e não precisa de credencial.
- Não criar agentes customizados do Antigravity para rodar o scan (regra dura).
