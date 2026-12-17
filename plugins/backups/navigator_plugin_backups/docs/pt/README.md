# Backups

O plugin backups abre repositórios do [restic](https://restic.net) e do [BorgBackup](https://www.borgbackup.org) num
painel. Os snapshots de um repositório são listados como diretórios, e dentro de cada um está o que ele salvou. `F3`
mostra um arquivo como ele era naquele momento, e `F5` copia arquivos e diretórios para o outro painel: você pode
restaurar só o que precisa sem restaurar o snapshot inteiro. Nada num repositório pode ser alterado daqui.

O plugin executa o próprio `restic` ou `borg`, então o que você usa precisa estar instalado. Um comando que falta deixa
a sua entrada de menu acinzentada, e ela diz o que instalar.

## Abrir um repositório

- `Utilitários > Conexão > Repositório restic...` ou `Repositório borg...`, ou as mesmas entradas em *Conexão* na
  lista de `Alt+F1`/`Alt+F2`. Digite o repositório como você o daria à ferramenta: um diretório como `/srv/backup`,
  ou um remoto como `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ou `ssh://ann@nas/./borg`.
- No diretório de um repositório num painel, no menu de contexto, *Plugins > Abrir como repositório de backup*.

`Alt+H` (Desconectar) o fecha, como faz com qualquer conexão.

## O que é mostrado

| Onde | O quê |
|---|---|
| A raiz | restic: cada snapshot, com o nome de quando foi feito e o seu id curto (`2026-12-08_101500_ab12cd34`). borg: cada arquivo compactado com o seu próprio nome |
| Dentro de um snapshot | Os arquivos e diretórios que ele salvou, com tamanhos, datas e permissões; os links mostram para onde apontavam |

O restic lista um diretório de cada vez, então até um snapshot enorme abre rápido. O borg só consegue listar um arquivo
compactado inteiro, então o primeiro passo para dentro de um arquivo compactado do borg lê todos os nomes de arquivo
dele (uma vez: a lista é guardada). Um arquivo compactado grande pode levar algum tempo.

`F3` busca o arquivo inteiro primeiro, porque nenhuma das ferramentas consegue ler parte de um arquivo.

## Senhas

Quando o repositório é criptografado, o Navigator pede a senha dele (o borg a chama de frase secreta), e *Salvar no
chaveiro* a guarda no chaveiro da área de trabalho. Ela chega à ferramenta pelo ambiente dela (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nunca numa linha de comando que outros programas poderiam ver.

Se o seu ambiente já dá a senha à ferramenta (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` e
semelhantes), nada é perguntado.

O plugin lê repositórios do restic sem bloqueá-los (`--no-lock`), então pode navegar neles enquanto um backup está em
andamento. Para o borg, é usada a linha de comando 1.x.
