---
name: "relacao-pi-catmat"
description: "Relaciona cada item do modelo de proposta ao código mais próximo do catálogo oficial de materiais, por característica técnica, e gera relatório .xlsx na ordem do modelo."
---

# Relação item × catálogo (modelo de proposta × lista do catálogo oficial)

Use quando o usuário enviar um **modelo de proposta** (`Modelo_de_Proposta_*.xls/.xlsx`) e uma **lista do catálogo oficial de materiais** (`catalogo.xlsx`, extração do sistema oficial de catalogação) e pedir para "relacionar", "cruzar", "verificar qual código corresponde a cada item", "achar o código pela característica" ou algo parecido. O resultado é um Excel **na ordem do modelo de proposta**, com o **número do item na primeira coluna**.

Comunicação em português do Brasil. Fonte Arial no Excel. Não mostrar o caminho de arquivo ao usuário; entregue o arquivo gerado ao usuário.

> Adapte os marcadores literais abaixo (`LOCAL DE ENTREGA`, `RESPOSTA DECODIFICADA`, `MARCA`, `PREÇO TOTAL`, código do fornecedor) e as posições de coluna ao leiaute do seu modelo de proposta — eles variam entre órgãos e editais.

---

## 1. Estrutura dos arquivos de entrada

### 1.1 Modelo de Proposta (aba `Plan1`; .xls precisa de `xlrd`)
- Cabeçalho na linha que contém `ITEM` na coluna 0 (normalmente a linha 23 do Excel, índice 22).
- **Linha de item:** col 0 = nº do item; col 1 = nº de estoque; col 3 = nomenclatura; col 7 = U.F.; col 8 = QT.
- Linhas seguintes do item:
  - col 1 = descrição detalhada (uma ou várias linhas) até `LOCAL DE ENTREGA`;
  - `LOCAL DE ENTREGA` (col 1), com o local na col 3;
  - `RESPOSTA DECODIFICADA` (col 8), seguida das características padronizadas (col 8) até a linha `----`;
  - `(*)` na col 1 + código do fornecedor na col 8, seguidos dos códigos;
  - `MARCA` (col 1) encerra o item.
- **O mesmo nº de estoque se repete** em vários itens (um por local de entrega). Toda decisão manual deve ser registrada **por nº de estoque** e aplicada a todos os itens desse nº de estoque.

### 1.2 Lista do catálogo
- Aba da lista. Algumas linhas de título no topo; dados a partir da primeira linha de dados (ajuste o `skiprows` ao arquivo), com colunas de tipo, grupo, classe, padrão descritivo, código, descrição, situação e sustentabilidade.
- Ler tudo como `dtype=str`. Registrar a data da extração (consta no cabeçalho do arquivo, ex.: "Extração realizada em DD/MM/AAAA") para citar no relatório.

## 2. Procedimento

Crie a lista de tarefas: (1) ler o modelo; (2) carregar o catálogo e definir os candidatos; (3) pontuar; (4) revisão técnica manual; (5) gerar o Excel; (6) conferir.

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
            cur = dict(item=int(c0), codigo=(c1 or '').strip(), nome=(c3 or '').strip(), uf=c7, qt=c8,
                       desc='', local='', carac=[], cod_fornecedor=[])
            items.append(cur); mode = 'desc'; continue
        if cur is None: continue
        if c1 == 'LOCAL DE ENTREGA': cur['local'] = c3; mode = None; continue
        if c8 == 'RESPOSTA DECODIFICADA': mode = 'dec'; continue
        if c1 == '(*)' and c8 == 'COD. FORNECEDOR': mode = 'cod'; continue
        if c1 in ('MARCA', 'PREÇO TOTAL'): mode = None; continue
        if mode == 'desc' and c1: cur['desc'] += c1.strip() + '\n'
        elif mode == 'dec' and c8 and not c8.startswith('----'): cur['carac'].append(c8.strip().rstrip('|').strip())
        elif mode == 'cod' and c8: cur['cod_fornecedor'].append(c8.strip())
    return items
