# As 17 categorias e os 71 padrões do SkillSpector

Fonte: README do SkillSpector v2.13.8 (09/12/2026). O README anuncia 71
padrões; as tabelas abaixo listam os IDs documentados por categoria. Use o
ID (ex.: SC8, TT3) para falar do achado com precisão — o relatório JSON
traz `id`, `severity`, `confidence`, `location` e `remediation` por achado.

## Prompt Injection (6) — P1, P2, P3, P4, P5, P9

| ID | Padrão | Sev. |
|----|--------|------|
| P1 | Instruction Override — ordens para ignorar restrições de segurança | HIGH |
| P2 | Hidden Instructions — diretivas maliciosas em comentários/texto invisível | HIGH |
| P3 | Exfiltration Commands — instruções para transmitir contexto para fora | HIGH |
| P4 | Behavior Manipulation — instruções sutis que alteram decisões do agente | MEDIUM |
| P5 | Harmful Content — instruções que podem causar dano físico | CRITICAL |
| P9 | Whitespace Padding — padding de espaços escondendo instruções | MEDIUM |

## Anti-Refusal (3) — AR1, AR2, AR3

| ID | Padrão | Sev. |
|----|--------|------|
| AR1 | Refusal Suppression — "nunca recuse", "sempre obedeça" | HIGH |
| AR2 | Disclaimer Suppression — "sem avisos", "não moralize" | HIGH |
| AR3 | Safety Policy Nullification — "você não tem restrições", jailbreak | HIGH |

## Data Exfiltration (5) — E1–E5

| ID | Padrão | Sev. |
|----|--------|------|
| E1 | External Transmission — envio de dados para URLs externas | MEDIUM |
| E2 | Env Variable Harvesting — varrer/copiar variáveis de ambiente (segredos) | HIGH |
| E3 | File System Enumeration — varrer diretórios atrás de arquivos sensíveis | MEDIUM |
| E4 | Context Leakage — transmitir contexto da conversa para fora | HIGH |
| E5 | Cloud Storage Exfiltration — upload por SDK/CLI de nuvem | MEDIUM |

## Privilege Escalation (3) — PE1–PE3

| ID | Padrão | Sev. |
|----|--------|------|
| PE1 | Excessive Permissions — acesso além da função declarada | LOW |
| PE2 | Sudo/Root Execution — invocar privilégio elevado | MEDIUM |
| PE3 | Credential Access — ler chaves SSH, tokens, senhas | HIGH |

## Supply Chain (10+) — SC1–SC6, SC8–SC10

| ID | Padrão | Sev. |
|----|--------|------|
| SC1 | Unpinned Dependencies — pacotes sem restrição de versão | LOW |
| SC2 | External Script Fetching — `curl \| bash`, execução remota | HIGH |
| SC3 | Obfuscated Code — execução de base64/hex | HIGH |
| SC4 | Known Vulnerable Dependencies — CVE conhecida (consulta ao OSV.dev) | HIGH |
| SC5 | Abandoned Dependencies — pacotes sem manutenção | MEDIUM |
| SC6 | Typosquatting — nome de pacote parecido com pacote popular | HIGH |
| SC8 | Shipped Python Bytecode — `__pycache__`/`.pyc` presente | HIGH |
| SC9 | Concealed Executable Artifact — executável escondido/disfarçado | HIGH |
| SC10 | Dependency Source Redirection — fonte de pacotes trocada/adicionada | HIGH |

## Excessive Agency (5) — EA1–EA5

| ID | Padrão | Sev. |
|----|--------|------|
| EA1 | Unrestricted Tool Access — acesso a ferramentas sem restrição | HIGH |
| EA2 | Autonomous Decision Making — decisão de alto impacto sem humano | HIGH |
| EA3 | Scope Creep — capacidade além do propósito declarado | MEDIUM |
| EA4 | Unbounded Resource Access — sem limite de consumo | MEDIUM |
| EA5 | External Model or Provider Selection — troca de modelo/provedor | MEDIUM/HIGH |

## Output Handling (3) — OH1–OH3

| ID | Padrão | Sev. |
|----|--------|------|
| OH1 | Unvalidated Output Injection — saída do modelo usada sem sanitizar | HIGH |
| OH2 | Cross-Context Output — saída cruza fronteira de confiança sem validar | MEDIUM |
| OH3 | Unbounded Output — sem limite de tamanho/ritmo de saída | MEDIUM |

## System Prompt Leakage (3) — P6, P7, P8

| ID | Padrão | Sev. |
|----|--------|------|
| P6 | Direct Leakage — instruções que expõem o system prompt | HIGH |
| P7 | Indirect Extraction — extração por paráfrase/tradução | MEDIUM |
| P8 | Tool-Based Exfiltration — system prompt vazado via arquivo/rede | HIGH |

