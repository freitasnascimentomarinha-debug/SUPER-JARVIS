---
name: ler-documento-escaneado
description: Ler e validar documento escaneado ou PDF só-imagem (certidão, RG, comprovante) sem errar: renderizar em 300 DPI, ler campo a campo, decodificar QR Code como autoridade, validar selo no site oficial e só afirmar divergência após reler em alta resolução.
---

# Ler e validar documento escaneado — PDF imagem, certidão, selo, QR Code, validação

## Quando usar
Quando o usuário enviar um PDF escaneado ou só-imagem (sem camada de texto) e pedir para ler, extrair dados, conferir ou validar o documento (ex.: certidão de nascimento, RG, comprovante, selo de cartório).

## Regra de ouro
Nunca relatar um detalhe específico (nome, data, número, código) a partir de uma única vista de página inteira em baixa resolução. O que parece legível de longe quase sempre não está — e o modelo preenche lacunas com o que espera ver (nome do arquivo, contexto da conversa). Isso já causou um erro grave: nomes, datas e selo inventados a partir de uma leitura em 200 DPI.

## Procedimento

### 1. Verificar se há camada de texto
- Rode `pdftotext -layout arquivo.pdf -`. Se sair texto, use-o (é confiável).
- Se sair vazio, é PDF só-imagem: siga o fluxo abaixo.

### 2. Renderizar em alta resolução
- `pdftoppm -png -r 300 -singlefile arquivo.pdf /tmp/doc300`
- 200 DPI não basta para letra pequena, selo e QR Code.

### 3. Ler campo a campo (nunca a página inteira de uma vez)
- Para cada campo que importa (nome, CPF, data de nascimento, filiação, matrícula, selo, cartório, data de emissão), recorte a região do campo e amplie antes de ler.
- Exemplo: abrir a imagem renderizada e recortar `(x0, y0, x1, y1)` do campo, depois ler o recorte ampliado.
- Se um campo não estiver legível mesmo ampliado, diga "não consegui ler" — nunca adivinhe ou preencha com o contexto.

### 4. QR Code é autoridade (decodificar PRIMEIRO)
- Se o documento tem QR Code, decodifique-o antes de qualquer leitura visual.
- Ferramenta: `~/workspace/venvs/qr/bin/python` com `cv2.QRCodeDetector` (opencv-python-headless). Decodificar a imagem inteira; se falhar, recortar a região do QR e tentar de novo.
- Use o dado do QR como fonte primária de códigos e identificadores (ex.: `SELO=ABCD12345XYZ|SERV=0000|TIPO=RRN|DATA=01/01/2026`).
- Se a leitura visual de um código contradiz o QR, confie no QR e releia o visual em alta ampliação.

### 5. Validar selo/código no site oficial (quando houver)
- Certidão de cartório (RJ): consultar o selo no Portal Extrajudicial do TJRJ (`https://www3.tjrj.jus.br/PORTALEXTRAJUDICIAL/ConsultaSelo/Selo/Index`), formato EAAA-00000 + aleatório XXX (ex.: Selo ABCD12345, Aleatório XYZ). Resolver o hCaptcha e clicar Buscar.
- Salve a página de resultado em PDF como comprovante e entregue ao usuário.
- Compare os dados do site (cartório, data do ato, tipo, nome das partes, livro/folha/termo, matrícula) com os campos lidos do documento.

### 6. Antes de afirmar divergência, reler
- Se a leitura do documento discordar de fonte oficial (site, QR), NÃO conclua que o documento está errado. Releia o documento em alta resolução, campo a campo. Na imensa maioria das vezes o erro é da leitura, não do documento.
- Só afirme divergência depois de reler e confirmar o campo em alta ampliação.

### 7. Relatar com fonte
- Para cada fato, diga de onde veio (campo lido em 300 DPI, QR decodificado, site oficial).
- Se algo não foi lido com segurança, diga explicitamente.
- Se o usuário questionar um achado ("onde você viu isso?"), reverificar na fonte primária em alta resolução antes de defender.

## Erros comuns
- Ler a página inteira em 200 DPI e relatar detalhes — é assim que nascem nomes e códigos inventados.
- Ignorar o QR Code e confiar só no olho para códigos pequenos.
- Concluir divergência sem reler — a fonte oficial quase sempre está certa.
- Usar `pdftotext`, ver saída vazia e achar que o documento está vazio (na verdade é só-imagem).
- Copiar dado do nome do arquivo ou do contexto da conversa para dentro do documento.
