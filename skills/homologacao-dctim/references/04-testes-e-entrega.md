# Testes e entrega

O avaliador da DCTIM vai testar com contas de verdade e o CTIM vai varrer o servidor. Os testes do
projeto precisam ter chegado lá antes. Exemplos reais estão em `assets/codigo-referencia/testes/`.

## 1. Três camadas de teste

### a) Testes de API (rápidos, sem navegador)
O servidor sobe numa pasta temporária, com banco próprio e dados fictícios (`helpers.mjs`:
`startServer`, `client`). Tenha uma bateria "conformidade com as normas da DCTIM", com um teste por
item:
- 3.1.d (no-store), 3.1.f (login só por POST);
- 3.2.f (a mesma mensagem nos 4 casos), 3.2.g (5 erros bloqueiam até o admin liberar);
- 3.2.d (senha provisória bloqueia o resto), 3.2.c (só hash);
- 3.3 (valores cifrados no banco);
- 4.1 (o usuário da aplicação não apaga auditoria);
- 4.4 (registro de operações inclui recusas);
- 4.3 (faixa de homologação e gerador recusando em produção);
- chave errada impede o início;
- HTTPS por padrão e cookie Secure.

Para cada perfil, um bloco que **tenta cada ação proibida** e espera 403, mais as permitidas com 200.

Exemplo de bloco de perfil:
```js
describe('encarregado de setor', () => {
  it('não entra na área administrativa nem muda a própria visão', async () => {
    assert.equal((await enc.post('/auth/elevate', { password })).status, 403);
    assert.equal((await enc.patch(`/profiles/${ids.enc}`, { view_all_sectors: true })).status, 403);
  });
  it('não gerencia contas, senhas, exportação, auditoria', async () => {
    for (const [m, p, b] of proibidas) assert.equal((await enc[m](p, b)).status, 403, `${m} ${p}`);
  });
  it('altera só o próprio setor', async () => { /* 200 no setor dele; 403 no outro e ao mover de setor */ });
});
```
Cuidado com nomes, e-mails e NIPs fictícios repetidos entre blocos: um teste novo pode colidir com
fixtures de testes posteriores.

### b) Teste de navegador de ponta a ponta (Playwright)
Cria do zero **5 contas fictícias**:
- admin geral;
- Ana: promovida a encarregada de setor, depois perfil de consulta;
- Bruno e Carla: usuários de setores diferentes;
- Davi: bloqueado, com senha redefinida e excluído.

Ele percorre todas as telas conferindo **no banco** a cada passo. Cubra:
- cadastro, login, sessão após recarregar;
- papéis e o que cada perfil vê no menu e em cada tela;
- uso principal do sistema, validações e edição por outra pessoa (com auditoria);
- documentos impressos **com a internet bloqueada**;
- relatórios (Excel, PDF, CSV);
- avisos, sugestões, prazos e bloqueios;
- redefinição de senha, troca obrigatória e bloqueio após 5 erros;
- backup, restauração, reinício do servidor (dados, sessões e senhas preservados);
- gravações simultâneas;
- HTTPS;
- itens da DCTIM: autocomplete=off em todos os campos, faixa de homologação, Aviso de Privacidade.

### c) Acessibilidade
axe-core em todas as telas e modais (`t10_acessibilidade.mjs`), com as tags `wcag2a`, `wcag2aa`,
`wcag21a` e `wcag21aa`. Meta: zero violações.

## 2. Antes de dizer "pronto"

- **Recompile a interface antes do teste de navegador.** Se o teste usa a pasta `dist/`, ele testa a
  versão antiga até alguém rodar `npm run build`. Um teste de tela que falha "sem motivo" depois de
  mudar o front-end costuma ser isso.
- Não edite código enquanto a bateria roda: o resultado mistura versões. Pare e rode de novo.
- Rode a verificação de tipos (`tsc --noEmit`), os testes de API, a bateria de navegador e a de
  acessibilidade.
- **Teste de atualização**: instale a versão anterior com dados (5 contas, lançamentos,
  configurações), atualize com o pacote novo e confira:
  - senhas e dados preservados;
  - migrações aplicadas;
  - versão nova na tela.
- Releia o próprio diff procurando o que um avaliador testaria. Exemplo: "se eu tirar este perfil da
  área administrativa, por onde ele faz o trabalho que fazia lá?"
- Informe os números ("50 de 50 na API, 245 de 245 no navegador") e o que **não** foi testado
  (ex.: serviço do Windows real, varredura do CTIM, Docker se não houver Docker no ambiente).

### d) Layout responsivo (cabeçalho e menus)
Depois de mudar o logo, o cabeçalho ou o número de itens do menu, meça com Playwright, em 1024, 1280,
1366, 1440, 1600 e 1920 px e logado com o perfil que tem **mais** itens:
- a posição (`getBoundingClientRect`) de cada bloco do cabeçalho: logo, menu e usuário;
- se dois blocos visíveis se sobrepõem;
- se o menu transborda (`scrollWidth > clientWidth`).

Mande ao usuário o print dos três tamanhos mais comuns. A sobreposição do logo no menu só apareceu
com o perfil de administrador (8 itens).

## 3. Versões e publicação

- **Versão semântica**, igual no `package.json`, na tela de login, nos documentos e no pacote.
- Integração contínua roda tipos, testes e build do Docker a cada envio. O workflow de publicação
  roda os testes antes de gerar os zips de Windows e Linux.
- Histórico de versões no README com a coluna "Ação na atualização".
- Mudança só de documentação (README, guia) vai num PR sem versão nova. Ela entra na próxima versão
  publicada.
- Mudança que o usuário vê, ou que corrige um defeito, ganha versão nova e publicação.
- Confira a publicação pela API (`get_latest_release`) e liste os arquivos.
- Testar o link `releases/latest/download/...` sem estar conectado dá 404 em repositório privado.
  Isso é esperado.
- Depois de cada publicação, diga ao usuário qual versão instalar, como atualizar mantendo `data/`,
  e o que conferir depois. Por exemplo: "preencha o Encarregado" ou "confira quem ficou com Visão
  Global".

## 4. Regenerar os documentos a cada mudança relevante

Toda mudança que altere comportamento descrito exige:
1. atualizar o texto em todos os documentos afetados;
2. trocar a versão em todos;
3. refazer as capturas do manual, se a tela mudou;
4. atualizar os números de testes no DAIS;
5. regenerar Word e PDF e mandar de novo os 7 documentos do ofício e o anexo ao Plano de Contingência.

Diga claramente que os novos substituem os anteriores e o que mudou.
