# Copias de seguridade

O complemento backups abre repositorios de [restic](https://restic.net) e de [BorgBackup](https://www.borgbackup.org)
nun panel. As instantáneas dun repositorio lístanse como directorios, e dentro de cada unha está o que gardou. `F3`
mostra un ficheiro tal como era daquela, e `F5` copia ficheiros e directorios ao outro panel: pode restaurar só o que
precisa sen restaurar a instantánea enteira. Desde aquí non se pode cambiar nada nun repositorio.

O complemento executa el mesmo `restic` ou `borg`, así que o que use ten que estar instalado. Se falta unha orde, a súa
entrada de menú aparece en gris e di que cómpre instalar.

## Abrir un repositorio

- `Utilidades > Ligazón > Repositorio restic...` ou `Repositorio borg...`, ou as mesmas entradas baixo *Ligazón* na
  lista de `Alt+F1`/`Alt+F2`. Escriba o repositorio como llo daría á ferramenta: un directorio como `/srv/backup`, ou
  un remoto como `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ou `ssh://ann@nas/./borg`.
- Sobre o directorio dun repositorio nun panel, *Complementos > Abrir como repositorio de copias* no menú do botón
  dereito.

`Alt+H` (Desconectar) péchao, como fai con calquera ligazón.

## Que se mostra

| Onde | Que |
|---|---|
| A raíz | restic: cada instantánea, co nome do momento en que se fixo e o seu id curto (`2026-12-08_101500_ab12cd34`). borg: cada arquivo co seu propio nome |
| Dentro dunha instantánea | Os ficheiros e directorios que gardou, cos seus tamaños, datas e permisos; as ligazóns mostran a onde apuntaban |

restic lista un directorio de cada vez, así que mesmo unha instantánea enorme ábrese axiña. borg só pode listar un
arquivo enteiro, así que o primeiro paso dentro dun arquivo borg le todos os seus nomes de ficheiro (unha soa vez: a
lista consérvase). Un arquivo grande pode tardar un pouco.

`F3` descarga primeiro o ficheiro enteiro, porque ningunha das dúas ferramentas pode ler só unha parte dun ficheiro.

## Contrasinais

Cando o repositorio está cifrado, Navigator pide o seu contrasinal (borg chámalle frase de paso), e *Gardar no anel de
claves* gárdao no anel de claves do escritorio. Chega á ferramenta a través do seu contorno (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nunca nunha liña de ordes que outros programas poidan ver.

Se o seu contorno xa lle dá o contrasinal á ferramenta (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` e similares), non se pregunta nada.

O complemento le os repositorios restic sen bloquealos (`--no-lock`), así que pode exploralos mentres se fai unha copia
de seguridade. Para borg úsase a liña de ordes 1.x.
