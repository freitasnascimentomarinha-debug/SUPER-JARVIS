# Identidade Visual IPB Penha — gravuras, cartazes e anúncios da igreja, estilo marketing foto cheia, logo IPB branco, dourado e branco

## Quando usar
Criar qualquer material visual para a **1ª Igreja Presbiteriana da Penha** (Rua Guatemala, Nº 61, Penha, Rio de Janeiro): gravura de culto, batismo, anúncio de evento, post de Instagram, cartaz para a parede do templo, versão para imprimir. O pastor (Pr. Roberto Dias) aprova o conteúdo; o Marcus aprova o desenho.

## Linguagem visual (aprovada pelo Marcus, 08/12/2026)
Estilo **marketing / publicação de Instagram**, NÃO capa de documento. Foto em tela cheia (full-bleed), sem moldura, sem moldura dupla, sem fundo marfim. Texto por cima da foto com véu escuro para leitura. O Marcus rejeitou a versão "capa de documento" e aprovou a versão foto cheia.

## Paleta
- **Dourado**: `#C9A227` (dourado escuro, usado no selo de data e nas referências bíblicas). Selo dourado: `GOLD_D`.
- **Branco**: `#FFFFFF` (título, nome da igreja).
- **Off-white**: `#F5F0E6` (versículos, convite).
- **Véu escuro (scrim)**: gradiente vertical preto, topo ~60, meio ~115, fundo ~190 (Instagram); topo 80, meio 150, fundo 215 (A4 batismo). Para foto clara (batismo), reforçar com véu inferior transparente escuro ("película") do y=1950 até o fim, alfa máximo 110.

## Tipografia
- **Título**: Noto Serif Display Bold (`/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf`), branco, em **uma linha só** (reduzir o tamanho até caber; ex.: 88px reduzido até caber em 980px no Instagram, 200px no A4). Letra estilizada/elegante, aprovada pelo Marcus.
- **Nome da igreja (cabeçalho)**: Liberation Sans Bold, branco, centralizado, com **linha dourada embaixo ocupando toda a largura do texto** (não só um tracinho).
- **Referência bíblica** (ex.: "João 1.1–14", "Mateus 19.14", "Marcos 16.16"): Liberation Serif Italic, **dourado**.
- **Versículo / convite / endereço**: Liberation Serif Italic, off-white (versículo e convite) ou branco. Endereço bem pequeno (16px no Instagram, 42px no A4).
- **Selo data/hora**: Liberation Sans Bold, branco, sobre retângulo arredondado dourado (raio = metade da altura).

## Estrutura do layout (de cima para baixo)
1. **Cabeçalho**: "1ª Igreja Presbiteriana da Penha", centralizado, branco, linha dourada completa embaixo.
2. **Título**: grande, serif estilizado, branco, uma linha (ex.: "A LUZ VEIO AO MUNDO", "BATISMO" — sem "Batismo Infantil", só "BATISMO").
3. **Referência + versículo**: referência em dourado itálico; versículo em off-white itálico. Posicionar com cuidado para **não cobrir rostos, mãos nem velas**: no culto das velas, João+versículo na altura dos ombros, acima da chama (o dourado some na chama amarela); no batismo, o bloco do versículo começa abaixo do rosto do bebê (y=2130 no A4).
4. **Selo data/hora** (só na versão COM data): retângulo dourado arredondado, texto branco "20 DE DEZEMBRO • 18H30" (culto) ou "20 DE DEZEMBRO • 09H00" (batismo). Posicionar abaixo da mão da pessoa no centro, separado do versículo.
5. **Convite / frase de fechamento**: "Você é nosso convidado!" (culto) ou "Celebre conosco este momento de fé!" (batismo), off-white itálico.
6. **Versículo de fechamento** (batismo): "Quem crer e for batizado será salvo." — Marcos 16.16, dourado itálico.
7. **Endereço**: "Rua Guatemala, Nº 61, Penha, Rio de Janeiro", bem pequeno, itálico. Usar **Nº**, nunca escrever "número".
8. **Logo IPB**: **branco, centralizado no rodapé**, fundo transparente, **sem brilho/glow, sem fundo branco, sem selo/badge**. Largura 120px (Instagram) ou 300px (A4). Margem inferior 20px (Instagram) ou 120px (A4).

