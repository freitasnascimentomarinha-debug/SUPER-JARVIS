# Instaladores: Windows (.exe) e Ubuntu (.deb)

Um sistema da OM precisa ser instalável por quem não é de TI e reinstalável por outras OM. O modelo
abaixo funcionou no SISFERIAS 3.1.0 e foi testado de verdade em Windows e Ubuntu a cada versão.
O código está em `assets/codigo-referencia/instaladores/` e os workflows em `assets/codigo-referencia/ci/`
(`instaladores.yml` e `release.yml`).

## Sumário
1. O que entregar
2. Pacote completo (base de tudo)
3. Windows: Inno Setup
4. Ubuntu: instalar.sh e .deb
5. Comandos de administração sem npm
6. Testar de verdade no GitHub Actions
7. Problemas encontrados e soluções
8. O que dizer ao usuário

---

## 1. O que entregar

Na página Releases, gerados automaticamente a cada versão:

| Arquivo | Público |
|---|---|
| `nome-vX.Y.Z-instalador-windows.exe` | Windows: assistente "Avançar, Avançar, Concluir" |
| `nome_X.Y.Z_amd64.deb` | Ubuntu (o mais comum nos servidores da MB): `sudo apt install ./arquivo.deb` |
| `nome-vX.Y.Z-windows.zip` / `-linux.zip` | Sem instalador: extrair e executar `iniciar.bat`/`iniciar.sh` (Linux: `sudo ./instalar.sh`) |

Regras:
- **Nada para instalar antes, sem internet.** O runtime (Node.js) e o banco (PostgreSQL embutido) vão dentro.
- **Os dados nunca são apagados** pelo instalador, pela atualização ou pela desinstalação. Ficam numa pasta
  `data` separada dos arquivos do programa.
- **Atualizar = executar o instalador da versão nova por cima.** Ele para o serviço, troca os arquivos e inicia
  de novo. As migrações do banco rodam sozinhas.
- O instalador mostra no final o endereço de acesso e a senha provisória do administrador.

## 2. Pacote completo (base de tudo)

`scripts/pacote.js --plataforma windows|linux`:
- compila a interface;
- copia o servidor e os scripts;
- roda `npm ci --omit=dev --os=<alvo> --cpu=x64` para trazer os binários do PostgreSQL da plataforma de destino;
- **embute o Node.js oficial** em `runtime/`, baixado de `nodejs.org/dist/<versão>` e conferido pelo
  `SHASUMS256.txt` (Windows: `runtime\node.exe`; Linux: `runtime/bin/node`), mais a licença.

Os scripts de início usam o runtime embutido quando ele existe, e não chamam npm:
```bat
if exist "%~dp0runtime\node.exe" set "PATH=%~dp0runtime;%PATH%"
node server\start.js
```
```sh
[ -x runtime/bin/node ] && PATH="$PWD/runtime/bin:$PATH" && export PATH
exec node server/start.js
```
O serviço (`scripts/servico.js`) usa `process.execPath`. Instalado com o runtime embutido, ele aponta para o
Node da pasta do sistema.

## 3. Windows: Inno Setup (`instaladores/sisferias.iss`)

Compilado no runner `windows-latest`. O Inno Setup 6 costuma vir instalado; senão, use
`choco install innosetup`. Comando: `ISCC /DVersao=X.Y.Z /DOrigem=..\pacote\sisferias sisferias.iss`.

Pontos do script:
- `DefaultDirName=C:\SISFERIAS`, não Program Files, porque o sistema grava em `data\`. Também
  `PrivilegesRequired=admin`, `ArchitecturesInstallIn64BitMode=x64compatible` e idioma
  `compiler:Languages\BrazilianPortuguese.isl`.
- `[Files]` com `Excludes: "\data,\data\*,*.sh"`: nunca empacote dados.
- `[INI]` cria `SISFERIAS.url` (`https://localhost:3000`); `[Icons]` coloca atalhos no menu Iniciar e,
  opcionalmente, na área de trabalho.
