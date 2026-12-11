---
name: "esboco-sermao-ipb"
description: "Monta esboço de sermão expositivo ou temático com estudo para o pregador (contexto bíblico, análise do texto, doutrina, CFW, catecismos, documentos IPB, ilustrações com aplicação, apontamento para Cristo, referências cruzadas e versículo-chave) e gera PDF A4 verde e clean no visual IPB da 1ª Igreja Presbiteriana da Penha. Use sempre que pedirem esboço de sermão, pregação, mensagem ou estudo para pregar."
---

# Esboço de sermão + estudo do pregador (IPB, verde e clean)

Esta skill entrega **um PDF A4** com duas partes:

1. **Estudo preparatório para o sermão**: o material para estudar e se preparar (contexto, texto, doutrina, confissão, catecismos, IPB, referências cruzadas, erros a evitar, leitura para aprofundar).
2. **Esboço**: o sermão pronto para levar (introdução, pontos, ilustrações, Cristo no centro, aplicação, conclusão e oração), começando em página nova para poder ser impresso à parte.

A capa traz o texto base, o formato, a proposição, o versículo-chave e o mapa do sermão.

## Passo 1. Perguntar antes (uma mensagem só)

Antes de montar, pergunte as duas coisas juntas, a não ser que já tenham sido respondidas:

1. **Expositivo ou temático?**
   - Expositivo: os pontos saem da ordem e da estrutura de uma passagem.
   - Temático: os pontos saem de um tema, e cada ponto se apoia num texto próprio; a passagem principal serve de âncora.
2. **Você escolhe o tema e a passagem, ou eu sugiro?**

Se a pessoa pedir sugestão (ou disser "você escolhe"), escolha e já monte. Diga em uma linha qual escolheu e por quê. Não pergunte mais nada: ocasião, público e tempo usam o padrão (culto dominical, igreja toda, 35 a 40 minutos), a não ser que ela informe.

## Passo 2. Doutrina e estilo

Carregue e siga a skill **conteudo-cristao-reformado** (norma Westminster/IPB, método "ligar os pontos", linguagem simples, Bíblia ARA, erros a evitar, mapa da biblioteca). Esta skill não repete aquelas regras; só acrescenta o formato do esboço.

## Passo 3. Conferir as fontes (regra de ouro)

Nunca invente citação, número de pergunta, capítulo, seção, artigo ou página.

- **Bíblia (ARA)**: copie o texto exato de uma fonte da ARA antes de citar. A citação longa vai em caixa de citação com a referência.
- **CFW, CM e BC**: confira o texto e o número na biblioteca do projeto ou em fonte confiável. Ordem de preferência:
  1. arquivos do projeto e anexos;
  2. publicações oficiais da IPB (Catecismo Maior em PDF no site da IPB; Manual Presbiteriano, que traz a Constituição e os Símbolos);
  3. sites de igrejas da IPB e acervos reformados conhecidos (ex.: Monergismo), conferindo com uma segunda fonte quando houver diferença de tradução.
- **Documentos da IPB** (CI/IPB, CD, Princípios de Liturgia, resoluções do SC/CE): só cite o que leu. Se não achar documento específico sobre o tema, escreva isso com honestidade ("não localizei resolução específica…") e, se couber, mostre o vínculo geral (CI/IPB art. 1º: a IPB adota a CFW e os Catecismos como sistema expositivo de doutrina).
- O que não der para conferir: não cite o texto. No máximo indique a obra nas "Referências para aprofundamento do tema".
- O **Anexo C** lista referências já conferidas e onde. O texto completo delas fica em `references/citacoes-conferidas.md`, quando a pasta existir. Mesmo assim, copie o trecho da fonte antes de citar.
- Liste no fim do PDF ("Fontes conferidas") as fontes usadas, pelo nome, sem links.

## Passo 4. Estrutura obrigatória

### Capa (página 1)
- Igreja, formato, data e pregador (se houver). O campo `serie` só leva o nome de uma série real de sermões; nunca cite a skill nem o Claude no PDF.
- Título e subtítulo.
- Texto base, formato, tema.
- **Proposição**: uma frase que resume o sermão inteiro.
- **Versículo-chave**: tirado da própria passagem (no temático, do texto âncora), texto ARA exato.
- **Mapa do sermão**: introdução, cada ponto em uma linha, Cristo no centro, aplicação e conclusão.

### Parte 1. Estudo preparatório para o sermão
Título da parte no PDF: exatamente **"Estudo preparatório para o sermão"**.
1. **O texto** (ARA completo) e, no expositivo, a estrutura em blocos de versículos.
2. **Contexto bíblico**: autor, data (marcar como estimativa quando for), destinatários, ocasião; contexto literário (o que vem antes e depois); lugar na história da redenção (criação, queda, redenção, consumação).
3. **Análise do texto**
   - Expositivo: palavras e expressões-chave versículo a versículo, com o sentido em palavras simples e notas de tradução quando ajudarem.
   - Temático: **o tema na Bíblia toda** (Lei e Profetas, Evangelhos, Epístolas, consumação) e a análise breve das palavras-chave do texto âncora, no mesmo formato.
   - **Cada palavra-chave traz, nesta ordem:** (1) o versículo e a palavra em português (ARA, em itálico); (2) a palavra no original, marcada com `<orig>...</orig>`, na forma em que aparece no versículo; (3) a transliteração; (4) a pronúncia aproximada com "pron." e a sílaba forte em MAIÚSCULAS; (5) o idioma (grego, hebraico ou aramaico).
   - Formato do termo no JSON (bloco `definicoes`, `largura_termo` de 46 a 50):
     `"v. 1 <i>justificados</i><br/><orig>Δικαιωθέντες</orig><br/>dikaiōthentes<br/>pron. di-kai-o-THÊN-tes · grego"`
   - **Ao lado da palavra, na coluna da direita:** primeiro o sentido no texto, em palavras simples; depois, numa linha nova, o complemento `<b>Na Bíblia:</b>`, resumido em 3 ou 4 frases:
     1. como a palavra é usada na Bíblia (1 frase);
     2. um exemplo importante de **outro texto**, com o versículo **exato da ARA** entre aspas e a referência, dizendo que a palavra traduzida ali é a mesma, escrita com `<orig>...</orig>` na forma daquele versículo;
     3. a beleza teológica da palavra (1 frase, começando por "Há uma beleza aqui:").
   - Antes de usar o exemplo, **confira duas coisas**: o texto ARA do versículo (Bíblia Online ou bible.com, versão ARA) e, num texto grego/hebraico ou concordância (Bible Hub, SBLGNT), que a mesma palavra está mesmo naquele versículo. Se não conseguir conferir, troque o exemplo; nunca escreva de memória. Anote os versículos no Anexo C.
   - Formato da definição no JSON:
     `"Declarados justos por Deus, como num tribunal. ...<br/><b>Na Bíblia:</b> Jesus usa o mesmo verbo na parábola do fariseu e do publicano. Exemplo: \"Digo-vos que este desceu justificado para sua casa, e não aquele\" (Lc 18:14); ali \"justificado\" é <orig>δεδικαιωμένος</orig>, o mesmo verbo. Há uma beleza aqui: quem saiu justificado foi o publicano que só pediu misericórdia, não o fariseu que listou as próprias obras."`
   - **Copie a grafia original de texto ou léxico confiável** (NT: SBL Greek New Testament ou NA; AT: texto massorético/BHS), com acentos e espíritos. Nunca escreva o original de memória. Se não conseguir conferir, deixe só a transliteração e diga isso.
   - Antes da lista, um parágrafo curto explicando a ordem e outro (estilo `pequeno`) explicando como ler a pronúncia: pronúncia de seminário (erasmiana) adaptada ao português; "kh" como o "rr" carioca; "th" como em "think"; "gue" como em "guerra".
   - Hebraico e aramaico: o gerador escreve da esquerda para a direita, então inverte as letras e tira os sinais de vogal; por isso a transliteração e a pronúncia são obrigatórias.
