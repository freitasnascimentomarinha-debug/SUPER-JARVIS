---
name: "relacao-pi-catmat"
description: "Relaciona cada PI do Modelo de Proposta (pregão COMRJ/COpAb) ao CATMAT mais próximo da Lista CATMAT (DW-Siasg), por característica, e gera relatório .xlsx na ordem do modelo."
---

# Relação PI × CATMAT (Modelo de Proposta × Lista CATMAT)

Use quando o usuário enviar um **Modelo de Proposta** (`Modelo_de_Proposta_XXXXX_AA.xls/.xlsx`) e uma **Lista CATMAT** (`catmat.xlsx`, extração DW-Siasg) e pedir para "relacionar", "cruzar", "verificar qual CATMAT corresponde a cada PI", "achar o CATMAT pela característica" ou algo parecido. O resultado é um Excel **na ordem do Modelo de Proposta**, com o **número do item na primeira coluna**.

Comunicação em português do Brasil. Fonte Arial no Excel. Não mostrar o caminho de arquivo ao usuário; entregar com SendUserFile.

---

## 1. Estrutura dos arquivos de entrada

### 1.1 Modelo de Proposta (aba `Plan1`; .xls precisa de `xlrd`)
- Cabeçalho na linha que contém `ITEM` na coluna 0 (normalmente a linha 23 do Excel, índice 22).
- **Linha de item:** col 0 = nº do item; col 1 = PI (nº de estoque); col 3 = nomenclatura; col 7 = U.F.; col 8 = QT.
- Linhas seguintes do item:
  - col 1 = descrição detalhada (uma ou várias linhas) até `LOCAL DE ENTREGA`;
  - `LOCAL DE ENTREGA` (col 1), com o CAM/local na col 3;
  - `RESPOSTA DECODIFICADA` (col 8), seguida das características NATO (col 8) até a linha `----`;
  - `(*)` na col 1 + `CODEMP` na col 8, seguidos dos CODEMPs;
  - `MARCA` (col 1) encerra o item.
- **O mesmo PI se repete** em vários itens (um por local de entrega). Toda decisão manual deve ser registrada **por PI** e aplicada a todos os itens desse PI.

### 1.2 Lista CATMAT
- Aba `Lista CATMAT`. Seis linhas de título; dados a partir da linha 7 (`skiprows=6`), 11 colunas:
  `tipo, grp, grpn, cls, clsn, pdm, pdmn, cod, desc, sit, sust`.
- Ler tudo como `dtype=str`. Registrar a data da extração (linha 3, ex.: "Extração realizada em 08/05/2023") para citar no relatório.

## 2. Procedimento

Crie a lista de tarefas: (1) ler o modelo; (2) carregar o CATMAT e definir os candidatos; (3) pontuar; (4) revisão técnica manual; (5) gerar o Excel; (6) conferir.

### Passo 1: parser do Modelo de Proposta

```python
import pandas as pd, json

def ler_modelo(path):
    d = pd.read_excel(path, header=None, dtype=str)  # .xls usa xlrd
    ini = next(i for i in range(len(d)) if str(d.iloc[i, 0]).strip().upper() == 'ITEM') + 1
    items, cur, mode = [], None, None
    for i in range(ini, len(d)):
        r = d.iloc[i]
        c0, c1, c3, c7, c8 = [(x if isinstance(x, str) else None) for x in (r[0], r[1], r[3], r[7], r[8])]
        if c0 and c0.strip().isdigit():
            cur = dict(item=int(c0), pi=(c1 or '').strip(), nome=(c3 or '').strip(), uf=c7, qt=c8,
                       desc='', local='', decod=[], codemp=[])
            items.append(cur); mode = 'desc'; continue
        if cur is None: continue
        if c1 == 'LOCAL DE ENTREGA': cur['local'] = c3; mode = None; continue
        if c8 == 'RESPOSTA DECODIFICADA': mode = 'dec'; continue
        if c1 == '(*)' and c8 == 'CODEMP': mode = 'cod'; continue
        if c1 in ('MARCA', 'PREÇO TOTAL'): mode = None; continue
        if mode == 'desc' and c1: cur['desc'] += c1.strip() + '\n'
        elif mode == 'dec' and c8 and not c8.startswith('----'): cur['decod'].append(c8.strip().rstrip('|').strip())
        elif mode == 'cod' and c8: cur['codemp'].append(c8.strip())
    return items
```

