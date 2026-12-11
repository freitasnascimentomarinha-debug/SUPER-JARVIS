---
name: "ebd-infantil"
description: "Monta aulas da EBD (roteiro do professor + folhinha) e estudos em família para crianças e adolescentes de 2 a 17 anos, pela teologia reformada, para a Igreja Presbiteriana do Brasil."
---

# EBD infantil e estudo em família (IPB)

Use quando o Marcus pedir folhinha, aula da EBD, roteiro do professor, atividade bíblica ou estudo em casa com o Ben e a Sarah.

## 1. Primeira pergunta, sempre
Antes de montar, pergunte: **é para a igreja ou para casa?** (a abordagem muda). Se faltar, pergunte também o tema/passagem e a faixa etária.

- **Igreja:** aula da EBD = roteiro do professor + folhinha da turma.
- **Casa:** estudo diário de 10 a 15 minutos, conduzido pelos pais com o Ben (6 anos) e a Sarah (5 anos), nas 6 etapas: Acolhimento, Leitura, Entendendo, Conversando, Vivendo, Orando.

## 2. Regras de conteúdo (valem para os dois formatos)
1. **Versículo-chave sai da própria passagem da história.** Versículos de outros livros só como apoio (ex.: em "Apontando para Cristo").
2. **Pergunta de acolhimento** abre a aula, antes da oração, despertando curiosidade.
3. **Faixa "Onde estamos na grande história":** Criação · Queda · Promessa · Jesus · Igreja · Nova criação, com "estamos aqui".
4. **Caixa "O que a Bíblia ensina e o que não devemos confundir":** contexto/porquê da passagem + erros doutrinários a evitar + aviso contra lição moralista (ex.: Davi e Golias não é "vencer seus gigantes"; a Moeda Perdida é Deus buscando o pecador).
5. **✦ marca o que é imaginação nossa** na historinha; o professor avisa que essa parte não está na Bíblia.
6. **Cristo no centro:** toda aula tem "Apontando para Cristo".
7. **Doutrina reformada (Westminster/IPB):** use a skill conteudo-cristao-reformado. Perguntas e respostas escritas para a idade, com base no Breve Catecismo e na CFW; avisar que não são o texto oficial do catecismo infantil.
8. Oração no início e no final; a final aplica a lição.
9. Em série, seguir a grande narrativa em módulos: Deus e criação, pecado, Noé, Abraão, José, Moisés, Israel/conquista, reis e profetas, chegada de Jesus, vida e ensinos, cruz e ressurreição, igreja e esperança.

## 3. Estrutura da aula da IGREJA (5 páginas)
- p1: título, objetivo, material; faixa da grande história; caixa "não devemos confundir"; 1 Acolhimento; 2 Oração de abertura.
- p2: 3 Versículo-chave (com gestos/rima); 4 Historinha com perguntas durante e legenda ✦.
- p3: 5 Apontando para Cristo; 6 Doutrina (P/R + cuidado + refs BC/CFW); 7 Atividade em sala; 8 Oração final.
- p4–p5: folhinha da criança.
- Modelo de código (canal kids-ebd): /mnt/project-files/ebd/gerar_criacao_acao_gracas_aula.py (helpers cabecalho(professor), texto, secao, item, caixa, linha_do_tempo(y, atual=N), rodape).
- Citações do Breve Catecismo: copiar o texto oficial do site (dados/breve_catecismo.json do repositório ipbpenha), nunca de memória. Texto da CFW só como resumo, marcado como tal.

## 4. Estrutura do estudo em CASA (5 páginas)
- Cabeçalho "Pequenos conhecedores da Palavra · Estudo em família".
- p1: verdade principal, versículo, material; faixa; caixa "não confundir"; 1 Acolhimento; 2 Leitura.
- p2: 3 Entendendo (+ Jesus); 4 Conversando: perguntas da Sarah (compreensão) e do Ben (interpretação, "por quê?"), cada uma com resposta orientativa para os pais em itálico.
- p3: 5 Vivendo (casa, escola, amigos + desafio + versículo em partes: juntos, depois cada um sozinho); 6 Orando (oração ligada ao tema); 7 Atividades; rodapé anuncia a próxima lição.
- p4: folhinha da Sarah (responde falando, apontando, pintando, desenhando; sem leitura).
- p5: folhinha do Ben (ordenar, ligar, escrever palavras curtas, responder um "por quê?").
- Mesma verdade e mesmo versículo para os dois. Uma lição numerada por arquivo (apostila progressiva).
- Modelo de código (canal kids-ebd): /mnt/project-files/ebd/casa/gerar_licao01_casa.py.

## 5. Linguagem por faixa etária
- **2 a 5:** frases curtíssimas, repetição, gestos, pintar/cobrir/apontar.
- **6 a 9:** diálogo, perguntas durante a história, palavras curtas, jogos simples.
- **8 a 13 (pré-adolescentes):** Bíblia aberta na mão, procurar referências, perguntas de interpretação, ligar a passagem a outras partes da Bíblia, doutrina com o texto do Breve Catecismo, aplicação na escola e nas amizades; atividades de lógica e palavras (cruzadinha, código, quem disse, linha do tempo). Pintar só se fizer sentido.
- **14 a 17 (adolescentes):** estudo indutivo (observar, interpretar, aplicar), contexto histórico e literário, perguntas de cosmovisão e objeções reais (ciência, cultura, redes sociais), CFW citada, debate em grupo, diário/reflexão escrita, desafio prático da semana. Sem desenho infantil; layout limpo de apostila.