4. **Doutrina**: as verdades que o texto ensina, em linguagem simples, com Lei e Evangelho distinguidos; e **erros a evitar** (com a correção bíblica de cada um).
5. **Referências confessionais**: CFW (capítulo e seção), Catecismo Maior e Breve Catecismo (número da pergunta), cada um com trecho curto conferido e a **ligação com o texto** em uma frase.
6. **Documentos da IPB**: quando houver; senão, a frase honesta do Passo 3.
7. **Referências cruzadas**: tabela "versículo do texto → passagens → como se ligam", com uma linha própria para o versículo-chave.
8. **Para orar e se preparar**: 3 a 5 perguntas para o pregador aplicar o texto a si mesmo antes de pregar, **cada uma com sugestão de resposta** de 2 a 4 frases, ligada a um versículo do texto e terminando em algo concreto (oração, atitude, nome de alguém). Formato de cada item da lista:
   `"<b>Pergunta?</b><br/><i>Sugestão de resposta:</i> ..."`
9. **Referências para aprofundamento do tema** (título exato da seção): obras e capítulos escolhidos pelo mapa da biblioteca (conteudo-cristao-reformado). No PDF, apresente-as só como referências para aprofundar o tema: nunca diga de quem é a biblioteca nem que os livros vêm dela, e não escreva "conferir na edição" em cada item. Abra a seção com: "Obras de referência para quem quiser aprofundar o tema. A numeração dos capítulos pode variar conforme a edição."

### Parte 2. Esboço (página nova)
Título da parte no PDF: exatamente **"Esboço"**.
1. **Leitura** (referência) e **introdução**: uma necessidade real que o texto responde, com ilustração curta.
2. **Pontos** (3 é o ideal), cada um com:
   - título em forma de frase e os versículos;
   - explicação do texto;
   - apoio em outros textos;
   - **ilustração** com **ponte para o dia a dia** (ver Passo 5);
   - aplicação curta;
   - **transição** que liga ao ponto seguinte.
   - Expositivo: os pontos seguem a ordem do texto. Temático: cada ponto tem seu texto base.
3. **Cristo no centro**: como o texto aponta para a pessoa e a obra de Jesus (caixa verde-escura).
4. **Aplicação**: o que crer, o que abandonar, o que praticar, ligado aos meios de graça (Palavra, sacramentos, oração) e à igreja local; quando couber, em vozes diferentes (crente cansado, quem ainda não crê, liderança).
5. **Conclusão e chamado** ao arrependimento e à fé.
6. **Oração final** (sugestão curta).

## Passo 5. Ilustrações (histórias para prender a atenção)

- Cada ponto e a introdução levam uma ilustração curta, do cotidiano brasileiro, com **"Ponte para o dia a dia"**.
- Ilustração criada pelo Claude vai sempre numa caixa com o título **"Histórias a narrar"** (o ✦ marca que é hipotética), com personagens fictícios. A nota "como_usar" da capa diz que as Histórias a narrar são hipotéticas. Nunca apresente história inventada como fato.
- História real (biografia, fato histórico) só se for conferida em fonte confiável na hora, com a fonte indicada. Na dúvida, use a criada.
- A ilustração serve ao texto e não pode distorcer a doutrina (cuidado com Trindade, pessoa de Cristo e graça). Sem números inventados.

## Passo 6. Gerar o PDF

O gerador é o script Python do **Anexo A** (no fim deste arquivo). Ele usa só Python 3 + reportlab e PIL do sistema (sem pip) e fontes Carlito/Caladea, Liberation ou DejaVu, a que existir. O logo da sarça verde fica em /mnt/project-files/sermoes/skill-esboco-sermao/assets/sarca-verde.png; sem ele, o PDF sai sem logo.

**Antes de gerar**: se `scripts/gerar_esboco.py` não existir ao lado desta skill, grave o bloco de código do Anexo A num arquivo `gerar_esboco.py` (na pasta de trabalho) e use esse caminho.

1. Escreva o conteúdo em JSON seguindo o esqueleto do **Anexo B** (exemplo completo: `/mnt/project-files/sermoes/2026-11-27-romanos-5-1-11-paz-com-deus.json`, quando existir).
2. Rode:
   ```bash
   python3 gerar_esboco.py conteudo.json saida.pdf
   ```
3. Confira o visual: `pdftoppm -r 60 -png saida.pdf pagina` e olhe as páginas (quebras feias, caixa cortada, texto estourado).
4. Salve em `/mnt/project-files/sermoes/` com nome `AAAA-MM-DD-livro-cap-vers-slug.pdf` e guarde o `.json` ao lado, para poder ajustar depois.

### Blocos aceitos no JSON
| tipo | campos | uso |
|---|---|---|
| `p` | texto | parágrafo |
| `subtitulo` | texto | subtítulo dentro da seção |
| `rotulo` | texto | rótulo pequeno em maiúsculas |
| `lista` | itens, numerada | lista |
| `definicoes` | itens [[termo, definição]], largura_termo (mm) | palavras-chave, glossário |
| `tabela` | cabecalho, linhas, larguras (proporções) | estrutura, referências cruzadas |
| `citacao` | texto, fonte | Bíblia ou trecho longo |
| `confessional` | ref, pergunta, texto, ligacao, fonte | CFW, CM, BC, IPB |
| `caixa` | estilo (destaque, cristo, ilustracao, alerta, aplicacao, neutra), titulo, texto ou itens, aplicacao, nota | caixas |
| `ponto` | numero, titulo, versos, blocos, transicao | ponto do sermão |
| `qr` | url, texto, rotulo_link, tamanho (mm, padrão 22), link (true/false) | QR code para uma página, como a do áudio das palavras |
| `quebra`, `espaco` | altura | paginação |