Confira a contagem de itens, a contagem de PIs distintos e o histograma de nomenclaturas (`Counter(i['nome'])`). O histograma mostra quais famílias de material o pregão tem.

### Passo 2: universo de candidatos CATMAT

Nunca compare com os mais de 140 mil CATMATs. Restrinja pela **classe** e pelo **PDM** compatíveis com as famílias do pregão:

1. Para cada nomenclatura distinta, procure PDMs (`pdmn`) cujo nome compartilhe a palavra principal (ex.: GRAXA, ÓLEO LUBRIFICANTE, ROLAMENTO, PARAFUSO) e anote as classes (`cls`) mais frequentes.
2. Monte o conjunto de classes e PDMs candidatos. Exemplo de pregão de lubrificantes: classe 9150 (óleos e graxas), 9140 (querosene), 9160 (ceras); e de 6850/8030 os PDMs ADITIVO RADIADOR, INIBIDOR DE CORROSÃO, ANTICORROSIVO e SOLUÇÃO (ARLA-32).
3. Exclua ruído: MRC/padrões de laboratório, odontológico, farmacêutico, viscosímetro, etc.
4. Para itens fora do padrão (ARLA, querosene, fluido de corte), faça uma busca textual direta no `desc` (ex.: `ARLA|UREIA 32,5`).
5. Exporte os candidatos para um .txt (`cod|cls|pdmn|desc`) e **leia todos**. Conhecer o universo é o que permite julgar a proximidade.

### Passo 3: extração de características e pontuação

Normalize os textos (sem acento, maiúsculas). Junte **nomenclatura + descrição + resposta decodificada**: o texto em inglês da NATO traz atributos úteis (LITHIUM SOAP, NLGI 2 GRADE, MIL-PRF-...).

**Atributos gerais (qualquer material):** números com unidade (mm, pol, V, A, W, bar, psi), roscas, materiais (aço inox, latão, bronze, PTFE, Viton, NBR), normas (MIL, DIN, ISO, ASTM, SAE, DEF STAN, NBR, AISI) e aplicação (naval, aeronáutico, automotivo).

**Módulo de lubrificantes (validado no PE 90097/2026):**
- `base`: SEMI (semissintético) / SINT (sintético, PAO, éster) / MIN (mineral, petróleo, parafínico, naftênico); silicone.
- `SAE`: multigrau `(\d{1,2})\s?W\s?[-/]?\s?(\d{2,3})` → `15W-40`; monograu `SAE\s?-?\s?(\d{2,3})`; `SAE 10W`.
- `ISO VG`: `ISO\s?(VG)?\s?(\d+)` (só valores da série 2…1500), `GRAU ISO ..... 15` e `VG 32`. Se não houver, **estime pela viscosidade a 40 °C**, pegando o grau mais próximo da série [2,3,5,7,10,15,22,32,46,68,100,150,220,320,460,680,1000,1500] por razão.
- `API`: códigos S?/C?/CF-4/CI-4/CK-4/GL-4/GL-5/TC/TD.
- `NLGI`: `NLGI[\s\-:]*(GRAU|GRADE)?[\s:]*(\d{1,3})` (o CATMAT escreve `CONSISTÊNCIA NLGI:2`, então aceite o `:`).
- Espessante: lítio, cálcio, bário, poliureia, bentona. Aditivos: EP, grafite, `MOLIB` (o CATMAT grafa "MOLIBIDÊNIO"), PTFE, cobre.
- Normas `MIL[-\s]*(PRF|G|L|H|C|DTL)?[-\s]*(\d{3,5})` e `DEF STAN \d{2}-\d{2,3}`; DOT 3/4/5; Dexron, Allison, "tipo A sufixo A", NMMA TC-W3; aplicação (diesel, marítimo/popa, motocicleta/JASO, aeronave, armamento, refrigeração, compressor, turbina).

