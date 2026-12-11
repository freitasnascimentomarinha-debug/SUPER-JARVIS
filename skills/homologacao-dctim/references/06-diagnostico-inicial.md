# Diagnóstico inicial de sistemas feitos na OM

Sistemas criados na OM com ferramentas modernas (gerados por IA, AI Studio, Vercel, Supabase,
Firebase) costumam repetir os mesmos problemas. Procure-os primeiro, no código e no histórico do git.

## Sinais de alerta (procure com grep, inclusive no histórico)

| Sinal | Por que é grave | Correção |
|---|---|---|
| Senha fixa no código ou no navegador (`admin1234`, `localStorage` com senha, "dp159" em código morto) | Qualquer pessoa lê o JavaScript; uma análise de código encontra até código morto | Remover; área administrativa por conta real com reconfirmação no servidor |
| Front-end falando direto com o banco (Supabase/Firebase com chave pública) | Sem RLS, a chave pública lê e altera tudo; com RLS mal feita, quase tudo | Servidor próprio entre o navegador e o banco; todas as regras no servidor |
| Chave de API no bundle (`GEMINI_API_KEY` via `vite.config`, `.env` empacotado) | A chave vai para todo navegador | Remover a integração ou movê-la para o servidor; revogar a chave se já foi publicada |
| Hospedagem em nuvem pública ou comercial (Vercel, Netlify, Render, Heroku, Railway, Fly.io, GitHub Pages, Firebase, Supabase cloud, VPS pessoal) com dados reais | Dados pessoais fora da MB; sem homologação | Rede interna, servidor da OM ou CLTI; apagar os projetos externos (não só pausar) depois de exportar os dados |
| Banco fora da lista da 30/002 (SQLite, MySQL, Firebase) | Tabela 1 é obrigatória | PostgreSQL (pode ser embutido) |
| API devolvendo dados de todos para qualquer usuário, "mas a tela não mostra" | Os dados chegam ao computador da pessoa; contraria a LGPD e invalida frases como "visível só à autoridade" | Filtrar no servidor por perfil; versão mínima e anônima para indicadores |
| Perfil "restrito" que só filtra a tela | Avaliador testa com essa conta e descobre que ela faz tudo | Permissões no servidor + testes de recusa |
| Prazo, configuração ou permissão guardados no `localStorage` | Vale só naquele navegador | Gravar no servidor e aplicar lá |
| Auditoria com autor vindo do front-end (nome fixo "Admin") | Não identifica quem fez; pode ser falsificada | Autor definido pela sessão no servidor |
| CDN externo (`cdn.tailwindcss.com`, Google Fonts) | Na rede interna sem internet, a tela ou a impressão sai sem estilo | Empacotar tudo |
| Senha mínima de 4–6 caracteres, sem bloqueio, mensagens que revelam se a conta existe | Contraria a 31/002 3.2.b, f e g | Ver `02-requisitos-tecnicos.md` |
| Dados reais em ambiente de teste | Contraria a 30-17 4.3 | Homologação separada com dados fictícios |

Também vale conferir:
- `.env`, `check-*.js` e zips antigos no repositório;
- se o repositório é público (deixe privado até homologar);
- variáveis cadastradas na plataforma de hospedagem.

## Como responder à Divisão de Informática ou à DCTIM

Quando a TI aponta falhas, o usuário às vezes quer contestar. O que funciona:
- **Reconhecer** a falha e mostrar a correção com evidência: tabela "falha | situação na versão X |
  como verificar". Fica mais forte com o resultado de um `grep` mostrando que a senha ou a chave
  sumiu.
- **Não alegar** que "era teste" se havia dados reais. Isso reforça a crítica, pela 30-17 4.3.
- **Não alegar** que a proteção foi desligada "para facilitar". Escreva "falha de configuração da fase
  de testes, já sanada".
- **Não comparar** com outros sistemas não homologados.
- **As normas existem**: a consulta prévia está na 33-06B (3.1.1–3.1.3 e 3.2.4) e na 30-17 (item 3).
  A homologação é exclusiva da DCTIM (31/002 item 2), mesmo para uso interno.
- **Propor parceria**: seguir o fluxo da 33-06B com a Divisão de Informática, que assina como área de
  TI e verifica o ambiente.
- Apresentar a nova versão como **subsídio** ao Relatório de Homologação.

## Formato da entrega do diagnóstico

1. Resumo em duas ou três frases: atende ou não, e o principal bloqueio.
2. Tabela por norma, com requisito, item, situação (✅ / ⚠️ / ❌) e o que fazer.
3. O que é da OM e não do código.
4. Documentos que faltam.
5. Plano de adequação por prioridade, com a pergunta de qual pacote fazer primeiro.