Campos de topo: igreja, linha_igreja, formato, formato_nota, data, pregador, serie, titulo, subtitulo, tema, ocasiao, texto_base {ref, versao}, proposicao, versiculo_chave {ref, texto}, mapa [[marca, texto]], como_usar, partes [{rotulo, titulo, intro, secoes [{numero, titulo, blocos}]}], fontes [..].

Texto aceita `<b>`, `<i>`, `<u>`, `<br/>` e `<orig>...</orig>` (palavra no original grego, hebraico ou aramaico, em destaque verde com fonte que tem os acentos gregos). Não use `&` solto (escreva "e").

## Passo 6A. Áudio das palavras (item 3), opcional

Faça quando a pessoa pedir áudio das palavras-chave (ou ofereça em uma linha ao entregar). A maioria dos leitores de PDF no celular não toca áudio, por isso o áudio fica numa página e o PDF leva um QR code para ela.

1. **Como funciona:** a página não leva arquivos de áudio. Quem fala é a voz em português (pt-BR) do próprio aparelho, pela fala do navegador (Web Speech API). Celulares e o Chrome trazem vozes neurais, que soam naturais. A página escolhe a melhor voz pt-BR (nomes com Natural, Neural, Premium, Enhanced ou Google primeiro) e avisa se o aparelho não tiver nenhuma. Não use voz grega ou hebraica: elas leem com a pronúncia moderna, e o estudo segue a de seminário.
2. **A pronúncia falada** é a mesma escrita no PDF (erasmiana), reescrita para a voz brasileira chegar perto: "th" vira "t", "kh" vira "rr", "y" vira "i", "s" entre vogais vira "ss", o "h" inicial cai e a sílaba forte leva acento ("di-kai-o-THÊN-tes" vira "dikaiotêntes"). O script imprime a forma falada de cada palavra: confira se nenhuma ficou estranha e, se ficar, ajuste a pronúncia escrita no JSON.
3. **Gerar a página:** rode o script do **Anexo D** (`gerar_audio.py`). Só precisa de Python 3:
   ```bash
   python3 gerar_audio.py conteudo.json palavras.html --titulo "Palavras de Romanos 5"
   ```
   Cada cartão mostra o original, a transliteração, a pronúncia escrita e o sentido. O botão **Ouvir** diz a pronúncia devagar, depois no ritmo normal, e "Significa:" com a palavra da ARA e o sentido (as 2 primeiras frases da coluna da direita, sem o "Na Bíblia"). O botão **Só a pronúncia** repete só a palavra, devagar e no ritmo normal.
4. **Publicar:** publique `palavras.html` como página (Artifact) com o título "Palavras de Livro Capítulo". Para mudar depois, publique de novo pelo mesmo caminho, para o link (e o QR) não mudar.
5. **QR no PDF:** no JSON, no item 3, logo depois do parágrafo de abertura, ponha o bloco:
   `{"tipo": "qr", "url": "<link da página>", "rotulo_link": "Palavras de Romanos 5", "texto": "<b>Ouça as palavras.</b> Aponte a câmera do celular para o código: cada palavra tem um áudio com a pronúncia (devagar e no ritmo normal) e o sentido."}`
   Gere o PDF de novo e confira o QR (se houver `zbarimg`, ele lê o código da página renderizada).
6. **Avisos ao entregar:** a qualidade da voz depende do aparelho; como o português não tem alguns sons do grego, "th" soa como "t" e "kh" como "rr". A página é privada: o QR só abre para quem tem acesso, conectado à conta do Claude.

## Passo 7. Checklist antes de entregar

- [ ] Perguntou formato e escolha (ou a pessoa já tinha dito); se sugeriu, disse qual escolheu.
- [ ] Todas as seções obrigatórias estão no PDF: contexto, doutrina, CFW, catecismo, IPB (ou a frase honesta), ilustrações com aplicação, Cristo no centro, referências cruzadas, versículo-chave.
- [ ] Cada citação de Bíblia, CFW, CM, BC e IPB foi conferida e está listada em "Fontes conferidas".
- [ ] Palavras-chave com original (`<orig>`), transliteração, pronúncia com sílaba forte e idioma; grafia original copiada de fonte.
- [ ] Cada palavra-chave com o "Na Bíblia" (uso, exemplo de outro texto com ARA exata e a mesma palavra no original, beleza teológica), em 3 ou 4 frases; versículo ARA e palavra original do exemplo conferidos.
- [ ] Perguntas de preparo com sugestão de resposta.
- [ ] Ilustrações criadas com o título "Histórias a narrar" e ✦; nenhuma inventada apresentada como fato; nenhuma menção à skill ou ao Claude no PDF.
- [ ] Se pediram áudio: forma falada de cada palavra conferida, página publicada, QR no item 3 lido e aviso sobre a voz do aparelho dado.
- [ ] Item 9 com o título "Referências para aprofundamento do tema", sem dizer de quem é a biblioteca.
- [ ] Checklist final da conteudo-cristao-reformado cumprido.
- [ ] Visual conferido página a página; PDF e JSON salvos em /mnt/project-files/sermoes/.

## Anexo B. Esqueleto do JSON

