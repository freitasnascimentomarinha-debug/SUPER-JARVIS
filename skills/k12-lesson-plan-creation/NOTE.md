# NOTE — k12-lesson-plan-creation (adaptação para o Brasil)

Skill original: `anthropics/k12-teacher-skills`, Apache-2.0. SKILL.md e
`references/*.md` são cópias verbais do upstream (não traduzidas, não editadas).

## O que muda no uso para o usuário

- A skill foi escrita para professores dos EUA: os padrões citados são
  **CCSS (Common Core)** e **NGSS** (ciências), e as séries são "grades" americanas.
- **No Brasil, usar a BNCC no lugar**: quando a skill pedir "standard", usar o
  código BNCC da série/componente (ex.: `EF06MA01` — Ensino Fundamental, 6º ano,
  Matemática, habilidade 01; `EM13LGG101` — Ensino Médio, área de Linguagens).
  Estrutura BNCC verificada em 2026-12-04 (fontes: profez.com.br/bncc; MEC/BNCC):
  - Ensino Fundamental — Anos Iniciais (1º–5º) e Anos Finais (6º–9º), 5 áreas:
    Linguagens (LP, LI, Arte, EF), Matemática, Ciências da Natureza,
    Ciências Humanas, Ensino Religioso.
  - Ensino Médio (1º–3º ano), 4 áreas: Linguagens e suas Tecnologias,
    Matemática e suas Tecnologias, Ciências da Natureza e suas Tecnologias,
    Ciências Humanas e Sociais Aplicadas — + itinerários formativos.
- "Grade" americana ≈ "ano/série" brasileira: grade 1–5 ≈ 1º–5º ano (anos
  iniciais); grade 6–8 ≈ 6º–8º ano; grade 9–12 ≈ 9º ano + ensino médio.
- Os 4 arquivos de referência por matéria (`references/math.md`, `ela.md`,
  `science.md`, `social_studies.md`) continuam valendo como método de
  construção da aula; só os códigos de padrão mudam (CCSS/NGSS → BNCC).
- A skill produz plano de aula + material do aluno + modelo de observação.
  Para o usuário, o que interessa é o **material do aluno** (a "folhinha"):
  usar a skill para montar a folha de exercícios/atividade, e a skill
  `school-tutor` para o ensino em si (ela é quem conhece série, matéria e BNCC).
- A skill fala em gerar "Claude Docs / Design pages / Word documents".
  Aqui: gerar documento Word (.docx) ou PDF — o que o usuário pedir.