- `[Run]`, em ordem:
  1. `netsh advfirewall firewall delete rule name="SISFERIAS"`, seguido de `add rule ... localport=3000`;
  2. `runtime\node.exe scripts\servico.js instalar`, que cria a tarefa do Agendador como SISTEMA na
     inicialização e espera o sistema responder;
  3. `postinstall`: abre `data\ADMIN_INICIAL.txt` no Bloco de Notas, com `Check` de existência, e o atalho no
     navegador.
- `PrepareToInstall` ([Code]): se já existe uma instalação, executa `node scripts\servico.js parar` antes de
  copiar, para liberar os arquivos.
- `[UninstallRun]`: `servico.js remover` e `netsh ... delete rule`. Os arquivos criados em tempo de execução
  (`data\`) não são do instalador, então ficam.
- Mensagem no fim da desinstalação **só fora do modo silencioso**:
  `if (CurUninstallStep = usPostUninstall) and not UninstallSilent then MsgBox(...)`. Senão a desinstalação
  silenciosa trava esperando o clique.
- Sem assinatura digital, o SmartScreen mostra "O Windows protegeu o computador". Avise o usuário: o caminho é
  "Mais informações → Executar assim mesmo", ou a Divisão de Informática instala.

## 4. Ubuntu: `instalar.sh` e `.deb`

`instalar.sh` (também chamado pelo `postinst` do .deb):
1. Exige root e systemd.
2. Cria o usuário de sistema sem login (`useradd --system --home-dir /opt/x --no-create-home --shell /usr/sbin/nologin`).
   **O PostgreSQL embutido não roda como root**, então o serviço precisa de um usuário próprio.
3. Se estiver rodando de outra pasta: para o serviço, apaga de `/opt/x` tudo menos `data` e copia o pacote
   (`tar --exclude=./data`).
4. `chown -R usuario /opt/x/data` e `chmod 750`.
5. `SISFERIAS_USUARIO=usuario runtime/bin/node scripts/servico.js instalar`, que gera
   `/etc/systemd/system/x.service` com `User=`, `Restart=always` e `ExecStart` com o Node embutido.
6. Firewall: `ufw allow PORTA/tcp` se o ufw estiver ativo; senão `firewall-cmd`, se o firewalld estiver ativo.
7. Espera `data/ADMIN_INICIAL.txt` aparecer (na atualização ele não é recriado, então desiste depois de uns
   20 s com o banco pronto) e mostra o endereço (`hostname -I`) e a senha.

`desinstalar.sh`: `servico.js remover`, depois apaga tudo menos `data`.

`.deb` (`instaladores/gerar-deb.sh pacote/x VERSAO saida.deb`): os arquivos em `/opt/x` e
`dpkg-deb --root-owner-group -Zxz --build`, com estes scripts:
- `postinst configure` executa `/opt/x/instalar.sh`;
- `prerm remove` executa `servico.js remover`;
- `prerm upgrade` executa `systemctl stop x`;
- `postrm remove|purge` só avisa que os dados ficaram.

`Depends: systemd, passwd`. A pasta `data` não faz parte do pacote, por isso o dpkg nunca a apaga.

## 4b. Oracle Linux, Red Hat, Rocky e AlmaLinux 8/9: `.rpm`

O `gerar-rpm.sh` gera o `.rpm` a partir do mesmo pacote completo para Linux do `.deb`. Precisa do `rpmbuild`
(no Ubuntu: `apt-get install rpm`). No spec:
- `AutoReqProv: no`: o Node.js e o PostgreSQL vêm dentro do pacote, e o rpm não deve exigir as bibliotecas que encontrar neles.
  `Requires` só `systemd`, `shadow-utils` e `tar`.
- `%global __os_install_post %{nil}`, `debug_package %{nil}` e `_build_id_links none`: o pacote já vem compilado; nada de strip.
- `_binary_payload w6.xzdio`: o rpm do Ubuntu pode usar zstd, e o xz é lido com certeza pelo OL8 e pelo OL9.
- **Ordem dos scriptlets na atualização:** o rpm roda o `%post` da versão **nova** antes do `%preun` da
  versão **antiga**. Um `systemctl stop` no `%preun` derrubaria o serviço recém-instalado. Por isso:
  - `%pre` (se `$1 -ge 2`) para o serviço;
  - `%posttrans` roda o `instalar.sh` no fim de tudo;
  - `%preun` remove o serviço só se `$1 -eq 0`.
- `%files /opt/sisferias`: a pasta `data/`, criada depois, não é do pacote, por isso o `dnf remove` não a apaga.
- **Teste no CI:** contêiner `oraclelinux:8` e `:9` com systemd. Dockerfile com `systemd hostname procps-ng`,
  `CMD /usr/sbin/init`, executado com `docker run -d --privileged --cgroupns=host -v /sys/fs/cgroup:/sys/fs/cgroup:rw`.
  Depois, em sequência: `dnf install`, health, senha inicial, chave e dono da pasta do banco; `dnf reinstall`
  (chave igual); `dnf remove` (serviço fora, dados mantidos).
- **SELinux:** o contêiner não aplica o SELinux. Diga isso ao usuário e ponha no guia a orientação para a TI:
  `ausearch -m avc -ts recent` antes de qualquer ajuste.

## 5. Comandos de administração sem npm

Quem instala pelo instalador não tem npm. Ofereça um atalho na pasta do sistema:
- `sisferias.cmd COMANDO ...` (Windows; Prompt de Comando como administrador, na pasta);
- `sudo /opt/x/sisferias COMANDO ...` (Linux). Quando os dados pertencem ao usuário do serviço, ele roda o comando
  como esse usuário: `runuser -u usuario -- node ...`.

Os comandos são admin (recuperação de senha), backup, restaurar, banco, https e servico. Documente no guia
de instalação a equivalência com `npm run COMANDO --` do código-fonte.

## 6. Testar de verdade no GitHub Actions

Workflow reutilizável (`on: pull_request` com filtro de caminhos, `workflow_call`, `workflow_dispatch`):

**Job Ubuntu**:
1. `npm ci`, `npm test`, os pacotes e o .deb.
2. `sudo apt-get install ./x.deb`, depois esperar `curl -sk https://localhost:3000/api/health` responder `"ok":true`.
3. Conferir `ADMIN_INICIAL.txt`, `systemctl is-enabled` e o dono de `data/postgres`.
4. Reinstalar com `--reinstall` e conferir que o SHA-256 da chave não mudou.
5. `apt-get remove`, depois conferir que o serviço sumiu e que a chave continua lá.

**Job Windows** (`needs` o Ubuntu; baixa o zip do artefato):
1. **Diagnóstico isolado do banco**: `initdb.exe` direto, com `WaitForExit(180000)`, em `continue-on-error`.
2. **Teste do .zip** como usuário comum: `Start-Process node server\start.js` com `PORT` e `PG_PORT`
   próprios, esperar o health e mostrar o log.
3. Compilar com o Inno Setup.
4. **Teste do instalador**: `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /LOG=...`. Depois conferir o health,
   `ADMIN_INICIAL.txt`, `schtasks /Query`, `netsh ... show rule` e o atalho. Desinstalar com
   `unins000.exe /VERYSILENT` e conferir que a tarefa sumiu e que `data\chave-dados.key` ficou.
5. **Terminar com `exit 0`**. O último `schtasks /Query` falha de propósito, e o pwsh sai com o
   `$LASTEXITCODE` do último comando nativo: a etapa "falha" mesmo com tudo certo.
6. Na falha, mostrar `instalacao.log`, `data\logs\*.log`, a listagem de `data`, o log do PostgreSQL e os processos.

**Sempre** ponha `timeout-minutes` na job e em cada etapa. Um travamento sem limite fica rodando por horas, e o
GitHub só libera os registros quando a job termina.

O `release.yml` chama esse workflow (`uses: ./.github/workflows/instaladores.yml`) e só publica se ele passar.
Um job final baixa os artefatos (`download-artifact` com `merge-multiple: true`) e publica todos.

## 7. Problemas encontrados e soluções

| Sintoma | Causa | Solução |
|---|---|---|
| Windows: o primeiro início trava em "criando o banco" | Node esperava o evento `close` do `pg_ctl start`; no Windows o PostgreSQL herda a saída e a mantém aberta | Concluir também pelo evento `exit` do processo |
| Windows: `initdb: could not change permissions of directory ... Permission denied` | A pasta do banco era criada antes pelo sistema; o initdb, com token restrito, não consegue mudar a permissão | No Windows, deixar o initdb criar a pasta (criar só a pasta-mãe) |
| Linux como root: `useradd ... postgres already exists` / initdb recusa root | O PostgreSQL não roda como root | Serviço com usuário de sistema próprio; nos testes locais, rodar como outro usuário |
| A desinstalação silenciosa nunca termina | `MsgBox` no [Code] espera um clique | `and not UninstallSilent` (ou `SuppressibleMsgBox`) |
| A etapa do Windows "falha" com tudo OK | `$LASTEXITCODE` do último comando nativo | `exit 0` explícito no fim |
| A job travou por mais de 30 min, sem registros | Faltava limite de tempo | `timeout-minutes` em cada etapa; cancelar e rodar de novo com diagnóstico |
| `.cmd` com fim de linha LF quebra no Windows | Git normalizou para LF | `.gitattributes`: `*.bat`, `*.cmd` e `*.iss` com `eol=crlf`; `*.sh` e scripts Linux com `eol=lf` |
| Serviço do Windows "nunca testado" nas versões antigas | Ambiente de desenvolvimento só em Linux | Teste real no `windows-latest` a cada versão |
| Telas do assistente sem o logo e o mascote grandes (só na tela final) | O Inno Setup 6 pula a tela de boas-vindas por padrão | `DisableWelcomePage=no` |
| Desligou e ligou o computador e o sistema só voltou depois de ~20 min (`ERR_CONNECTION_REFUSED`) | Trava `postmaster.pid` de um desligamento sem encerrar o banco; no Windows o PID antigo é reaproveitado por outro programa e o PostgreSQL recusa iniciar até esse programa fechar | Antes de iniciar, conferir se o PID da trava é mesmo do PostgreSQL (`tasklist` / `/proc/PID/comm`) e remover se não for; teste no CI matando `node`/`postgres` à força e apontando a trava para outro processo |
| Serviço não sobe depois de "Desligar" num notebook | "Inicialização rápida" do Windows: desligar não é boot completo e o `BootTrigger` não dispara | Tarefa com `BootTrigger` **e** `LogonTrigger` (`MultipleInstancesPolicy=IgnoreNew`) |
| Depois de atualizar, o instalador mostra a "senha provisória" antiga, que não funciona mais (o admin já tinha trocado) | O arquivo com a senha inicial nunca era apagado, e o instalador mostra a opção sempre que ele existe | O servidor apaga o arquivo quando a senha gravada nele não confere mais com a da conta, ao trocar a senha e ao iniciar. O instalador continua só conferindo se o arquivo existe |
| Usuário baixou o "Code → Download ZIP" e não achou o instalador | Esse botão traz só o código-fonte; os instaladores ficam na Release | Links diretos `releases/latest/download/<nome-fixo>` no topo do README, cópias com nome fixo e um `*-completo.zip` (ver §9) |
| Links diretos dão 404 para outras pessoas | Repositório privado: a Release só abre para quem está conectado com acesso | Dar acesso ao repositório ou repassar o `*-completo.zip` pela rede interna; não tornar público sem a TI concordar |

Teste local do `instalar.sh` sem systemd (container): crie um substituto do `systemctl` no `PATH` que
interpreta `enable --now` lendo `ExecStart`/`User` da unidade e inicia o processo com `su -s /bin/sh usuario -c`.
Serve para validar a lógica do script. O systemd de verdade fica para o CI.

## 8. Download com um clique e fotos do assistente

- **Nomes fixos:** no job de publicar, copie os instaladores para `x-instalador-windows.exe` e
  `x-instalador-ubuntu.deb`. O link `https://github.com/DONO/REPO/releases/latest/download/<nome>` sempre baixa a
  última versão. Ponha esses links numa tabela "Baixar o instalador" no topo do README, com o aviso de que o
  "Download ZIP" do código não traz os instaladores.
- **Pacote completo:** um `X-completo.zip` com as pastas `Windows/` e `Ubuntu/`, o guia de instalação com as fotos
  e um `LEIA-ME.txt` curto. Para o usuário é só extrair e clicar. Simule o passo localmente (extraia o `run:` do
  YAML e rode com arquivos vazios) antes de publicar.
- **Fotos reais do assistente:** workflow manual (`capturas-instalador.yml`). Ele monta o instalador no
  `windows-latest`, executa a instalação interativa avançando com `WScript.Shell` (`AppActivate` + `SendKeys
  ENTER`), fotografa com `CopyFromScreen` e grava as fotos no branch. Recorte cada foto na janela do assistente
  antes de usar no guia e no Manual.

## 8b. Manual do Usuário junto com o instalador

- O PDF fica versionado em `docs/Manual_do_Usuario_<SISTEMA>.pdf`, e `pacote.js` copia para a raiz do
  pacote. Assim ele entra no .exe, no .deb e nos .zip.
- Windows (`.iss`):
  - atalho `{group}\Manual do Usuário`;
  - em `[Run]`, `postinstall shellexec skipifsilent nowait unchecked`, para a opção "Abrir o Manual"
    no fim da instalação vir desmarcada.
- Ubuntu (`gerar-deb.sh`): segundo `.desktop` com `xdg-open /opt/<sistema>/Manual...pdf`.
- `*-completo.zip`: copia o manual para a raiz, e o LEIA-ME aponta para ele.

## 9. Depois de instalar: rede e serviço (perguntas que sempre aparecem)

- **"Tenho que deixar algo aberto?"** Não. O sistema roda como serviço, sem janela, e liga com o computador. O
  atalho só abre o navegador. O servidor precisa ficar ligado e sem suspensão (Energia → "Nunca").
- **"Não abre em outro computador."** Na ordem:
  1. usar o nome ou o IP do servidor (`ipconfig` → IPv4) e não `localhost`, com `https://` e `:3000`;
  2. aceitar o aviso do certificado provisório;
  3. a rede do servidor deve ser de domínio ou privada, não pública;
  4. liberar a porta no firewall ou antivírus corporativo (Divisão de Informática).
- **Conferir o serviço:** `sisferias.cmd servico status` (Windows, como administrador) ou `systemctl status`
  (Ubuntu).
- Ponha essas respostas no guia de instalação (seção de acesso) e no Manual (Parte III), com uma tabela
  "se não abrir".
- **Documentação oficial é para a rede da OM.** O usuário costuma testar em casa (Wi-Fi doméstica, celular,
  roteador com isolamento de clientes). Ajude no teste pela conversa, mas não ponha celular, rede doméstica
  nem marcas de antivírus nos documentos oficiais.

## 10. O que dizer ao usuário

- Um link da Release com a tabela dos arquivos (qual baixar para quê).
- Os dados ficam em `C:\SISFERIAS\data` ou `/opt/x/data`; guardar a cópia da chave fora do servidor.
- O aviso do SmartScreen e a política da OM (pedir à Divisão de Informática, se necessário).
- O que foi testado de verdade (CI em Windows e Ubuntu) e o que não foi: a máquina real da OM. Recomende
  instalar primeiro numa máquina de teste.
- Horários: este ambiente usa UTC. Converta para o horário do usuário (Brasília = UTC−3) antes de dizer
  "confiro às HH:MM".