```json
{
  "igreja": "1ª Igreja Presbiteriana da Penha",
  "linha_igreja": "Igreja Presbiteriana do Brasil",
  "formato": "expositivo",
  "formato_nota": "os pontos seguem a ordem do texto",
  "data": "", "pregador": "", "serie": "",
  "titulo": "Paz com Deus",
  "subtitulo": "Uma linha que resume o sermão",
  "tema": "...", "ocasiao": "Culto dominical, igreja toda (35 a 40 minutos)",
  "texto_base": {"ref": "Romanos 5:1-11", "versao": "ARA"},
  "proposicao": "Uma frase que resume o sermão inteiro.",
  "versiculo_chave": {"ref": "Romanos 5:8", "texto": "texto ARA exato"},
  "mapa": [["Intr.", "..."], ["I", "..."], ["II", "..."], ["III", "..."], ["Cristo", "..."], ["Apl.", "..."], ["Concl.", "..."]],
  "como_usar": "Como usar: Parte 1 para estudar; Parte 2 em página nova para o púlpito; ✦ Histórias a narrar = hipotéticas.",
  "partes": [
    {"rotulo": "Parte 1", "titulo": "Estudo preparatório para o sermão",
     "intro": "Material para estudar antes de pregar.",
     "secoes": [
       {"numero": "1", "titulo": "O texto", "blocos": [
         {"tipo": "citacao", "texto": "<font size=\"8\" color=\"#3E8E63\"><b>1</b></font> ...", "fonte": "Romanos 5:1-11 (ARA)"},
         {"tipo": "subtitulo", "texto": "Estrutura do texto"},
         {"tipo": "tabela", "cabecalho": ["Versículos", "Movimento", "Ideia central"], "larguras": [1.1, 2, 4.4], "linhas": [["v. 1-2", "...", "..."]]}]},
       {"numero": "2", "titulo": "Contexto bíblico", "blocos": [
         {"tipo": "definicoes", "largura_termo": 34, "itens": [["Autor", "..."], ["Data e local", "Estimativa: ..."]]}]},
       {"numero": "3", "titulo": "Análise do texto: palavras-chave", "blocos": [
         {"tipo": "p", "texto": "Como ler a lista: ..."},
         {"tipo": "p", "estilo": "pequeno", "texto": "Como ler a pronúncia: ..."},
         {"tipo": "definicoes", "largura_termo": 48, "itens": [["v. 1 <i>justificados</i><br/><orig>Δικαιωθέντες</orig><br/>dikaiōthentes<br/>pron. di-kai-o-THÊN-tes · grego", "Sentido no texto... <br/><b>Na Bíblia:</b> Como é usada. Exemplo: \"versículo ARA exato\" (Lc 18:14); ali \"justificado\" é <orig>δεδικαιωμένος</orig>, o mesmo verbo. Há uma beleza aqui: ..."]]}]},
       {"numero": "4", "titulo": "Doutrina: o que o texto ensina", "blocos": [
         {"tipo": "lista", "numerada": true, "itens": ["<b>...</b> ..."]},
         {"tipo": "caixa", "estilo": "alerta", "titulo": "Erros a evitar", "itens": ["<b>Erro</b>: ... Corrige: ..."]}]},
       {"numero": "5", "titulo": "Referências confessionais", "blocos": [
         {"tipo": "confessional", "ref": "Breve Catecismo, pergunta 33", "pergunta": "Que é justificação?", "texto": "trecho conferido", "ligacao": "uma frase"}]},
       {"numero": "6", "titulo": "Documentos da IPB", "blocos": [{"tipo": "p", "texto": "..."}]},
       {"numero": "7", "titulo": "Referências cruzadas", "blocos": [
         {"tipo": "tabela", "cabecalho": ["No texto", "Passagens", "Como se ligam"], "larguras": [1.6, 2.2, 4.2], "linhas": [["<b>v. 8 (versículo-chave)</b>", "...", "..."]]}]},
       {"numero": "8", "titulo": "Para orar e se preparar", "blocos": [{"tipo": "lista", "numerada": true, "itens": ["<b>Pergunta?</b><br/><i>Sugestão de resposta:</i> ..."]}]},
       {"numero": "9", "titulo": "Referências para aprofundamento do tema", "blocos": [{"tipo": "p", "texto": "Obras de referência para quem quiser aprofundar o tema. ..."}, {"tipo": "lista", "itens": ["Autor, <i>Obra</i>, cap. ..."]}]}
     ]},
    {"rotulo": "Parte 2", "titulo": "Esboço",
     "intro": "Leitura: ... Proposição: ...",
     "secoes": [
       {"titulo": "Introdução", "blocos": [
         {"tipo": "caixa", "estilo": "ilustracao", "titulo": "Histórias a narrar", "texto": "...", "aplicacao": "..."}]},
       {"titulo": "Pontos", "blocos": [
         {"tipo": "ponto", "numero": "I", "titulo": "Frase do ponto", "versos": "v. 1-2", "blocos": [
           {"tipo": "p", "texto": "<b>Explicação.</b> ..."},
           {"tipo": "p", "texto": "<b>Apoio.</b> ..."},
           {"tipo": "caixa", "estilo": "ilustracao", "titulo": "Histórias a narrar", "texto": "...", "aplicacao": "...", "nota": "opcional"},
           {"tipo": "caixa", "estilo": "aplicacao", "texto": "..."}], "transicao": "..."},
         {"tipo": "caixa", "estilo": "cristo", "texto": ["parágrafo 1", "parágrafo 2"]}]},
       {"titulo": "Aplicação", "blocos": [
         {"tipo": "tabela", "cabecalho": ["Crer", "Abandonar", "Praticar"], "larguras": [1, 1, 1], "linhas": [["...", "...", "..."]]},
         {"tipo": "caixa", "estilo": "neutra", "titulo": "Em três vozes", "itens": ["<b>Ao crente cansado:</b> ..."]}]},
       {"titulo": "Conclusão e chamado", "blocos": [{"tipo": "p", "texto": "..."}]},
       {"titulo": "Oração final (sugestão)", "blocos": [{"tipo": "citacao", "texto": "..."}]}
     ]}
  ],
  "fontes": ["Bíblia: ... (ARA)", "Catecismo Maior: PDF oficial da IPB", "..."]
}
```

## Anexo C. Referências já conferidas (27/11/2026)

| Referência | Assunto | Onde foi conferido |
|---|---|---|
| BC 33, 34, 35, 36 | justificação, adoção, santificação, bênçãos | site da Igreja Presbiteriana de Camboatá (IPB) |
| CM 70, 71, 74, 83 | justificação, livre graça, adoção, primícias da glória | PDF oficial do Catecismo Maior, site da IPB |
| CFW VIII.5 | satisfação de Cristo e reconciliação | PDF da CFW (Seminário Simonton) + Monergismo |
| CFW XI.1 (início), XI.2, XI.3, XI.5 | justificação | idem |
| CFW XX.1 | liberdade cristã, livre acesso a Deus | idem |
| CI/IPB art. 1º | IPB adota a CFW e os Catecismos | Manual Presbiteriano 2025, site da IPB |
| Rm 5:1-11 | texto ARA | Bíblia Online, versão ARA |
| Rm 5:1-11 | texto grego (palavras-chave) | SBL Greek New Testament (The Koine Bible e Biblia.com) |
| Lc 18:14; Jo 14:27; Jo 16:33; At 2:17; Rm 3:5; Rm 5:17; 2Co 5:18, 20; 2Co 8:2; Gl 6:9, 14; Ef 1:7; Ef 2:18; Hb 12:1; 1Pe 2:6 | exemplos do "Na Bíblia" (ARA e a palavra grega no versículo) | ARA: Bíblia Online, bible.com e Biblia.com; grego: Bible Hub (texto grego por versículo) |

