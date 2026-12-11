# Gerador de documentos

Os documentos são gerados por código (biblioteca `docx` do Node). A geração é repetível: muda o
sistema, roda de novo, e os 8 saem atualizados e coerentes entre si.

## Arquivos (`scripts/gerador/`)

| Arquivo | Gera |
|---|---|
| `lib.js` | Utilitários: parágrafos, títulos, listas, tabelas, assinaturas, imagem, cabeçalho e rodapé com paginação |
| `anexo_b.js` (+ `funcionalidades.js`) | DVS – Anexo B (a seção 1.1 fica em `funcionalidades.js`) |
| `anexo_c.js` (+ `arquitetura.png`, de `diagrama.py`) | DAIS – Anexo C |
| `anexo_lgpd_g.js` | Formulário LGPD e Termo de Aceitação (Anexo G) |
| `anexo_a.js` | Resumo de Definições de SI (Anexo A da 31/002) |
| `manual.js` | Manual do Usuário (lê as capturas JPG de `MANUAL_IMG` ou `./capturas`) |
| `contingencia.js` | Anexo ao Plano de Contingência |
| `gerar.js` | Roda todos: `node gerar.js <pasta-saida>` |

Todos vêm preenchidos com o SISFERIAS, que é o exemplo completo de tom, nível de detalhe e campos em
vermelho. Os resultados estão em `assets/exemplo-sisferias/`.

## Convenção de marcação no texto

- `[[texto]]` sai em **vermelho**: campo a preencher ou confirmar pela OM.
- `**texto**` sai em negrito.
- `P()` parágrafo justificado, `C()` centralizado, `H1()`/`H2()` títulos (já com `keepNext`),
  `B()` marcador, `N()` lista numerada, `BR()` quebra de página, `SP(n)` linhas em branco.
- `table(linhas, larguras, { header, firstColBold, firstColFill })`. As larguras são em DXA e somam
  `CONTENT_W` (9638 = A4 com margens de 2 cm). As linhas não quebram entre páginas.
- `signatures([[linhas col1], [linhas col2]])`: bloco de assinaturas lado a lado, sem bordas.
- `build({ out, norma, anexo, headerLines, arquivo, children })`: cabeçalho com norma e anexo à
  direita, linhas do sistema à esquerda e rodapé "Arquivo: ... pág/total".

## Passo a passo para um sistema novo

1. Copie `scripts/gerador/` para uma pasta de trabalho, com `npm i docx` ou `NODE_PATH` apontando para
   um `docx` global.
2. Troque em todos os arquivos o nome da OM, a OM superior, a OM Reguladora, o nome e a sigla do
   sistema, a versão e o nome dos arquivos de saída. Busque por `SISFERIAS`, `COpAb`, `DPM`, `DAbM`
   e `3.0.`.
3. Reescreva o conteúdo **a partir do sistema real**: leia o código (rotas, telas, perfis, esquema do
   banco) antes de escrever as funcionalidades, os perfis, a arquitetura e o inventário. Mantenha as
   seções e a ordem dos modelos oficiais (`assets/modelos-oficiais/`).
4. Atualize o diagrama em `diagrama.py` (Pillow) e gere `arquitetura.png`.
5. Gere as capturas do manual com dados fictícios. Veja `scripts/capturas-manual-exemplo.mjs`:
   - sobe o sistema numa pasta temporária com contas fictícias e fotos geradas;
   - navega com Playwright (viewport 1440×900, escala 1.5, `locale pt-BR`, fuso America/Sao_Paulo);
   - salva PNGs.

   Depois, recorte, reduza para JPG (máx. 1600 px) e ponha em `capturas/`.
6. `node gerar.js saida/`.
7. **Valide e converta**:
   - valide os .docx com o validador da skill de docx, se disponível;
   - PDF: `soffice --headless --convert-to pdf --outdir saida/pdf saida/*.docx`;
   - abra algumas páginas como imagem (`pdftoppm -r 60 -png`) e confira o layout: tabelas, quebras e
     títulos órfãos;
   - confira a versão em todos com `pdftotext ... | grep -o "3\.0\.[0-9]"`.
8. Liste os campos em vermelho: `python3 scripts/campos_vermelhos.py saida/*.docx`.

## Documentação do Sistema (`scripts/documentacao/`)

Junta a capa, o guia de instalação e o documento de conformidade do repositório:
```bash
pandoc capa2.md INSTALACAO.md CONFORMIDADE.md -f gfm -t docx -o Documentacao_do_Sistema.docx
pandoc capa.md INSTALACAO.md CONFORMIDADE.md -f gfm -t html5 -s --metadata pagetitle="..." \
  --css doc.css --embed-resources -o doc.html
node pdf.mjs $PWD/doc.html Documentacao_do_Sistema.pdf   # Chromium/Playwright, A4 com cabeçalho e paginação
```
Atualize a versão em `capa.md`, `capa2.md` e no cabeçalho de `pdf.mjs`.

