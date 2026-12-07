---
name: croqui-institucional
description: >
  Gera e atualiza croquis de posicionamento para fotos institucionais com múltiplas fileiras,
  seguindo regras de protocolo e ordem de precedência. Use esta skill sempre que o usuário mencionar
  croqui de foto, posicionamento para foto institucional, distribuição de pessoas em fileiras
  para foto, reorganização por ausência em foto oficial, ou qualquer variação de "fazer croqui
  de foto" com lista de participantes. Também use quando o usuário disser que alguém vai faltar
  e precisar reorganizar as posições. IMPORTANTE: nunca gere o croqui sem antes perguntar
  quantas pessoas ficam em cada fileira e obter confirmação explícita do usuário.
---

# Skill: Croqui de Foto Institucional

Gera um croqui visual interativo (HTML) para posicionamento em fotos institucionais, respeitando
protocolo de precedência e regras de distribuição por fileiras.

---

## ⚠️ ETAPA OBRIGATÓRIA ANTES DE GERAR

**NUNCA gere o croqui diretamente.** Sempre siga este fluxo:

### Passo 1 — Coletar a lista
Receber do usuário (ou extrair de imagem/tabela):
- Nome, cargo/nível hierárquico, função/organização de cada pessoa
- Ordem de precedência (quem é o nº 1, nº 2, etc.)

### Passo 2 — Perguntar a distribuição das fileiras
Após identificar o total de pessoas, **perguntar explicitamente**:

> "Identifiquei **X pessoas** no total. Como você quer distribuir as fileiras?
> Sugestão padrão: **Y na frente e Z atrás** (frente sempre igual ou 1 a mais).
> Posso usar essa sugestão ou prefere outra distribuição?"

Aguardar a resposta. Só avançar após confirmação.

### Passo 3 — Confirmar o layout antes de gerar
Mostrar o resumo do posicionamento calculado:

> "Com **Y na frente e Z atrás**, o layout ficará:
> - Frente (esq→dir): [nomes]
> - Trás (esq→dir): [nomes]
> Confirma ou há ajustes?"

Aguardar confirmação. Só então gerar o HTML.

---

## Regras de Posicionamento

### Fila da Frente
- O **nº 1** (autoridade máxima) fica **no centro**
- Intercala a partir do centro em ordem crescente:
  - **Direita** = números pares (2, 4, 6…) do mais próximo ao mais distante
  - **Esquerda** = números ímpares (3, 5, 7…) do mais próximo ao mais distante

```
Esq ←  [11][9][7][5][3] | [1] | [2][4][6][8][10][12]  → Dir
```

### Fila de Trás
- O **menor número da trás** fica à **esquerda**, mais próximo ao centro (atrás do nº 1)
- Intercala a partir desse ponto:
  - **Esquerda** = ímpares do grupo (13, 15, 17…) do mais próximo ao mais distante
  - **Direita** = pares do grupo (14, 16, 18…) do mais próximo ao mais distante

```
Esq ←  [21][19][17][15][13] | [14][16][18][20][22]  → Dir
```

### Equilíbrio entre Fileiras
- Frente sempre igual ou 1 pessoa a mais que a trás
- Se diferença ≥ 2 → redistribuir
- Sugestão padrão: `frente = ceil(total/2)`, `trás = floor(total/2)`
- O usuário pode definir outra distribuição — respeitar a escolha dele

---

## Regra de Ausência

Quando alguém falta:
1. Remover o ausente da lista
2. Renumerar todos os presentes sequencialmente (sem pular)
3. **Perguntar** como ficam as fileiras com o novo total
4. Aguardar confirmação
5. Aplicar intercalação com nova numeração
6. Manter nomes, cargos e funções — só os números mudam

---

## Dados de Cada Pessoa

```
nome | cargo/nível | função/organização | indicadores visuais
```

**Indicadores visuais por nível hierárquico (opcional):**
- Defina com o usuário um marcador por nível (ex.: estrelas, cores ou selos) e as cores de cada um.
- Exemplo genérico: nível mais alto → 4 marcadores; níveis seguintes → 3, 2 ou nenhum.
- O nº 1 pode ter destaque próprio (ver "Destaque do nº 1" abaixo), independente do marcador de nível.

---

## Output: Arquivo HTML

Gerar arquivo `.html` único com:

### Estrutura Visual
- Fundo **branco**, fontes Bebas Neue + Montserrat (Google Fonts)
- Header: título "FOTO INSTITUCIONAL", subtítulo do evento/ano
- Indicador de câmera centralizado
- Duas fileiras de avatares com silhueta SVG
- Cada avatar: badge com número, nome, cargo, função, indicadores visuais

### Objeto JavaScript por pessoa
```javascript
{ num, name, role, func, stars, center: true/false }
```

### Destaque do nº 1 (autoridade máxima)
- Avatar maior com borda dourada
- Nome e cargo em vermelho
- Função em dourado
- Marcadores de nível máximo (se definidos)

### Intercalação — implementação
```javascript
// Frente: nº1 no centro, pares à direita, ímpares à esquerda
const esq = pessoas.filter((_, i) => i > 0 && i % 2 === 0).reverse();
const dir = pessoas.filter((_, i) => i % 2 === 1);
const layoutFrente = [...esq, centro, ...dir];

// Trás: menor nº à esquerda, ímpares do grupo à esq, pares à dir
const esqTras = trasGrupo.filter((_, i) => i % 2 === 0).reverse();
const dirTras = trasGrupo.filter((_, i) => i % 2 === 1);
const layoutTras = [...esqTras, ...dirTras];
```

### Cores dos marcadores (exemplo — ajuste com o usuário)
```javascript
const cor = { 4: '#8fa8c8', 3: '#c9a84c', 2: '#6b9fd4' };
```

### Rodapé
- Nome da organização em destaque
- Desenho de prédio em SVG (fachada, janelas, porta, mastro com bandeira)
- Legenda: Autoridade máxima · Fila da Frente · Fila de Trás

---

## Fluxo Completo Resumido

```
1. Receber lista de participantes
       ↓
2. PERGUNTAR distribuição das fileiras → aguardar resposta
       ↓
3. Calcular layout e MOSTRAR resumo → aguardar confirmação
       ↓
4. Gerar HTML → salvar como croqui_[evento]_[ano].html na pasta de saída do usuário
       ↓
5. Apresentar o arquivo
```