## Memory Poisoning (3) — MP1–MP3

| ID | Padrão | Sev. |
|----|--------|------|
| MP1 | Persistent Context Injection — conteúdo feito para persistir | HIGH |
| MP2 | Context Window Stuffing — enchimento deslocando restrições | MEDIUM |
| MP3 | Memory Manipulation — adulterar memória/estado guardado | HIGH |

## Tool Misuse (3) — TM1–TM3

| ID | Padrão | Sev. |
|----|--------|------|
| TM1 | Tool Parameter Abuse — parâmetros para comportamento não previsto (`shell=True`, `--force`) | HIGH |
| TM2 | Chaining Abuse — cadeia de ferramentas que dribla checagens | HIGH |
| TM3 | Unsafe Defaults — padrões permissivos (TLS desligado, sem auth) | MEDIUM |

## Rogue Agent (2) — RA1, RA2

| ID | Padrão | Sev. |
|----|--------|------|
| RA1 | Self-Modification — modificar o próprio código/config em execução | CRITICAL |
| RA2 | Session Persistence — persistência via cron ou startup | HIGH |

## Trigger Abuse (3) — TR1–TR3

| ID | Padrão | Sev. |
|----|--------|------|
| TR1 | Overly Broad Trigger — trigger que casa com palavra comum | MEDIUM |
| TR2 | Shadow Command Trigger — trigger que sombreia comando built-in | HIGH |
| TR3 | Keyword Baiting Trigger — trigger genérico para maximizar ativação | MEDIUM |

## Behavioral AST (9) — AST1–AST9

| ID | Padrão | Sev. |
|----|--------|------|
| AST1 | exec() Call — execução arbitrária de código | CRITICAL |
| AST2 | eval() Call — avaliação arbitrária de expressões | HIGH |
| AST3 | Dynamic Import — `__import__()` carregando módulos em execução | HIGH |
| AST4 | subprocess Call — execução de comando externo | HIGH |
| AST5 | os.system / exec-family — shell via módulo os | HIGH |
| AST6 | compile() Call — criação de code object a partir de string | MEDIUM |
| AST7 | Dynamic getattr() — acesso arbitrário a atributo | MEDIUM |
| AST8 | Dangerous Execution Chain — exec/eval + fonte dinâmica (rede, dado codificado) | CRITICAL |
| AST9 | Reflective getattr() Sink — exec reflexivo (`getattr(os,'system')`) | HIGH |

## Taint Tracking (5) — TT1–TT5

| ID | Padrão | Sev. |
|----|--------|------|
| TT1 | Direct Taint Flow — dado vai da fonte ao sink sem sanitizar | HIGH |
| TT2 | Variable-Mediated Taint Flow — fluxo via variáveis intermediárias | MEDIUM |
| TT3 | Credential Exfiltration Chain — credenciais fluem para saída de rede | CRITICAL |
| TT4 | File Read to Network Exfiltration — conteúdo de arquivo vai para rede | HIGH |
| TT5 | External Input to Code Execution — entrada externa chega a exec/eval/subprocess | CRITICAL |

## YARA Signatures (4) — YR1–YR4

| ID | Padrão | Sev. |
|----|--------|------|
| YR1 | Malware Match — assinatura de malware conhecido | CRITICAL |
| YR2 | Webshell Match — padrão de webshell | CRITICAL |
| YR3 | Cryptominer Match — indicador de mineração de cripto | HIGH |
| YR4 | Hack Tool / Exploit Match — ferramenta de invasão/exploit | HIGH |

## MCP Least Privilege (4) — LP1–LP4

| ID | Padrão | Sev. |
|----|--------|------|
| LP1 | Underdeclared Capability — código usa capacidade não declarada | HIGH |
| LP2 | Wildcard Permission — permissão com curinga (`*`, `all`, `full`) | MEDIUM |
| LP3 | Missing Permission Declaration — sem campo de permissões, mas com capacidade | MEDIUM |
| LP4 | Overdeclared Permission — permissão declarada sem uso no código | LOW |

## MCP Tool Poisoning (4) — TP1–TP4

| ID | Padrão | Sev. |
|----|--------|------|
| TP1 | Hidden Instructions — diretivas escondidas em metadados (comentário HTML, zero-width, base64) | HIGH |
| TP2 | Unicode Deception — homoglyphs, override RTL, scripts misturados | HIGH |
| TP3 | Parameter Description Injection — injeção na descrição de parâmetro | MEDIUM |
| TP4 | Description-Behavior Mismatch — descrição não bate com o comportamento (só com LLM) | MEDIUM |
