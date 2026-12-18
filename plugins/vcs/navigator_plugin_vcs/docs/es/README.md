# Control de versiones

El complemento de control de versiones marca los archivos en los paneles para las copias de trabajo de Mercurial,
Subversion y Jujutsu, del mismo modo que el complemento git los marca para git. En un directorio de una copia de trabajo,
cada entrada que ha cambiado recibe una letra tras su nombre, con los colores de las entradas *VCS* de
`Opciones > Colores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Añadido |
| `D` | Eliminado, o ausente del disco |
| `R` | Renombrado, o reemplazado |
| `U` | En conflicto |
| `?` | Sin seguimiento (Mercurial y Subversion; Jujutsu sigue todos los archivos) |
| `!` | Ignorado, cuando así se pide en los ajustes |

Un directorio toma la letra más fuerte de lo que ha cambiado debajo de él, así que puede seguir un cambio desde arriba
hacia abajo.

Las letras se leen ejecutando `hg status`, `svn status` o `jj diff --summary` en segundo plano cuando el panel lee su
directorio: el panel no las espera, y aparecen un momento después. Se vuelven a leer cada vez que se lee el panel
(`Ctrl+R`, tras una copia, al guardar un archivo). No se escribe nada en la copia de trabajo ni se pide nada a ningún
servidor: el estado de Subversion es solo el de la copia de trabajo. Jujutsu registra primero los cambios de la copia de
trabajo, como hace cada orden `jj`.

La orden de cada tipo debe estar instalada (`hg`, `svn`, `jj`); sin ella, las copias de trabajo de ese tipo simplemente
no muestran letras.

## Jujutsu y git juntos

Un repositorio de Jujutsu creado con `jj git init --colocate` es también un repositorio de git, y allí se muestran las
letras del complemento git. El complemento deja ese repositorio a git, salvo que esté activado *colocated_jj*: entonces
se muestra también la letra de Jujutsu, a la izquierda de la de git.

## Ajustes

En `navigator.ini`, en `[plugin_vcs]`:

| Ajuste | Qué hace |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Cada tipo activado o desactivado (todos activados al principio) |
| `colocated_jj` | Las letras de Jujutsu en un repositorio que también es de git (desactivado al principio) |
| `show_ignored` | Marca los archivos ignorados con `!` (desactivado al principio: es más lento en copias de trabajo grandes) |