Não confirmado: o número da pergunta do CM sobre "a certeza da graça e salvação, não sendo da essência da fé" (não citar o número). CFW XVII e XVIII ainda não conferidas. Nenhuma resolução da IPB específica sobre justificação/Romanos 5 foi localizada.

## Anexo A. Gerador do PDF (gerar_esboco.py)

Grave exatamente este código em `gerar_esboco.py` quando o arquivo não existir.

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gerador do esboço de sermão + estudo do pregador (IPB, verde). Uso: python3 gerar_esboco.py conteudo.json saida.pdf [--logo arq.png]"""
import json
import os
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, KeepTogether, PageBreak, Image, Flowable, CondPageBreak, Indenter,
)

VERDE = colors.HexColor("#0B6B3A")        # verde IPB (títulos, filetes)
VERDE_ESCURO = colors.HexColor("#08492A")
VERDE_MEDIO = colors.HexColor("#3E8E63")
VERDE_CLARO = colors.HexColor("#E9F3ED")  # fundo de caixas
VERDE_BRUMA = colors.HexColor("#F5F9F6")
DOURADO = colors.HexColor("#B08A2E")      # só no marcador ✦ de ilustração
TEXTO = colors.HexColor("#1F2A24")
CINZA = colors.HexColor("#66756C")
LINHA = colors.HexColor("#CFE0D5")

AQUI = os.path.dirname(os.path.abspath(__file__))

def _registrar(nome, caminhos):
    for c in caminhos:
        if os.path.exists(c):
            try:
                pdfmetrics.registerFont(TTFont(nome, c))
                return True
            except Exception:
                pass
    return False


def configurar_fontes():
    base = "/usr/share/fonts/truetype/"
    familias = {
        "sans": [
            ("crosextra/Carlito-Regular.ttf", "crosextra/Carlito-Bold.ttf",
             "crosextra/Carlito-Italic.ttf", "crosextra/Carlito-BoldItalic.ttf"),
            ("liberation/LiberationSans-Regular.ttf", "liberation/LiberationSans-Bold.ttf",
             "liberation/LiberationSans-Italic.ttf", "liberation/LiberationSans-BoldItalic.ttf"),
            ("dejavu/DejaVuSans.ttf", "dejavu/DejaVuSans-Bold.ttf",
             "dejavu/DejaVuSans-Oblique.ttf", "dejavu/DejaVuSans-BoldOblique.ttf"),
        ],
        "serif": [
            ("crosextra/Caladea-Regular.ttf", "crosextra/Caladea-Bold.ttf",
             "crosextra/Caladea-Italic.ttf", "crosextra/Caladea-BoldItalic.ttf"),
            ("liberation/LiberationSerif-Regular.ttf", "liberation/LiberationSerif-Bold.ttf",
             "liberation/LiberationSerif-Italic.ttf", "liberation/LiberationSerif-BoldItalic.ttf"),
            ("dejavu/DejaVuSerif.ttf", "dejavu/DejaVuSerif-Bold.ttf",
             "dejavu/DejaVuSerif-Italic.ttf", "dejavu/DejaVuSerif-BoldItalic.ttf"),
        ],
    }
    escolhidas = {}
    for fam, opcoes in familias.items():
        ok = False
        for reg, bold, it, bit in opcoes:
            n = "E" + fam.capitalize()
            if _registrar(n, [base + reg]) and _registrar(n + "-B", [base + bold]):
                tem_it = _registrar(n + "-I", [base + it])
                tem_bi = _registrar(n + "-BI", [base + bit])
                pdfmetrics.registerFontFamily(
                    n, normal=n, bold=n + "-B",
                    italic=n + "-I" if tem_it else n,
                    boldItalic=n + "-BI" if tem_bi else n + "-B")
                escolhidas[fam] = n
                ok = True
                break
        if not ok:
            escolhidas[fam] = "Helvetica" if fam == "sans" else "Times-Roman"
    simbolo = "ESimbolo" if _registrar("ESimbolo", [base + "dejavu/DejaVuSans.ttf"]) else None
    return escolhidas["sans"], escolhidas["serif"], simbolo


SANS, SERIF, SIMB = configurar_fontes()


def sb(fonte):
    return fonte + "-B" if fonte.startswith("E") else (
        "Helvetica-Bold" if fonte == "Helvetica" else "Times-Bold")


def it(fonte):
    return fonte + "-I" if fonte.startswith("E") else (
        "Helvetica-Oblique" if fonte == "Helvetica" else "Times-Italic")


def estrela():
    return '<font name="%s" color="#B08A2E">✦</font>' % SIMB if SIMB else '<font color="#B08A2E">*</font>'


S = {
    "corpo": ParagraphStyle("corpo", fontName=SANS, fontSize=10.5, leading=14.6,
                            textColor=TEXTO, alignment=TA_JUSTIFY, spaceAfter=5),
    "corpo_esq": ParagraphStyle("corpo_esq", fontName=SANS, fontSize=10.5, leading=14.6,
                                textColor=TEXTO, alignment=TA_LEFT, spaceAfter=4),
    "pequeno": ParagraphStyle("pequeno", fontName=SANS, fontSize=8.8, leading=11.5,
                              textColor=CINZA),
    "titulo": ParagraphStyle("titulo", fontName=sb(SERIF), fontSize=25, leading=29,
                             textColor=VERDE_ESCURO, spaceAfter=3),
    "subtitulo": ParagraphStyle("subtitulo", fontName=it(SERIF), fontSize=13, leading=17,
                                textColor=VERDE_MEDIO, spaceAfter=8),
    "parte": ParagraphStyle("parte", fontName=sb(SANS), fontSize=9, leading=11,
                            textColor=VERDE_MEDIO, spaceAfter=2),
    "parte_titulo": ParagraphStyle("parte_titulo", fontName=sb(SERIF), fontSize=19, leading=23,
                                   textColor=VERDE_ESCURO, spaceAfter=4),
    "h1": ParagraphStyle("h1", fontName=sb(SANS), fontSize=13.5, leading=17,
                         textColor=VERDE, spaceBefore=10, spaceAfter=5),
    "h2": ParagraphStyle("h2", fontName=sb(SANS), fontSize=11, leading=14,
                         textColor=VERDE_ESCURO, spaceBefore=6, spaceAfter=3),
    "rotulo": ParagraphStyle("rotulo", fontName=sb(SANS), fontSize=8.2, leading=10,
                             textColor=VERDE_MEDIO, spaceAfter=2),
    "biblia": ParagraphStyle("biblia", fontName=it(SERIF), fontSize=11.2, leading=15.6,
                             textColor=TEXTO, alignment=TA_JUSTIFY),
    "biblia_ref": ParagraphStyle("biblia_ref", fontName=sb(SANS), fontSize=9, leading=11,
                                 textColor=VERDE, alignment=TA_LEFT, spaceBefore=3),
    "proposicao": ParagraphStyle("proposicao", fontName=sb(SERIF), fontSize=13.2, leading=17.5,
                                 textColor=VERDE_ESCURO, alignment=TA_LEFT),
    "celula": ParagraphStyle("celula", fontName=SANS, fontSize=9.4, leading=12.2, textColor=TEXTO),
    "celula_b": ParagraphStyle("celula_b", fontName=sb(SANS), fontSize=9.4, leading=12.2,
                               textColor=VERDE_ESCURO),
    "cab": ParagraphStyle("cab", fontName=sb(SANS), fontSize=9, leading=11.5, textColor=colors.white),
    "ponto_num": ParagraphStyle("ponto_num", fontName=sb(SERIF), fontSize=22, leading=24,
                                textColor=VERDE, alignment=TA_CENTER),
    "ponto_tit": ParagraphStyle("ponto_tit", fontName=sb(SANS), fontSize=12.5, leading=15.5,
                                textColor=VERDE_ESCURO),
    "mapa": ParagraphStyle("mapa", fontName=SANS, fontSize=10.3, leading=14, textColor=TEXTO),
}

LARGURA, ALTURA = A4
MARG_E = MARG_D = 19 * mm
MARG_S = 22 * mm
MARG_I = 18 * mm
UTIL = LARGURA - MARG_E - MARG_D


class Filete(Flowable):
    def __init__(self, largura=UTIL, cor=VERDE, espessura=0.8, antes=2, depois=6):
        super().__init__()
        self.largura, self.cor, self.esp = largura, cor, espessura
        self.antes, self.depois = antes, depois

    def wrap(self, *a):
        return self.largura, self.antes + self.depois + self.esp

    def draw(self):
        c = self.canv
        c.setStrokeColor(self.cor)
        c.setLineWidth(self.esp)
        c.line(0, self.depois, self.largura, self.depois)


ORIG = "EOriginal" if _registrar("EOriginal", ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                                               "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]) else sb(SANS)


def _orig(m):
    t = m.group(1)
    if any(0x0590 <= ord(ch) <= 0x05FF for ch in t):
        t = "".join(ch for ch in t if not (0x0591 <= ord(ch) <= 0x05C7))[::-1]
    return '<font name="%s" size="11.5" color="#0B6B3A">%s</font>' % (ORIG, t)


def P(texto, estilo="corpo"):
    if "✦" in texto and "✦</font>" not in texto:
        texto = texto.replace("✦", estrela())
    if "<orig>" in texto:
        import re as _re
        texto = _re.sub(r"<orig>(.*?)</orig>", _orig, texto, flags=_re.S)
    return Paragraph(texto, S[estilo] if isinstance(estilo, str) else estilo)


def caixa(conteudo, fundo=VERDE_CLARO, borda_esq=VERDE, largura=UTIL, pad=9, borda_toda=None):
    if not isinstance(conteudo, list):
        conteudo = [conteudo]
    t = Table([[conteudo]], colWidths=[largura])
    estilo = [
        ("BACKGROUND", (0, 0), (-1, -1), fundo),
        ("LEFTPADDING", (0, 0), (-1, -1), pad + 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
    ]
    if borda_esq is not None:
        estilo.append(("LINEBEFORE", (0, 0), (0, -1), 3, borda_esq))
    if borda_toda is not None:
        estilo.append(("BOX", (0, 0), (-1, -1), 0.6, borda_toda))
    t.setStyle(TableStyle(estilo))
    return t


ESTILOS_CAIXA = {
    "destaque": (VERDE_CLARO, VERDE, None),
    "cristo": (VERDE_ESCURO, None, "APONTAMENTO PARA CRISTO"),
    "ilustracao": (colors.HexColor("#FBF8EF"), DOURADO, "ILUSTRAÇÃO"),
    "alerta": (colors.white, VERDE_MEDIO, "CUIDADO"),
    "aplicacao": (VERDE_BRUMA, VERDE_MEDIO, "APLICAÇÃO"),
    "neutra": (VERDE_BRUMA, None, None),
}


def blocos(lista, largura=UTIL):
    saida = []
    for b in lista or []:
        saida.extend(bloco(b, largura))
    return saida


def bloco(b, largura=UTIL):
    tipo = b.get("tipo", "p")
    if tipo == "p":
        return [P(b["texto"], b.get("estilo", "corpo"))]
    if tipo == "subtitulo":
        return [P(b["texto"], "h2")]
    if tipo == "rotulo":
        return [P(b["texto"].upper(), "rotulo")]
    if tipo == "lista":
        itens = []
        num = b.get("numerada", False)
        for i, item in enumerate(b["itens"], 1):
            marca = "%d." % i if num else '<font color="#0B6B3A">•</font>'
            itens.append([P(marca, "corpo_esq"), P(item, "corpo_esq")])
        t = Table(itens, colWidths=[7 * mm, largura - 7 * mm])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
            ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        return [t, Spacer(1, 3)]
    if tipo == "definicoes":
        linhas = [[P("<b>%s</b>" % k, "celula_b"), P(v, "celula")] for k, v in b["itens"]]
        lk = b.get("largura_termo", 38) * mm
        t = Table(linhas, colWidths=[lk, largura - lk])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINHA),
            ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        return [t, Spacer(1, 5)]
    if tipo == "tabela":
        cab = [P(c, "cab") for c in b["cabecalho"]]
        linhas = [cab] + [[P(str(c), "celula") for c in l] for l in b["linhas"]]
        props = b.get("larguras") or [1] * len(cab)
        tot = float(sum(props))
        larg = [largura * p / tot for p in props]
        t = Table(linhas, colWidths=larg, repeatRows=1)
        estilo = [
            ("BACKGROUND", (0, 0), (-1, 0), VERDE),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 1), (-1, -1), 0.4, LINHA),
            ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]
        for i in range(1, len(linhas)):
            if i % 2 == 0:
                estilo.append(("BACKGROUND", (0, i), (-1, i), VERDE_BRUMA))
        t.setStyle(TableStyle(estilo))
        return [t, Spacer(1, 7)]
    if tipo == "citacao":
        dentro = [P(b["texto"], "biblia")]
        if b.get("fonte"):
            dentro.append(P(b["fonte"], "biblia_ref"))
        return [caixa(dentro, fundo=VERDE_BRUMA, borda_esq=VERDE_MEDIO, largura=largura), Spacer(1, 7)]
    if tipo == "confessional":
        dentro = [P('<b>%s</b>' % b["ref"], ParagraphStyle(
            "cf", parent=S["corpo_esq"], textColor=VERDE_ESCURO, fontName=sb(SANS)))]
        if b.get("pergunta"):
            dentro.append(P("<i>%s</i>" % b["pergunta"], "corpo_esq"))
        if b.get("texto"):
            dentro.append(P("“%s”" % b["texto"], "biblia"))
        if b.get("ligacao"):
            dentro.append(Spacer(1, 3))
            dentro.append(P("<b>Ligação com o texto:</b> " + b["ligacao"], "corpo_esq"))
        if b.get("fonte"):
            dentro.append(P(b["fonte"], "pequeno"))
        return [KeepTogether([caixa(dentro, fundo=colors.white, borda_esq=VERDE, largura=largura,
                                    borda_toda=LINHA)]), Spacer(1, 6)]
    if tipo == "caixa":
        est = b.get("estilo", "destaque")
        fundo, borda, rot_padrao = ESTILOS_CAIXA.get(est, ESTILOS_CAIXA["destaque"])
        rotulo = b.get("titulo", rot_padrao)
        claro = est == "cristo"
        dentro = []
        if rotulo:
            r = rotulo.upper()
            if est == "ilustracao":
                r = estrela() + " " + r
            dentro.append(P(r, ParagraphStyle("rc", parent=S["rotulo"],
                                              textColor=colors.white if claro else
                                              (DOURADO if est == "ilustracao" else VERDE_MEDIO))))
        corpo = ParagraphStyle("cc", parent=S["corpo"],
                               textColor=colors.white if claro else TEXTO)
        if b.get("texto"):
            for par in (b["texto"] if isinstance(b["texto"], list) else [b["texto"]]):
                dentro.append(P(par, corpo))
        if b.get("itens"):
            for item in b["itens"]:
                dentro.append(P(("• " if not claro else "› ") + item,
                                ParagraphStyle("ci", parent=corpo, alignment=TA_LEFT,
                                               leftIndent=9, firstLineIndent=-9)))
        if b.get("aplicacao"):
            dentro.append(Spacer(1, 2))
            dentro.append(P("<b>Ponte para o dia a dia:</b> " + b["aplicacao"], corpo))
        if b.get("nota"):
            dentro.append(P(b["nota"], ParagraphStyle(
                "cn", parent=S["pequeno"], textColor=colors.HexColor("#D7EADF") if claro else CINZA)))
        return [KeepTogether([caixa(dentro, fundo=fundo, borda_esq=borda, largura=largura)]),
                Spacer(1, 8)]
    if tipo == "ponto":
        return ponto(b, largura)
    if tipo == "qr":
        from reportlab.graphics.barcode.qr import QrCodeWidget
        from reportlab.graphics.shapes import Drawing
        lado = b.get("tamanho", 22) * mm
        w = QrCodeWidget(b["url"], barLevel="M", barFillColor=VERDE_ESCURO)
        x0, y0, x1, y1 = w.getBounds()
        d = Drawing(lado, lado, transform=[lado / (x1 - x0), 0, 0, lado / (y1 - y0), 0, 0])
        d.add(w)
        texto = b.get("texto", "")
        if b.get("link", True):
            texto += '<br/><a href="%s" color="#0B6B3A"><u>%s</u></a>' % (b["url"], b.get("rotulo_link", "Abrir a página"))
        t = Table([[d, P(texto, "celula")]], colWidths=[lado + 6 * mm, largura - lado - 6 * mm])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BACKGROUND", (0, 0), (-1, -1), VERDE_BRUMA),
            ("LINEBEFORE", (0, 0), (0, -1), 2.2, VERDE),
            ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        return [KeepTogether([t]), Spacer(1, 8)]
    if tipo == "quebra":
        return [PageBreak()]
    if tipo == "espaco":
        return [Spacer(1, b.get("altura", 6))]
    raise ValueError("tipo de bloco desconhecido: %s" % tipo)


def ponto(b, largura=UTIL):
    col_num = 15 * mm
    interno = largura - col_num - 4 * mm
    cab_txt = b["titulo"]
    if b.get("versos"):
        cab_txt += ' <font name="%s" size="9.5" color="#3E8E63">(%s)</font>' % (SANS, b["versos"])
    cab = Table([[P(b.get("numero", ""), "ponto_num"), P(cab_txt, "ponto_tit")]],
                colWidths=[col_num, largura - col_num])
    cab.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, 0), 1.2, VERDE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    corpo = blocos(b.get("blocos", []), interno)
    saida = [CondPageBreak(45 * mm), cab, Spacer(1, 6),
             Indenter(left=col_num + 4 * mm)] + corpo + [Indenter(left=-(col_num + 4 * mm))]
    if b.get("transicao"):
        saida.append(P('<i>Transição:</i> ' + b["transicao"], ParagraphStyle(
            "tr", parent=S["corpo_esq"], textColor=CINZA, leftIndent=col_num + 4 * mm)))
    saida.append(Spacer(1, 10))
    return saida


class Documento(BaseDocTemplate):
    def __init__(self, arquivo, dados, logo):
        super().__init__(arquivo, pagesize=A4, leftMargin=MARG_E, rightMargin=MARG_D,
                         topMargin=MARG_S, bottomMargin=MARG_I,
                         title=dados.get("titulo", "Esboço de sermão"),
                         author=dados.get("igreja", ""),
                         subject="Esboço de sermão e estudo do pregador")
        self.dados, self.logo = dados, logo
        fr = Frame(MARG_E, MARG_I, UTIL, ALTURA - MARG_S - MARG_I, id="f",
                   leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate("capa", [fr], onPage=self.pag_capa),
            PageTemplate("normal", [fr], onPage=self.pag_normal),
        ])

    def _rodape(self, c):
        d = self.dados
        c.setStrokeColor(LINHA)
        c.setLineWidth(0.6)
        c.line(MARG_E, 12 * mm, LARGURA - MARG_D, 12 * mm)
        c.setFont(SANS, 8)
        c.setFillColor(CINZA)
        c.drawString(MARG_E, 8 * mm, d.get("igreja", ""))
        c.drawRightString(LARGURA - MARG_D, 8 * mm, "página %d" % c.getPageNumber())

    def pag_capa(self, c, doc):
        c.saveState()
        d = self.dados
        c.setFillColor(VERDE)
        c.rect(0, ALTURA - 5 * mm, LARGURA, 5 * mm, stroke=0, fill=1)
        y = ALTURA - 17 * mm
        x = MARG_E
        if self.logo:
            c.drawImage(self.logo, x, y - 6 * mm, width=12 * mm, height=9.6 * mm, mask="auto")
            x += 15 * mm
        c.setFillColor(VERDE_ESCURO)
        c.setFont(sb(SANS), 11)
        c.drawString(x, y, d.get("igreja", ""))
        c.setFont(SANS, 8.5)
        c.setFillColor(CINZA)
        c.drawString(x, y - 4.5 * mm, d.get("linha_igreja", "Igreja Presbiteriana do Brasil"))
        c.setFont(sb(SANS), 8.5)
        c.setFillColor(VERDE_MEDIO)
        etiqueta = "ESBOÇO DE SERMÃO · " + d.get("formato", "").upper()
        c.drawRightString(LARGURA - MARG_D, y, etiqueta)
        extra = " · ".join(v for v in [d.get("data", ""), d.get("pregador", "")] if v)
        if extra:
            c.setFont(SANS, 8.5)
            c.setFillColor(CINZA)
            c.drawRightString(LARGURA - MARG_D, y - 4.5 * mm, extra)
        self._rodape(c)
        c.restoreState()

    def pag_normal(self, c, doc):
        c.saveState()
        d = self.dados
        y = ALTURA - 12 * mm
        x = MARG_E
        if self.logo:
            c.drawImage(self.logo, x, y - 2.2 * mm, width=7 * mm, height=5.6 * mm, mask="auto")
            x += 9 * mm
        c.setFont(sb(SANS), 8.5)
        c.setFillColor(VERDE)
        c.drawString(x, y, d.get("titulo", ""))
        c.setFont(SANS, 8.5)
        c.setFillColor(CINZA)
        c.drawRightString(LARGURA - MARG_D, y, d.get("texto_base", {}).get("ref", ""))
        c.setStrokeColor(VERDE)
        c.setLineWidth(0.8)
        c.line(MARG_E, y - 4 * mm, LARGURA - MARG_D, y - 4 * mm)
        self._rodape(c)
        c.restoreState()


def capa(d):
    from reportlab.platypus.doctemplate import NextPageTemplate
    h = [Spacer(1, 6 * mm), NextPageTemplate("normal")]
    if d.get("serie"):
        h.append(P(d["serie"].upper(), "parte"))
    h.append(P(d["titulo"], "titulo"))
    if d.get("subtitulo"):
        h.append(P(d["subtitulo"], "subtitulo"))
    h.append(Filete(espessura=1.4, antes=0, depois=8))

    tb = d.get("texto_base", {})
    linhas_meta = [
        ["Texto base", "<b>%s</b> (%s)" % (tb.get("ref", ""), tb.get("versao", "ARA"))],
        ["Formato", d.get("formato", "").capitalize() + (
            ", " + d["formato_nota"] if d.get("formato_nota") else "")],
    ]
    if d.get("tema"):
        linhas_meta.append(["Tema", d["tema"]])
    if d.get("ocasiao"):
        linhas_meta.append(["Ocasião", d["ocasiao"]])
    h.extend(bloco({"tipo": "definicoes", "itens": linhas_meta, "largura_termo": 26}))

    h.append(caixa([P("PROPOSIÇÃO", "rotulo"), P(d["proposicao"], "proposicao")],
                   fundo=VERDE_CLARO, borda_esq=VERDE))
    h.append(Spacer(1, 8))

    vk = d.get("versiculo_chave")
    if vk:
        h.append(caixa([P("VERSÍCULO-CHAVE", ParagraphStyle(
            "vk", parent=S["rotulo"], textColor=colors.HexColor("#CDE7D8"))),
            P("“%s”" % vk["texto"], ParagraphStyle("vkt", parent=S["biblia"], fontSize=12.6,
                                                   leading=17, textColor=colors.white)),
            P(vk["ref"] + " (ARA)", ParagraphStyle("vkr", parent=S["biblia_ref"],
                                                   textColor=colors.HexColor("#CDE7D8")))],
            fundo=VERDE, borda_esq=None, pad=11))
        h.append(Spacer(1, 9))

    mapa = d.get("mapa")
    if mapa:
        h.append(P("MAPA DO SERMÃO", "rotulo"))
        linhas = []
        for item in mapa:
            linhas.append([P("<b>%s</b>" % item[0], ParagraphStyle(
                "mn", parent=S["mapa"], textColor=VERDE, fontName=sb(SERIF), fontSize=11)),
                P(item[1], "mapa")])
        t = Table(linhas, colWidths=[18 * mm, UTIL - 18 * mm])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINHA),
            ("LEFTPADDING", (0, 0), (-1, -1), 2), ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        h.append(t)
        h.append(Spacer(1, 8))

    if d.get("como_usar"):
        h.append(P(d["como_usar"], "pequeno"))
    return h


def parte(p):
    h = [PageBreak()] if p.get("nova_pagina", True) else []
    if p.get("rotulo"):
        h.append(P(p["rotulo"].upper(), "parte"))
    h.append(P(p["titulo"], "parte_titulo"))
    if p.get("intro"):
        h.append(P(p["intro"], ParagraphStyle("pi", parent=S["corpo"], textColor=CINZA)))
    h.append(Filete(espessura=1.2, antes=0, depois=6))
    for sec in p.get("secoes", []):
        tit = sec["titulo"]
        if sec.get("numero"):
            tit = '<font color="#3E8E63">%s</font>  %s' % (sec["numero"], tit)
        h.append(CondPageBreak(30 * mm))
        h.append(P(tit, "h1"))
        h.extend(blocos(sec.get("blocos", [])))
    return h


def montar(dados, saida, logo=None):
    if logo is None:
        for cand in (os.path.join(AQUI, "..", "assets", "sarca-verde.png"),
                     os.path.join(AQUI, "assets", "sarca-verde.png"),
                     "/mnt/project-files/sermoes/skill-esboco-sermao/assets/sarca-verde.png"):
            if os.path.exists(cand):
                logo = cand
                break
    doc = Documento(saida, dados, logo)
    historia = capa(dados)
    for p in dados.get("partes", []):
        historia.extend(parte(p))
    if dados.get("fontes"):
        historia.append(CondPageBreak(40 * mm))
        historia.append(P("Fontes conferidas", "h2"))
        historia.extend(bloco({"tipo": "lista", "itens": dados["fontes"]}))
    doc.build(historia)
    return saida


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    logo = None
    if "--logo" in argv:
        i = argv.index("--logo")
        logo = argv[i + 1]
        del argv[i:i + 2]
    with open(argv[1], encoding="utf-8") as f:
        dados = json.load(f)
    montar(dados, argv[2], logo)
    print("PDF gerado:", argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

## Anexo D. Áudio das palavras (gerar_audio.py)

O script do Passo 6A fica em `/mnt/project-files/sermoes/skill-esboco-sermao/scripts/gerar_audio.py` (só Python 3, nada para instalar). Copie de lá para a pasta de trabalho. Se a pasta não existir, avise que o passo do áudio não pode ser feito agora e entregue o PDF sem o QR.