## Problemas de layout já resolvidos (não reintroduza)

- **Tabelas encostadas viram uma só no Word**: `build` insere um parágrafo mínimo entre tabelas
  seguidas (`separateTables`).
- **Título sozinho no fim da página**: `keepNext` nos títulos e nas linhas de assinatura.
- **Formulário LGPD transbordando para a 3ª página**: reduza o espaçamento e o tamanho da fonte das
  observações (18 half-points).
- **Tabelas com muitas colunas**: redistribua as larguras quando acrescentar uma coluna.
  Exemplo: a tabela "Resumo por perfil" do DVS com 5 colunas usa `[2600, 1500, 1800, 1700, resto]`.
- Fonte Arial em todo o documento, A4 e margens de 2 cm, como nos modelos.

## Observações sobre o exemplo

- As capturas do manual do SISFERIAS não acompanham a skill (o manual pronto está em
  `assets/exemplo-sisferias/`). Para rodar `manual.js`, gere as capturas do sistema novo.
- `capturas-manual-exemplo.mjs` aponta para o repositório e as telas do SISFERIAS. Use-o como
  roteiro: troque `ROOT`, as contas fictícias, os seletores e os nomes das figuras.
- **Data da capa do Manual:** é sempre o dia em que o manual é gerado, no horário de Brasília
  (`HOJE` em `manual.js`). Não deixe a data em vermelho para preencher.
- **Parte III do Manual (Instalação):** fotos reais do instalador do Windows. Tire-as com o workflow
  "Capturas do instalador" (execução manual) e recorte cada foto na janela do assistente antes de usar.

## Manual do Usuário: o que aprendemos

- **Toda janela nova ganha uma seção completa**, nunca só um parágrafo. A seção tem:
  - passo a passo numerado de onde clicar;
  - figura do botão que abre a janela;
  - figura da **janela inteira**, com `locator('[role=dialog]').screenshot()` e viewport alto (ex.: 1440×1500) para caber tudo;
  - **tabela campo a campo** ("Campo | O que é | Como preencher"), com as regras de negócio e um exemplo;
  - figura do **documento gerado** (docx → PDF com soffice → PNG recortado e com borda);
  - descrição de cada parte do documento gerado.
  Exemplo: seção "Requerimento de férias" do manual do SISFERIAS.
- **Recapture as telas depois de qualquer mudança visual** (botões, cabeçalho, logo) e depois de trocar
  a versão: a tela de login mostra a versão.
- **Não apague a pasta das figuras finais ao recapturar.** Ela também guarda imagens que não vêm do
  script de capturas (fotos do instalador, janela do requerimento). Sobrescreva arquivo por arquivo.
- **Manual sem campos em vermelho.** Ele vai junto com o instalador para qualquer OM. Use textos
  genéricos e verdadeiros: "https://<nome ou IP do servidor>:3000", "Administrador do sistema na OM",
  "Divisão de Informática da OM". Confira com `campos_vermelhos.py` (deve dar 0).
- **Documentação oficial é para a rede da OM:** sem celular, Wi-Fi doméstica ou marcas de antivírus.
- Ao incluir uma Parte nova, atualize o sumário (lista no início de `manual.js`) e use uma numeração de
  lista nova (`nums4`, `nums5`… declaradas em `lib.js`). Reaproveitar uma numeração continua a contagem
  da seção anterior.

## Pacote final da homologação

Quando o usuário pedir "todos os documentos", entregue um zip organizado:
```
Pacote_Homologacao_<SISTEMA>_<versão>/
├── 0 - LEIA-ME - Roteiro da homologação (.pdf e .docx)
├── 1 - Word (preencher e assinar)/
└── 2 - PDF (conferência)/
```
O roteiro (modelo em `scripts/documentacao/roteiro-homologacao.md`, convertido com pandoc e soffice) tem:
- a tabela dos documentos do ofício, com norma, quem preenche, quem assina e **quantos campos em
  vermelho** cada um tem (contados com `campos_vermelhos.py`);
- o que fica na OM, fora do ofício (o Plano de Contingência);
- como finalizar no Word: preencher, cor **Automático**, exportar PDF e assinar;
- o que o avaliador vai pedir: versão instalada, certificado do CTIM, varredura, cópia da chave;
- a conferência feita: versão única, números dos testes e dados fictícios.

Antes de montar, confira que **só uma versão** aparece nos PDFs (`pdftotext | grep -o "X\.Y\.[0-9]" | sort | uniq -c`).
Legendas do tipo "capturadas na versão X" denunciam versões antigas: tire a versão da legenda.
