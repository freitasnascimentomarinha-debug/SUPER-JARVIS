---
title: "SISFERIAS 3.1.7 — Roteiro do pacote de homologação"
subtitle: "Centro de Operações do Abastecimento (COpAb) · gerado em 06/11/2026"
---

# 1. O que vai no ofício à DCTIM

O ofício segue pela cadeia de comando: COpAb → DAbM → DPM (OM Reguladora) → DCTIM.

| Nº | Documento | Norma | Quem preenche | Quem assina | Campos em vermelho |
|---|---|---|---|---|---|
| 1 | DVS – Documento de Visão de Software | DCTIMARINST 33-06B, Anexo B | Gestor do sistema, Divisão de Informática; a seção 12 é da DPM | Gestor e Diretor do COpAb; DPM na seção 12 | 43 |
| 2 | Formulário de Desenvolvimento em Conformidade com a LGPD | DCTIMARINST 30-17, Anexo | Encarregado de dados e equipe de desenvolvimento | Responsável pelo desenvolvimento | 15 |
| 3 | DAIS – Arquitetura, Infraestrutura e Sustentação | DCTIMARINST 33-06B, Anexo C | Divisão de Informática | Encarregado da Divisão de Informática | 55 |
| 4 | Resumo de Definições de SI (Anexo A) | DCTIMBOTEC 31/002/2020 | Responsável pela SI do sistema | Responsável pela SI | 10 |
| 5 | Termo de Aceitação de SD | DCTIMARINST 33-06B, Anexo G | Gestor do sistema | Diretor do COpAb | 8 |
| 6 | Manual do Usuário | Documentação do usuário (DAIS 3.2) | Pronto | — | 0 |
| 7 | Documentação do Sistema (instalação e conformidade) | Documentação do sistema (DAIS 3.2) | Pronto | — | 0 |

**Fica na OM, fora do ofício:** o anexo ao **Plano de Contingência** (DCTIMARINST 30-17, item 4.2), com 24 campos em vermelho, preenchidos pela Divisão de Informática e assinados pelo Diretor.

# 2. Como usar os arquivos

1. Abra os arquivos da pasta **1 - Word (preencher e assinar)**.
2. Substitua cada texto **em vermelho** pela informação da OM: nomes, postos, ramais, servidor, datas e prazos sugeridos.
3. Depois de preencher, selecione o texto, ponha a cor da fonte em **Automático** e confira se não sobrou nada em vermelho.
4. Exporte para PDF pelo Word (**Arquivo → Salvar como → PDF**) e assine digitalmente.
5. Os PDFs da pasta **2 - PDF (conferência)** servem só para ler e revisar. Os definitivos saem do Word preenchido.

Os campos em vermelho não foram inventados de propósito. São informações que só a OM tem ou decisões que a OM precisa confirmar.

# 3. O que o avaliador vai pedir

- **Sistema instalado no servidor de homologação, na versão 3.1.7.** É a mesma versão que os documentos descrevem.
  - Instalador do Windows: sisferias-instalador-windows.exe, na página Releases do GitHub do projeto.
  - Ubuntu: sisferias-instalador-ubuntu.deb.
  - O Manual do Usuário já vem junto com o instalador.
- **Certificado digital emitido pelo CTIM** para o servidor (Documentação do Sistema, seção 12).
- **Varredura de vulnerabilidades pelo CTIM**, feita no servidor de homologação.
- **Cópia da chave dos dados** (`data/chave-dados.key`) guardada fora do servidor.

# 4. Conferência feita antes da entrega

- Versão **3.1.7** igual em todos os documentos, na tela de entrada do sistema e nos instaladores.
- Testes automáticos:
  - 56 de 56 na API;
  - 253 de 253 nas telas, com 5 perfis fictícios;
  - instalação, queda de energia simulada e desinstalação testadas numa máquina Windows e numa Ubuntu.
- Todas as telas do Manual foram capturadas com **dados fictícios**.
- Os documentos citam cargos, não nomes de pessoas.
