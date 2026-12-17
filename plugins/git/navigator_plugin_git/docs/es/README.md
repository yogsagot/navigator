# Git

El complemento git trae git a Navigator: el estado de cada archivo y la rama en los paneles, y las herramientas git de
PyCharm -- el historial de un repositorio con sus ramas, una ventana para preparar y confirmar cambios, y el cuadro de
ramas. Trabaja sobre el repositorio en el que está el panel activo y ejecuta él mismo la orden `git`, así que solo
necesita git instalado.

| Orden | Tecla | Qué abre |
|---|---|---|
| `Utilidades > Complementos > Git > Registro` | `Ctrl+Shift+G` | [El Registro](#el-registro) |
| `Utilidades > Complementos > Git > Commit...` | `Alt+Shift+G` | [La ventana de Commit](#la-ventana-de-commit) |
| `Utilidades > Complementos > Git > Ramas...` | `Ctrl+Shift+B` | [Ramas](#ramas) |

Una tecla que ya usa otro complemento o su propia asignación de teclas queda libre;
`Opciones > Configuración > Asignación de teclas` muestra las teclas de las ventanas bajo *Historial de Git* y
*Commit de Git*. Fuera de un repositorio las órdenes aparecen en gris y el menú explica por qué. El menú contextual de un
archivo en un panel tiene (bajo *Complementos*) *Git: historial de este archivo*, que abre el Registro de ese archivo
solo.

## El Registro

Las ramas están a la izquierda: *Todas las ramas*, la que está activa (*HEAD*), las locales, las remotas agrupadas por
remoto, y las etiquetas. `Enter` sobre una muestra su historial.

Los commits están a la derecha, del más reciente al más antiguo, cada uno con el grafo de commits, las ramas y
etiquetas que apuntan a él, su asunto, autor, fecha y hash corto. Lo que se escribe va a la línea *Filtro* de encima,
que deja los commits cuyo asunto, autor o hash contiene cada palabra escrita. El Registro lee tantos commits como diga
`Opciones > Ajustes > Git` (1000 al principio).

Debajo de los commits están el que está bajo el cursor (su hash, autor, fecha y el mensaje completo) y los archivos que
cambió. `Enter` o `F3` sobre un archivo lo muestra junto a su versión anterior al commit.

| Tecla | Qué hace |
|---|---|
| `Tab`, `Shift+Tab` | Pasar entre las ramas, los commits y los archivos |
| `Enter` | En una rama, mostrar su historial; en un commit, ir a sus archivos; en un archivo, mostrar sus cambios |
| `F3` | El archivo bajo el cursor junto a su versión anterior al commit |
| `Ctrl+A` | El historial de todas las ramas |
| `Ctrl+R` | Volver a leer el repositorio |
| `Esc` | Cerrar la ventana |

## La ventana de Commit

Los cambios del árbol de trabajo, bajo *Conflictos*, *Preparados*, *Cambios* y *Sin seguimiento*, cada archivo con la
letra que le dan los paneles: `M` modificado, `A` añadido, `D` eliminado, `R` renombrado, `?` sin seguimiento, `U` en
conflicto. Un archivo cambiado tanto en lo preparado como después aparece dos veces.

| Tecla | Qué hace |
|---|---|
| `Space`, `Ins` | Preparar el archivo bajo el cursor, o quitarlo de lo preparado si ya lo está; sobre el encabezado de un grupo, el grupo entero. Preparar un archivo en conflicto lo marca como resuelto |
| `Gray +`, `Gray -` | Preparar todos los cambios, quitarlo todo de lo preparado |
| `Enter`, `F3` | El archivo junto a su otra versión: un archivo preparado junto a la de HEAD, los demás junto a la preparada |
| `F4` | Editar el archivo |
| `Ctrl+Enter` | Hacer commit |
| `Ctrl+R` | Volver a leer el árbol de trabajo |

Escriba el mensaje en la línea *Mensaje*, o el mensaje completo en el editor de Navigator con *Mensaje...*: guárdelo
allí y la ventana lo recoge. Marque *Enmendar* para cambiar el último commit en lugar de crear uno nuevo; un mensaje
vacío se rellena entonces con el del último commit. *Commit* está en gris hasta que haya algo preparado y un mensaje.
*Revertir...* deshace, tras preguntar, los cambios del archivo bajo el cursor (o de un grupo entero, sobre su
encabezado); los archivos que git no sigue no se tocan.

La ventana vuelve a leer el árbol de trabajo cada vez que Navigator guarda un archivo o termina de copiar, mover o
borrar.

Otros complementos pueden añadir al menú *Git* de la ventana otras formas de escribir el mensaje: *Sugerir mensaje
(Asistente)...* del complemento del asistente escribe uno a partir de lo preparado.

## Ramas

Un cuadro de las ramas: la activa es su título, y después vienen *Nueva rama...*, *Cambiar a etiqueta o revisión...*,
las ramas locales y las remotas. Elegir una rama abre lo que se puede hacer con ella:

- *Cambiar a* pasa a ella. Una rama remota se activa como una rama local nueva que la sigue.
- *Nueva rama desde...* crea una rama que empieza allí y pasa a ella.
- *Fusionar en la actual* la fusiona en la rama activa. Cuando la fusión se detiene por conflictos, un cuadro lo dice:
  resuélvalos, prepare los archivos en la ventana de Commit y haga commit.
- *Renombrar...* renombra una rama local.
- *Eliminar* elimina una rama local tras preguntar. Una cuyos commits no están en ninguna otra rama solo se elimina
  tras una segunda pregunta.

Cuando git se niega (por ejemplo, porque hay cambios en el árbol de trabajo que un cambio de rama sobrescribiría), se
muestra su propio mensaje. Después de cada cambio, los paneles y las ventanas abiertas del complemento vuelven a leer
el repositorio.

## Estado en los paneles

En un árbol de trabajo de git, cada archivo y directorio que lista un panel termina en una letra, con los colores de
las entradas *VCS* de `Opciones > Colores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Añadido (preparado) |
| `D` | Eliminado |
| `R` | Renombrado o copiado |
| `?` | Sin seguimiento |
| `!` | Ignorado |
| `U` | Sin fusionar: un conflicto por resolver |

Un directorio toma la letra más fuerte de lo que ha cambiado debajo de él (`U`, luego `M`, `D`, `R`, `A`, `?`); un
archivo ignorado no dice nada de su directorio. El título del panel nombra la rama, con cuánto va por delante y por
detrás de su rama upstream (`main ↑2↓1`; un HEAD separado muestra su commit), y la descripción emergente del título
dice lo mismo con palabras. La rama cede su sitio antes de que la ruta quede tan recortada que no se pueda leer.

Git se lee después de cada listado, en el hilo propio del complemento, así que un `git status` lento nunca detiene un
panel. Con *Actualizar paneles automát.* activado (`Opciones > Gestor de archivos > Configurar`), un `git add` o un
`git commit` hecho fuera de Navigator se ve al instante. Solo se lee el disco local, nunca un archivo comprimido ni un
listado de *Buscar:*.

## Ajustes

`Opciones > Ajustes > Git`:

| Ajuste | Qué hace |
|---|---|
| *Commits leídos a la vez* | Cuántos commits lee el Registro |
| *Dibujar el grafo de commits* | El grafo junto a los asuntos |
| *Abrir el historial con todas las ramas* | El Registro empieza en el historial de todas las ramas; si no, en la rama activa |
| *Estado de Git* | La letra de cada archivo y la rama en los paneles ([Estado en los paneles](#estado-en-los-paneles)) |