## Logo IPB
- Fonte oficial: `~/workspace/your_files/ebd-aula-davi-golias/assets/ipb-logo-oficial.png` (600×436 RGBA, sarça verde escura e letras cinzas, fundo transparente).
- Versão branca (usar nas gravuras): `~/workspace/gravuras-fundo/ipb-logo-branco.png` — todos os pixels opacos recoloridos de branco, preservando alfa/detalhe. Versão verde (`ipb-logo-verde.png`) existe mas o Marcus rejeitou logo verde na gravura 1 — **usar sempre a branca** nas gravuras.
- Nunca colocar logo verde, nunca colocar brilho atrás, nunca colocar fundo branco atrás, nunca deixar no canto direito (o Marcus achou estranho/cinza) — sempre **branco, centralizado, no rodapé**.

## Formatos
- **Instagram (quadrado)**: 1080×1080. Ex.: culto "A LUZ VEIO AO MUNDO".
- **Imprimir (A4 retrato)**: 2480×3508. Ex.: batismo. Foto de fundo em retrato.
- Ambos saem do mesmo script, com e sem data.

## Variantes: com data e sem data
O pastor pediu as duas fotos **sem o card de data/horário** (para uso sem data fixa). Regras da versão sem data:
- Mesmo layout, só **sem o selo dourado** de data/hora.
- **Os versículos descem para a altura onde estava o card**, para não ficar um buraco no meio: na Luz sem data, João vai para y=740 e o versículo para y=812 (abaixo da vela, sem encostar nela); no batismo sem data, o versículo vai para y=2480 e Mateus para y=2746, e o "Celebre" fica em y fixo 2880 (para não empurrar o texto para cima do logo).
- Na versão sem data, conferir que o texto do rodapé (Celebre/Marcos/endereço) **não sobreponha o logo** — o y acumulado do versículo descido empurra tudo para baixo; usar posição fixa para o "Celebre" se necessário.

## Script de construção
- `~/workspace/build-gravuras-v3.py` — gera as 4 versões (2 formatos × com/sem data). Usa PIL.
- Rodar normal: `python3 ~/workspace/build-gravuras-v3.py` (gera as COM data).
- Rodar sem data: `SEM_DATA=1 python3 ~/workspace/build-gravuras-v3.py` (gera as `-sem-data`).
- **Sempre conferir visualmente** (ler a imagem gerada) antes de entregar: checar sobreposição com rostos/mãos/velas, legibilidade do dourado sobre chama, posição do logo, e que nada sobreponha o logo.
- Fotos de fundo: velas `~/workspace/gravuras-fundo/media-generation-fundo-velas-igreja-0-*.webp` (1920×1280, pessoas segurando velas na igreja); batismo `~/workspace/gravuras-fundo/media-generation-fundo-batismo-crianca-0-*.webp` (1280×1920, mãos derramando água na cabeça do bebê).

## Conteúdo fixo (aprovado)
- Culto 20/12: **"A LUZ VEIO AO MUNDO"**, João 1.1–14, "E o Verbo se fez carne e habitou entre nós.", 20 DE DEZEMBRO • 18H30, "Você é nosso convidado!". **NÃO** chamar de "Culto das Luzes" — o pastor não usa esse nome.
- Batismo 20/12: **"BATISMO"**, Mateus 19.14, "Deixai vir a mim os pequeninos, porque dos tais é o Reino dos céus.", 20 DE DEZEMBRO • 09H00, "Celebre conosco este momento de fé!", "Quem crer e for batizado será salvo." — Marcos 16.16.
- Igreja: 1ª Igreja Presbiteriana da Penha. Endereço: Rua Guatemala, Nº 61, Penha, Rio de Janeiro.
- As gravuras serão expostas na parede do templo. Não enviar ao pastor sem o Marcus pedir explicitamente.

## Regras aprendidas com o Marcus (não repetir os erros)
- Título numa linha só; se não couber, diminuir a fonte, não quebrar.
- Referência dourada não pode ficar sobre chama de vela (o amarelo some).
- Versículo não pode cobrir rosto de bebê nem rosto do homem atrás.
- Logo sempre branco, centralizado, sem brilho, sem fundo.
- Endereço bem pequeno; se o Marcus pedir menor, diminuir mais.
- Ajustes são sempre "um pouquinho" — mover em passos pequenos (15–30px) e conferir.
- Entregar sempre com áudio; gerar o áudio por último e anexar na mesma resposta.
