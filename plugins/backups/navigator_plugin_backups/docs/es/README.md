# Copias de seguridad

El complemento backups abre repositorios de [restic](https://restic.net) y [BorgBackup](https://www.borgbackup.org) en
un panel. Las instantáneas de un repositorio se muestran como directorios, y dentro de cada una está lo que guardó. `F3`
muestra un archivo tal como era entonces, y `F5` copia archivos y directorios al otro panel: puede restaurar solo lo que
necesita sin restaurar la instantánea entera. Nada de un repositorio se puede cambiar desde aquí.

El complemento ejecuta él mismo `restic` o `borg`, así que el que use debe estar instalado. Cuando falta una orden, su
entrada de menú aparece en gris e indica qué instalar.

## Abrir un repositorio

- `Utilidades > Conexión > Repositorio restic...` o `Repositorio borg...`, o las mismas entradas bajo *Conexión* en el
  cuadro de `Alt+F1`/`Alt+F2`. Escriba el repositorio como se lo daría a la herramienta: un directorio como
  `/srv/backup`, o uno remoto como `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` o `ssh://ann@nas/./borg`.
- Sobre el directorio de un repositorio en un panel, *Complementos > Abrir como repositorio de copias* del menú
  contextual (clic derecho).

`Alt+H` (Desconectar) lo cierra, como cualquier conexión.

## Qué se muestra

| Dónde | Qué |
|---|---|
| La raíz | restic: cada instantánea, con el nombre del momento en que se tomó y su identificador corto (`2026-12-08_101500_ab12cd34`). borg: cada archivo comprimido con su propio nombre |
| Dentro de una instantánea | Los archivos y directorios que guardó, con sus tamaños, fechas y permisos; los enlaces muestran adónde apuntaban |

restic lista un directorio cada vez, así que incluso una instantánea enorme se abre rápido. borg solo puede listar un
archivo comprimido entero, por lo que el primer paso dentro de un archivo comprimido de borg lee todos sus nombres de
archivo (una sola vez: la lista se conserva). Un archivo comprimido grande puede tardar un rato.

`F3` obtiene primero el archivo entero, porque ninguna de las dos herramientas puede leer solo una parte de un archivo.

## Contraseñas

Cuando el repositorio está cifrado, Navigator pide su contraseña (borg la llama frase de paso), y *Guardar en el
llavero* la conserva en el llavero del escritorio. Llega a la herramienta a través de su entorno (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nunca en una línea de órdenes que otros programas pudieran ver.

Si su entorno ya proporciona la contraseña a la herramienta (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` y similares), no se pide nada.

El complemento lee los repositorios restic sin bloquearlos (`--no-lock`), así que puede explorarlos mientras se ejecuta
una copia de seguridad. Para borg se usa la línea de órdenes de la versión 1.x.
