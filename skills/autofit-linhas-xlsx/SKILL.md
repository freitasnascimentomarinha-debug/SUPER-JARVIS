---
name: autofit-linhas-xlsx
description: Ajusta a altura das linhas de uma planilha .xlsx para que todo o conteúdo das células (inclusive texto com quebra de linha) fique visível, usando o motor de layout real do LibreOffice — não uma estimativa por contagem de caracteres. Use sempre que o usuário pedir para "aumentar a altura das linhas", "ajustar a altura para caber o conteúdo", "autofit de linha", "fazer a linha crescer para mostrar tudo", "planilha com texto cortado/truncado", ou pedir que isso comece "a partir do item 1" (ou de qualquer outra linha/marcador específico) de uma planilha de itens (por exemplo, um modelo de proposta). Detecta automaticamente a linha do item 1 procurando o cabeçalho "ITEM", mas também aceita linha inicial/final explícitas. Não confundir com as skills de segmentação, catalogação ou pesquisa de preços — esta skill NÃO analisa o conteúdo dos itens, apenas ajusta a apresentação visual (altura das linhas) do arquivo .xlsx.
---

# Autofit de Altura de Linhas em .xlsx

Ajusta a altura das linhas de uma planilha Excel para que **todo o conteúdo
de cada célula apareça**, sem cortes — usando o próprio motor de renderização
do LibreOffice (via automação headless/UNO) para calcular a altura exata,
levando em conta fonte, largura de coluna, quebra de texto e células
mescladas. Isso é bem mais preciso do que estimar por contagem de caracteres.

## Quando usar

- "Ajusta a altura das linhas para aparecer todo o conteúdo"
- "A partir do item 1, aumenta a altura das linhas"
- "Essa planilha tá com texto cortado, dá pra corrigir?"
- "Faz autofit das linhas dessa planilha de itens"

## Como usar

O script principal é `scripts/autofit_rows.py`. Ele SEMPRE precisa ser
chamado via linha de comando, nunca reescreva essa lógica manualmente com
openpyxl — o openpyxl não calcula altura de texto, só o LibreOffice faz
isso corretamente.

### Passo 1 — Garantir um caminho legível e gravável

O arquivo de entrada precisa estar num caminho legível. O script já faz
uma cópia interna de trabalho antes de processar (ver detalhe técnico 2),
então basta apontar `--input` para o arquivo do usuário.

### Passo 2 — Rodar o script

Caso mais comum — detecção automática do item 1 (procura o cabeçalho
"ITEM" na aba e localiza a primeira linha abaixo dele com valor `1`):

```bash
python3 scripts/autofit_rows.py \
  --input "ARQUIVO.xlsx" \
  --output "ARQUIVO_autofit.xlsx"
```

Se o usuário indicar linha inicial e/ou final explícitas (ou a detecção
automática falhar porque a planilha não usa "ITEM" como cabeçalho):

```bash
python3 scripts/autofit_rows.py \
  --input "ARQUIVO.xlsx" \
  --output "ARQUIVO_autofit.xlsx" \
  --start-row 24 --end-row 1211 --sheet "Plan1"
```

Outras opções úteis:
- `--header-label "TEXTO"` — muda o rótulo do cabeçalho procurado (padrão `ITEM`)
- `--no-wrap` — não força quebra de texto (`wrap`) nas células antes do
  autofit; use só se a planilha já estiver formatada como o usuário quer.
  Por padrão, o script ATIVA a quebra de texto nas células não vazias do
  intervalo, porque sem isso aumentar a altura da linha não revela mais
  conteúdo (o texto continua cortado horizontalmente).

### Passo 3 — Copiar para outputs e apresentar

Depois, entregue o arquivo `ARQUIVO_autofit.xlsx` ao usuário.

## Detalhes técnicos importantes (não pular)

1. **Por que LibreOffice, e não openpyxl puro**: calcular a altura de uma
   linha exige medir como o texto quebra dentro da largura real da coluna
   (ou do bloco de colunas mescladas) com a fonte exata — isso é rendering,
   não aritmética. O LibreOffice headless faz esse cálculo de verdade via
   a propriedade `OptimalHeight` de cada linha.

2. **Arquivo de entrada precisa estar em pasta gravável.** Se o LibreOffice
   abrir o arquivo direto de uma pasta somente leitura (como uma pasta de
   uploads somente leitura), ele silenciosamente **não recalcula** a
   altura das linhas — sem erro nenhum, o arquivo salvo sai idêntico ao
   original. O script já copia a entrada para uma pasta temporária gravável
   antes de processar; não pule essa etapa se for adaptar o script.

3. **É preciso LER a propriedade `Height` depois de setar
   `OptimalHeight = True`.** Sem essa leitura, o cálculo fica pendente
   (lazy) e pode não ser persistido no arquivo salvo em seguida. O script
   já faz isso (`_ = row.Height` dentro do laço).

4. **Cabeçalho e linhas fora do intervalo pedido não são tocados** — o
   script só mexe nas linhas entre `--start-row` e `--end-row` (ou entre o
   item 1 detectado e a última linha com dado).

5. **Todo o resto da formatação é preservado**: valores, fórmulas, cores,
   bordas, mesclagens, larguras de coluna. Pode aparecer diferença
   cosmética em quebras de linha dentro de texto (`_x000D_` vira `\r`
   real) — isso é só uma normalização de codificação do LibreOffice, o
   conteúdo visível é o mesmo.

6. **Tempo de execução**: alguns segundos para planilhas de até ~1.200
   linhas (inclui abrir e fechar uma instância headless do LibreOffice).

## Solução de problemas

- **"Não consegui localizar automaticamente a linha do item 1"**: a
  planilha não tem uma célula com o texto exato "ITEM" (ou o rótulo
  passado em `--header-label`), ou não há valor `1` logo abaixo na mesma
  coluna. Pergunte ao usuário a linha inicial e use `--start-row`.
- **Erro de conexão ao LibreOffice**: raro, mas se acontecer, tente
  rodar de novo — o script já tenta reconectar por até 30 segundos antes
  de desistir.