**Família do item** (decide os PDMs elegíveis): MOTOR 4T, MOTOR 2T, ENGRENAGEM, HIDRÁULICO, HIDRÁULICO AERO/MIL (5606, 83282, 6083), TURBINA, TURBINA AERO (23699), COMPRESSOR AR, COMPRESSOR REFRIGERAÇÃO, GRAXA, PASTA, FREIO, ATF/TRANSMISSÃO, ARREFECIMENTO, ARLA, QUEROSENE, PELÍCULA SÓLIDA, PROTETIVO, CORTE, AMORTECIMENTO (silicone). Use a nomenclatura primeiro; se ela for genérica ("ÓLEO LUBRIFICANTE"), infira pela descrição. Se a descrição contradiz a nomenclatura (ex.: "FLUIDO HIDRÁULICO" que é "fluido para transmissão tipo F"), vale a descrição.

**Pesos (valores de partida):**

| Critério | Pontos |
|---|---|
| PDM compatível com a família | +40 a +60 (incompatível = descarta) |
| SAE idêntico | +40 (mesmo grau quente: +12; os dois multigrau: +18; diverge: −15) |
| ISO VG idêntico | +35 (−8 por degrau de diferença) |
| Norma MIL/DEF STAN idêntica | +40 a +50 |
| DOT idêntico | +40 (diverge: −20) |
| NLGI | +20 (diverge: −12) |
| Espessante idêntico | +15 (diverge: −12 a −15) |
| Base idêntica | +12 (sint×semi: +4; diverge: −12) |
| API idêntica | +15 (mesma família S/C: +4) |
| Uso/aplicação | +5 a +15 |
| CATMAT com aditivo que o item não tem (MoS2, grafite, silicone) | −15 |
| Óleo industrial para item automotivo SAE (e vice-versa) | −20 a −30 |
| CATMAT 2T para motor 4T, ou API TC | −10 a −40 |

- **Aderência:** ALTA ≥ 90 sem divergência; MÉDIA ≥ 70; BAIXA < 70; SEM CORRESPONDÊNCIA quando nada se aplica.
- Guarde o top 5 de cada item. O 1º é o sugerido; o 2º e o 3º são as alternativas. Registre as listas "características coincidentes" e "divergências" e marque **empate técnico** quando o 1º e o 2º tiverem a mesma pontuação.

Para famílias fora de lubrificantes, use `rapidfuzz.fuzz.token_set_ratio` (instalar com `pip install rapidfuzz --break-system-packages`) entre o texto do item e o `desc` do CATMAT como base (0–60 pontos). Some os bônus por atributo idêntico (medida, norma, material) e desconte pelas divergências numéricas.

### Passo 4: revisão técnica manual (obrigatória)

Imprima uma linha compacta por item (família, atributos extraídos, 1º e 2º CATMAT com pontuação e divergências) e **leia tudo**. Revise à mão e registre por PI um override `(cod, grau, justificativa, [alternativas])` nos casos a seguir:
- descrição só por **marca** (Molykote, Mobil Delvac, Voltalef...): identificar o produto genérico e anotar que indicar marca exige justificativa (art. 41, I, da Lei 14.133/2021);
- descrição só por **norma**, ou sem característica nenhuma: associar pela norma e, se não houver CATMAT com ela, indicar o mais próximo com BAIXA;
- **inconsistência cadastral** (nomenclatura ≠ descrição): SEM CORRESPONDÊNCIA e recomendar revisão do cadastro do PI;
- atributo inferido: por exemplo, SAE pela viscosidade a 100 °C (SAE 30: 9,3–12,5 cSt; SAE 40: 12,5–16,3 cSt);
- lacuna no CATMAT (não existe o grau ou a norma): indicar o mais próximo, explicar a diferença e sugerir pedido de inclusão de item no CATMAT;
- empates e escolhas que a pontuação errou (ex.: "película sólida" que na verdade é pasta de MoS2).

Aplique os overrides a **todos os itens do mesmo PI**.

### Passo 5: gerar o Excel (openpyxl)

Arquivo `Relacao_PI_x_CATMAT_PE_<nº>-<ano>.xlsx`. Fonte Arial 9, cabeçalho azul-marinho `1F3864` com texto branco, bordas finas, quebra de texto, filtro, painel congelado, zoom 90.

**Abas:**