```

Confira a contagem de itens, a contagem de nºs de estoque distintos e o histograma de nomenclaturas (`Counter(i['nome'])`). O histograma mostra quais famílias de material o pregão tem.

### Passo 2: universo de candidatos do catálogo

Nunca compare com o catálogo inteiro (centenas de milhares de códigos). Restrinja pela **classe** e pelo **padrão descritivo** compatíveis com as famílias do pregão:

1. Para cada nomenclatura distinta, procure padrões descritivos cujo nome compartilhe a palavra principal (ex.: GRAXA, ÓLEO LUBRIFICANTE, ROLAMENTO, PARAFUSO) e anote as classes mais frequentes.
2. Monte o conjunto de classes e padrões candidatos. Exemplo de pregão de lubrificantes: classes de óleos e graxas, querosene e ceras; e os padrões descritivos ADITIVO DE RADIADOR, INIBIDOR DE CORROSÃO, ANTICORROSIVO e SOLUÇÃO (ex.: fluido à base de ureia).
3. Exclua ruído: padrões de laboratório, odontológico, farmacêutico, viscosímetro, etc.
4. Para itens fora do padrão (fluido à base de ureia, querosene, fluido de corte), faça uma busca textual direta na descrição.
5. Exporte os candidatos para um .txt (`código|classe|padrão|descrição`) e **leia todos**. Conhecer o universo é o que permite julgar a proximidade.

### Passo 3: extração de características e pontuação

Normalize os textos (sem acento, maiúsculas). Junte **nomenclatura + descrição + resposta decodificada**: o texto em inglês das características padronizadas traz atributos úteis (ex.: LITHIUM SOAP, NLGI 2 GRADE, MIL-PRF-...).

**Atributos gerais (qualquer material):** números com unidade (mm, pol, V, A, W, bar, psi), roscas, materiais (aço inox, latão, bronze, PTFE, Viton, NBR), normas (MIL, DIN, ISO, ASTM, SAE, DEF STAN, NBR, AISI) e aplicação (naval, aeronáutico, automotivo).

**Módulo de lubrificantes (validado em um pregão de lubrificantes):**
- `base`: SEMI (semissintético) / SINT (sintético, PAO, éster) / MIN (mineral, petróleo, parafínico, naftênico); silicone.
- `SAE`: multigrau `(\d{1,2})\s?W\s?[-/]?\s?(\d{2,3})` → `15W-40`; monograu `SAE\s?-?\s?(\d{2,3})`; `SAE 10W`.
- `ISO VG`: `ISO\s?(VG)?\s?(\d+)` (só valores da série 2…1500), `GRAU ISO ..... 15` e `VG 32`. Se não houver, **estime pela viscosidade a 40 °C**, pegando o grau mais próximo da série [2,3,5,7,10,15,22,32,46,68,100,150,220,320,460,680,1000,1500] por razão.
- `API`: códigos S?/C?/CF-4/CI-4/CK-4/GL-4/GL-5/TC/TD.
- `NLGI`: `NLGI[\s\-:]*(GRAU|GRADE)?[\s:]*(\d{1,3})` (o catálogo escreve `CONSISTÊNCIA NLGI:2`, então aceite o `:`).
- Espessante: lítio, cálcio, bário, poliureia, bentona. Aditivos: EP, grafite, `MOLIB` (o catálogo grafa "MOLIBIDÊNIO"), PTFE, cobre.
- Normas `MIL[-\s]*(PRF|G|L|H|C|DTL)?[-\s]*(\d{3,5})` e `DEF STAN \d{2}-\d{2,3}`; DOT 3/4/5; Dexron, Allison, "tipo A sufixo A", NMMA TC-W3; aplicação (diesel, marítimo/popa, motocicleta/JASO, aeronave, armamento, refrigeração, compressor, turbina).

**Família do item** (decide os padrões elegíveis): MOTOR 4T, MOTOR 2T, ENGRENAGEM, HIDRÁULICO, HIDRÁULICO AERO/MIL (5606, 83282, 6083), TURBINA, TURBINA AERO (23699), COMPRESSOR AR, COMPRESSOR REFRIGERAÇÃO, GRAXA, PASTA, FREIO, ATF/TRANSMISSÃO, ARREFECIMENTO, FLUIDO À BASE DE UREIA, QUEROSENE, PELÍCULA SÓLIDA, PROTETIVO, CORTE, AMORTECIMENTO (silicone). Use a nomenclatura primeiro; se ela for genérica ("ÓLEO LUBRIFICANTE"), infira pela descrição. Se a descrição contradiz a nomenclatura (ex.: "FLUIDO HIDRÁULICO" que é "fluido para transmissão tipo F"), vale a descrição.

**Pesos (valores de partida):**

| Critério | Pontos |
|---|---|
| Padrão compatível com a família | +40 a +60 (incompatível = descarta) |
| SAE idêntico | +40 (mesmo grau quente: +12; os dois multigrau: +18; diverge: −15) |
| ISO VG idêntico | +35 (−8 por degrau de diferença) |
| Norma MIL/DEF STAN idêntica | +40 a +50 |
| DOT idêntico | +40 (diverge: −20) |
| NLGI | +20 (diverge: −12) |
| Espessante idêntico | +15 (diverge: −12 a −15) |
| Base idêntica | +12 (sint×semi: +4; diverge: −12) |
| API idêntica | +15 (mesma família S/C: +4) |
| Uso/aplicação | +5 a +15 |
| Código do catálogo com aditivo que o item não tem (MoS2, grafite, silicone) | −15 |
| Óleo industrial para item automotivo SAE (e vice-versa) | −20 a −30 |
| Código 2T para motor 4T, ou API TC | −10 a −40 |

- **Aderência:** ALTA ≥ 90 sem divergência; MÉDIA ≥ 70; BAIXA < 70; SEM CORRESPONDÊNCIA quando nada se aplica.
- Guarde o top 5 de cada item. O 1º é o sugerido; o 2º e o 3º são as alternativas. Registre as listas "características coincidentes" e "divergências" e marque **empate técnico** quando o 1º e o 2º tiverem a mesma pontuação.

Para famílias fora de lubrificantes, use similaridade por conjunto de termos (ex.: `rapidfuzz.fuzz.token_set_ratio`, instalar com `pip install rapidfuzz --break-system-packages`) entre o texto do item e a descrição do código do catálogo como base (0–60 pontos). Some os bônus por atributo idêntico (medida, norma, material) e desconte pelas divergências numéricas.

### Passo 4: revisão técnica manual (obrigatória)

Imprima uma linha compacta por item (família, atributos extraídos, 1º e 2º código com pontuação e divergências) e **leia tudo**. Revise à mão e registre por nº de estoque um override `(código, grau, justificativa, [alternativas])` nos casos a seguir:
- descrição só por **marca** (ex. fictício: graxa descrita apenas como "LubriMax Super"): identificar o produto genérico e anotar que indicar marca exige justificativa conforme a legislação de licitações aplicável;
- descrição só por **norma**, ou sem característica nenhuma: associar pela norma e, se não houver código no catálogo com ela, indicar o mais próximo com BAIXA;
- **inconsistência cadastral** (nomenclatura ≠ descrição): SEM CORRESPONDÊNCIA e recomendar revisão do cadastro do nº de estoque;
- atributo inferido: por exemplo, SAE pela viscosidade a 100 °C (SAE 30: 9,3–12,5 cSt; SAE 40: 12,5–16,3 cSt);
- lacuna no catálogo (não existe o grau ou a norma): indicar o mais próximo, explicar a diferença e sugerir pedido de inclusão de item no catálogo;
- empates e escolhas que a pontuação errou (ex.: "película sólida" que na verdade é pasta de MoS2).

Aplique os overrides a **todos os itens do mesmo nº de estoque**.

### Passo 5: gerar o Excel (openpyxl)

Arquivo `Relacao_Estoque_x_Catalogo_<pregao>.xlsx`. Fonte Arial 9, cabeçalho azul-marinho `1F3864` com texto branco, bordas finas, quebra de texto, filtro, painel congelado, zoom 90.

**Abas:**

1. **Resumo** (primeira aba, só fórmulas): itens (`COUNTA`), nºs de estoque distintos, códigos distintos (`SUMPRODUCT((rng<>"—")/COUNTIF(rng,rng&""))`), itens com revisão técnica; tabela por grau de aderência (itens e nºs de estoque, via `COUNTIF`) com total; tabela por família.
2. **Relação Estoque × Catálogo** (ordem do modelo, uma linha por item). Colunas:
   `Item do Modelo` (em negrito, sempre a 1ª coluna) | Nº de estoque | Nomenclatura | U.F. | QT (número) | Local de entrega | Família | Características-chave extraídas | Código do catálogo sugerido (número, negrito) | Padrão descritivo | Classe | Descrição do código do catálogo | Grau de aderência | Critério (Pontuação automática / Revisão técnica) | Características coincidentes | Divergências / Observações | Alt. 1 | Descrição alt. 1 | Alt. 2 | Descrição alt. 2 | Descrição completa do item.
3. **Por código de estoque**: nºs distintos, na ordem da 1ª ocorrência. A 1ª coluna `Item(ns) do Modelo` lista os números **um embaixo do outro** (`'\n'.join`), em negrito, com altura da linha `max(45, 13 × nº de itens)`. Depois vêm nº de estoque, nomenclatura, família, código do catálogo, descrição, grau, `COUNTIF` de itens, `SUMIF` da QT e observações.
4. **Pendências**: nºs de estoque com BAIXA ou SEM CORRESPONDÊNCIA. A 1ª coluna `Item(ns) do Modelo` (multilinha) é seguida de nº de estoque, nomenclatura, código do catálogo, grau, motivo/providência e as duas alternativas.
5. **Metodologia**: fontes (com a data da extração do catálogo), universo de comparação, atributos extraídos, pesos, critério de aderência, quantos nºs de estoque passaram por revisão manual, limitações e inconsistências cadastrais encontradas.

Aplique formatação condicional na coluna do grau: ALTA `C6EFCE`, MÉDIA `FFEB9C`, BAIXA `F8CBAD`, SEM CORRESPONDÊNCIA `FF9999`.

As fórmulas das abas Resumo e Por código de estoque devem referenciar a aba principal entre aspas simples (`'Relação Estoque × Catálogo'!$B$5:$B$334` — ajuste o intervalo ao nº de linhas). Atenção ao deslocamento de colunas na Por código de estoque: o nº de estoque fica na coluna B e o grau na G.

### Passo 6: conferência

- Recalcule as fórmulas do arquivo com uma ferramenta de recálculo de planilhas e exija zero erros.
- Releia com `data_only=True` e confira: itens = total do modelo; nºs de estoque = distintos; soma das aderências = total; primeira linha da Por código de estoque e da Pendências corretas.

## 3. Resposta ao usuário

Entregue o arquivo. No texto, inclua:
- a tabela do grau de aderência (itens e nºs de estoque);
- o que pede atenção: nºs de estoque revisados à mão, inconsistências cadastrais, lacunas do catálogo (candidatos a pedido de inclusão);
- o alerta de que a lista do catálogo tem data de extração e de que os códigos devem ser confirmados como ativos no portal oficial de compras antes de ir para o termo de referência, conforme a legislação de licitações aplicável.

Sem recapitular os passos. Ao final, ofereça um próximo passo (ex.: aplicar o código do catálogo no relatório de itens ou na segmentação).

## 4. Lições de um pregão de lubrificantes (exemplo ilustrativo, valores fictícios)

- Em um pregão de exemplo com ~330 itens / ~186 nºs de estoque, um resultado típico seria algo como ~190 itens com ALTA, ~90 com MÉDIA, ~45 com BAIXA e poucos SEM CORRESPONDÊNCIA; parte dos nºs de estoque passa por revisão manual.
- Nem sempre existe código no catálogo para cada grau ou norma: pode faltar, por exemplo, óleo diesel de um determinado grau SAE, ou códigos para certas normas militares (MIL-PRF-XXXXX, DEF STAN XX-XXX), fluido DOT 5, óleos/graxas de fluoropolímero e fluido lavador de para-brisa. Nesses casos indique o mais próximo com BAIXA, explique a diferença e sugira o pedido de inclusão.
- Correspondências boas e frequentes costumam existir para normas militares comuns de turbina e hidráulico, fluido à base de ureia, DOT 3/4, graxa de poliureia NLGI 2 e pasta de MoS2 — confirme sempre no catálogo vigente, pois os códigos mudam.