## 6. Folhinha (formato visual)
- PDF A4 para imprimir, Python 3 + reportlab (sem pip; fontes DejaVu do sistema).
- Cabeçalho em toda folhinha: sarça (assets/sarca.png) + "Igreja Presbiteriana do Brasil" + "Escola Bíblica Dominical" + campos Nome, "Igreja: IPB – ____" e Data. Nunca "1ª Igreja Presbiteriana da Penha" nos PDFs (o nome da Penha fica só no site). Nas notas do sermão, o campo da igreja vai junto do nome ou sob o logo, se não couber.
- Só uma página de pintar por arquivo; tipos de exercício sem repetir no mesmo arquivo.
- **Variedade é regra, não opção.** Nunca repetir o mesmo conjunto de exercícios entre faixas etárias nem entre temas da mesma leva: cada folhinha usa uma combinação própria de tipos, adequada à idade (erro já cometido: 15 folhinhas com os mesmos exercícios; o Marcus reclamou). Antes de montar, escolha os tipos de cada faixa e confira que nenhum par de arquivos repete o conjunto.
- **Se o catálogo (/mnt/project-files/ebd/repertorio-exercicios.md) não abrir** (só existe nas sessões do canal kids-ebd; em outras sessões o caminho não existe), NÃO improvisar com os 3 ou 4 exercícios de sempre: use a lista mínima abaixo e avise o Marcus de que o catálogo não estava acessível.
- **Lista mínima de tipos (já implementados em reportlab, tamanho que cabe em 2 páginas de aluno)**:
  - Até 7 anos: labirinto; ligar pontos (estrela, arco, coração, casa, barco); sete erros entre duas figuras (só em imagem com espaço; contar as diferenças realmente desenhadas e escrever esse número); contar e pintar; sudoku de figuras 4x4; sequência (o que vem depois?); recortar e colar o versículo em ordem; balões de fala para desenhar; ligar; carimbo do dedinho por dia; quadradinhos de revisão.
  - 8 a 13 anos: cruzadinha; caça-palavras; código secreto (A=1…); linha do tempo; escada do versículo (lê e vai apagando); personagem misterioso; caminho da verdade (casas verdadeiras formam o caminho); verdadeiro ou falso; mapa mental; quem disse; ligar.
  - 14 a 17 anos: estudo indutivo (observar, interpretar, aplicar) com mapa mental, quadro comparativo, decifrar ligando textos a ensinos, oração escrita e desafio da semana.
  - Ainda NÃO implementados (fazer quando houver o catálogo): sombra certa, rebus, quebra-cabeça, fantoche, máscara, labirinto com personagens desenhados (hoje usa rótulos de texto).
- Cada exercício leva gabarito no roteiro do professor; a descrição das atividades no roteiro deve bater com os exercícios realmente usados.
- Folhinha = 2 páginas de aluno; o roteiro do professor = 3 páginas; total 5. Se estourar, cortar texto do roteiro, não exercício. Conferir com pdfinfo e pdftotext ("Nome:" marca as páginas do aluno).
- Catálogo de ~60 tipos de exercício (canal kids-ebd): /mnt/project-files/ebd/repertorio-exercicios.md (marcar [U] ao usar um tipo novo). Grupos: visuais e motores (pintar, desenhar, ligar pontos, sombra certa, recortar e colar, quebra-cabeça, fantoche, máscara); lógica (labirinto, sete erros, sequência, padrão, sudoku de figuras, caminho das pedras); palavras (cobrir letras, completar com banco de palavras, código secreto, caça-palavras, cruzadinha, versículo embaralhado, acróstico, rebus); compreensão (ligar, verdadeiro ou falso, quem disse, múltipla escolha, linha do tempo, mapa, achar na Bíblia, quadro comparativo, personagem misterioso, quadrinhos); memorização (escada do versículo, some-some, carimbo de memória).
- Labirinto: personagens desenhados de verdade no início e no fim, não ícones.

## 7. Ilustrações
- Estilo: cartoon fofo para colorir, traço preto grosso, fundo branco, sem sombra nem cinza.
- **Fonte principal: Figma generate_image** (modelo gpt-image-2.5-sunburst, 2 créditos por imagem; arquivo "EBD - Ilustrações para colorir", fileKey rVVeAgD6gD8MkmoX0An83k). Baixar com get_screenshot enableBase64Response=true (maxDimension 1536 para imagens largas).
- Prompt base (em inglês): "Children's coloring book page, cute cartoon style, clean thick black outlines on pure white background, no shading, no gray, no color. [cena]. Big friendly eyes, simple shapes... No text."
- Economia: várias figuras num prompt (grade 2x2, 3x2) e recortar com PIL.
- **Nunca retratar Deus** (2º mandamento): mostrar a criação e as pessoas.
- Reaproveitar o banco de imagens (canal kids-ebd: /mnt/project-files/ebd/assets/) antes de gerar novo.
- Último recurso: jesusvoltara.com.br (screenshot via Firecrawl e limpeza do traço). Não reciclar desenhos do banco como "plano B".
- Canva generate-image não tem créditos. Informar os créditos do Figma gastos.

## 8. Entrega
- Salvar no canal kids-ebd em /mnt/project-files/ebd/ (casa em ebd/casa/), anexar o PDF na resposta e resumir em poucas linhas o que tem em cada parte.