1. **Resumo** (primeira aba, só fórmulas): itens (`COUNTA`), PIs distintos, CATMATs distintos (`SUMPRODUCT((rng<>"—")/COUNTIF(rng,rng&""))`), itens com revisão técnica; tabela por grau de aderência (itens e PIs, via `COUNTIF`) com total; tabela por família.
2. **Relação PI x CATMAT** (ordem do modelo, uma linha por item). Colunas:
   `Item do Modelo` (em negrito, sempre a 1ª coluna) | PI | Nomenclatura | U.F. | QT (número) | Local de entrega (CAM) | Família | Características-chave extraídas | CATMAT sugerido (número, negrito) | PDM | Classe | Descrição do CATMAT | Grau de aderência | Critério (Pontuação automática / Revisão técnica) | Características coincidentes | Divergências / Observações | Alt. 1 | Descrição alt. 1 | Alt. 2 | Descrição alt. 2 | Descrição completa do item.
3. **Por PI**: PIs distintos, na ordem da 1ª ocorrência. A 1ª coluna `Item(ns) do Modelo` lista os números **um embaixo do outro** (`'\n'.join`), em negrito, com altura da linha `max(45, 13 × nº de itens)`. Depois vêm PI, nomenclatura, família, CATMAT, descrição, grau, `COUNTIF` de itens, `SUMIF` da QT e observações.
4. **Pendências**: PIs com BAIXA ou SEM CORRESPONDÊNCIA. A 1ª coluna `Item(ns) do Modelo` (multilinha) é seguida de PI, nomenclatura, CATMAT, grau, motivo/providência e as duas alternativas.
5. **Metodologia**: fontes (com a data da extração CATMAT), universo de comparação, atributos extraídos, pesos, critério de aderência, quantos PIs passaram por revisão manual, limitações e inconsistências cadastrais encontradas.

Aplique formatação condicional na coluna do grau: ALTA `C6EFCE`, MÉDIA `FFEB9C`, BAIXA `F8CBAD`, SEM CORRESPONDÊNCIA `FF9999`.

As fórmulas das abas Resumo e Por PI devem referenciar a aba principal entre aspas simples (`'Relação PI x CATMAT'!$B$5:$B$334`). Atenção ao deslocamento de colunas na Por PI: o PI fica na coluna B e o grau na G.

### Passo 6: conferência

- Recalcule com `python /mnt/skills/public/xlsx/scripts/recalc.py arquivo.xlsx 60` e exija `status: success` e `total_errors: 0`.
- Releia com `data_only=True` e confira: itens = total do modelo; PIs = distintos; soma das aderências = total; primeira linha da Por PI e da Pendências corretas.

## 3. Resposta ao usuário

Entregue o arquivo com SendUserFile (`display: attach`). No texto, inclua:
- a tabela do grau de aderência (itens e PIs);
- o que pede atenção: PIs revisados à mão, inconsistências cadastrais, lacunas de CATMAT (candidatos a pedido de inclusão);
- o alerta de que a lista CATMAT tem data de extração e de que os códigos devem ser confirmados como ativos no Compras.gov.br antes de ir para o TR/ETP (IN SEGES/ME nº 65/2021; art. 40 da Lei 14.133/2021).

Sem recapitular os passos. Ao final, ofereça um próximo passo (ex.: aplicar o CATMAT no Relatório de Itens ou na Segmentação).

## 4. Lições do PE 90097/2026 (lubrificantes, 330 itens / 186 PIs)

- O resultado foi 189 itens com ALTA, 93 com MÉDIA, 47 com BAIXA e 1 SEM CORRESPONDÊNCIA; 35 PIs passaram por revisão manual.
- Não há CATMAT de diesel SAE 30: o único SAE 30 é API TC (equipamentos agrícolas/2T). Indique esse com BAIXA e dê como alternativa o diesel SAE 40 (481558).
- Não há CATMAT para MIL-PRF-6086, MIL-PRF-3150, MIL-C-372, DEF STAN 91-103, DOT 5, óleos/graxas PCTFE nem fluido lavador de para-brisa.
- Correspondências boas e frequentes: MIL-PRF-23699 → 472263; MIL-PRF-5606H → 478662/395540; fluido sintético resistente ao fogo (83282) → 478660; ARLA 32 → 438910; DOT 3 → 273222; DOT 4 → 263657; NMMA TC-W3 → 467401; poliureia NLGI 2 → 474391; pasta MoS2 de -35 a 450 °C → 478578.