# Layout do staging e contrato de importação

## Área de staging (na VM do agente de pesquisa)

```
~/obsidian-staging/
├── pesquisa/
│   └── pesquisa-dia-2026-12-09-1100.md
├── estudo/
│   └── estudo-exemplo-2026-12-07.md
├── outros/
│   └── <arquivo>.md
└── .formatted.json
```

- **Um subdiretório por tipo** (`pesquisa/`, `estudo/`, `outros/`), para o
  o agente principal importar cada tipo para a pasta certa do cofre sem adivinhar.
- **Nome do arquivo de saída = nome do original.** Nunca renomeia.
- **`.formatted.json` (registro):** JSON com um registro por arquivo
  processado, indexado pelo `sha256` do original:

```json
{
  "a1b2c3...": {
    "source": "pesquisa-dia-2026-12-09-1100.md",
    "output": "pesquisa/pesquisa-dia-2026-12-09-1100.md",
    "formatted_at": "2026-12-09T17:50:00-03:00"
  }
}
```

- O agente de pesquisa **nunca apaga** arquivos do staging sozinho. Limpeza só por
  decisão do agente principal.

## O que o agente de pesquisa NUNCA faz

- Escrever em `~/espelho/` — o espelho do cofre é **só-leitura**.
- Escrever no cofre de notas (`~/cofre/`), que fica na
  VM do agente principal, não na VM do agente de pesquisa.
- Modificar, mover ou apagar o original no outbox.
- Importar a nota: importar é trabalho do agente principal.

## Contrato de importação (lado do agente principal)

1. **Ler o staging** (via `scp` byte-exato ou leitura SSH — nunca pedir
   ao agente de pesquisa para reproduzir o arquivo pela ponte).
2. **Conferir cada nota antes de importar:**
   - frontmatter parseia como YAML e tem `title`, `date`, `source`,
     `type`, `tags` e `formatted_by: obsidian-note-formatter`;
   - o corpo original está intacto (comparar com o original no outbox,
     se ainda existir);
   - nenhum dado sensível (credencial, senha, chave, NIP, valor privado)
     no corpo — se houver, **não importar** e avisar o usuário.
3. **Copiar** o `.md` para a pasta correspondente do cofre:
   - `pesquisa/` → pasta de pesquisas do cofre;
   - `estudo/` → `~/cofre/estudos/`;
   - `outros/` → decidir a pasta caso a caso (nunca adivinhar pasta de
     assunto sensível).
4. **Depois de importar**, o arquivo no staging pode ficar (o agente de pesquisa não
   apaga sozinho) — a 2ª rodada do formatador dá `SKIP` por causa do
   registro `.formatted.json`, então não há risco de duplicata no cofre
   por reprocessamento.
5. **Ignorar dotfiles** no staging (`.formatted.json`, `.formatted.json.tmp`)
   na hora de importar — não são notas.

## Fluxo completo (ponta a ponta)

```
O agente de pesquisa gera pesquisa/estudo
  → outbox (~/outbox/)
  → obsidian-note-formatter
  → staging (~/obsidian-staging/<tipo>/)
  → o agente principal importa (scp + conferência)
  → cofre (~/cofre/)
```
