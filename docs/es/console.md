# La línea de comandos y la consola

Bajo los paneles hay una línea de comandos, y detrás de las ventanas hay una consola: un terminal en el que se
ejecuta su shell.

## La línea de comandos

Todo lo que escriba mientras un panel tiene el teclado va a la línea de comandos. `Enter` lo ejecuta en el shell, en
el directorio del panel activo, y la salida aparece en la consola.

![La línea de comandos con 'cat s' escrito y la lista de los dos nombres que lo completan](shots/completion.svg)

| Tecla | Qué hace |
|---|---|
| `Enter` | Ejecutar el comando |
| `Ctrl+Enter` | Poner en la línea el nombre del archivo bajo el cursor |
| `Ctrl+E`, `Ctrl+X` | Recuperar el comando anterior y el siguiente |
| `Tab` | Completar la palabra que se está escribiendo, cuando la línea tiene texto |
| `Esc` | Borrar la línea |

Mientras la línea tiene texto, `Left`, `Right`, `Home` y `End` la editan. `Enter` sobre un programa en un panel lo
ejecuta.

Después de un comando, los paneles vuelven a leer sus directorios, y el panel activo sigue al shell si el comando
cambió de directorio.

## La consola

`Ctrl+O` oculta las ventanas y muestra la consola; `Ctrl+O` de nuevo las vuelve a traer. Mientras las ventanas están
ocultas, las teclas van al shell o al programa que se ejecuta en él.

![La consola: dos comandos escritos en el prompt del shell, ls -l y git status --short, con su salida, y la línea de comandos abajo](shots/console.svg)

`Shift+PgUp` y `Shift+PgDn` retroceden y avanzan por lo que la consola ha mostrado, y `Shift+Up` y `Shift+Down` se
desplazan de línea en línea.

Mientras un programa se ejecuta en la consola recibe todas las teclas, incluidas `F1` y `F10`; salga primero del
programa a su manera.

## Un comando en una ventana

Un comando puede ejecutarse en una ventana propia, junto a los paneles, en lugar de en la consola. Empiece la línea
de comandos con `&`, o pulse `Shift+Enter` en lugar de `Enter`.

![Un shell remoto en una ventana titulada ssh backup@files.example.org: el saludo del servidor y un comando df con su salida](shots/command-window.svg)

El programa de la ventana recibe todas las teclas, excepto las que traen otra ventana al frente. Cuando termina, la
ventana conserva su salida y su título indica cómo terminó; `Esc` o `Enter` la cierran. Cerrar la ventana mientras
el programa se ejecuta termina el programa.

*Utilidades > Shell remoto* abre en una ventana así un shell en un servidor, en un contenedor o en un dispositivo.

## Ejecutar un comando

*Archivo > Ejecutar comando del sistema* pide un comando en una línea que comparte el historial de la línea de
comandos.

- *En una ventana* lo ejecuta en una ventana propia, no en la consola.
- *Ampliada* abre esa ventana sobre todo el escritorio.
- *Modal* mantiene el teclado en esa ventana hasta que se cierra.

## Historial de comandos

`Alt+F8`, o *Utilidades > Historial de comandos*, lista los comandos que ha escrito, el más reciente al final.

![El cuadro Historial de comandos: seis comandos, el primero marcado como conservado, y los botones Ejecutar, Pegar, Editar, Borrar y Cancelar](shots/command-history.svg)

- *Ejecutar*, o `Enter`, ejecuta el comando bajo el cursor.
- *Pegar* lo pone en la línea de comandos sin ejecutarlo.
- *Editar* lo modifica en un cuadro; el comando modificado pasa a ser el más reciente.
- *Borrar*, o `Del`, lo elimina del historial.

Lo que se escribe sobre la lista va a la línea *Filtro* que hay encima, y la lista muestra solo los comandos que
contienen el texto, sin distinguir mayúsculas; `Esc` lo borra, y la *X* que hay a su lado también.

*Utilidades > Búsqueda difusa en historial*, `Alt+Shift+F8`, busca con `fzf` en los comandos escritos aquí y en el
shell.

## Historiales de archivos

`Alt+PgDn` lista los archivos vistos antes y `Alt+PgUp` los archivos editados antes; son *Historial de
visualización* e *Historial de edición* en el menú *Utilidades*. *Abrir* vuelve a abrir el archivo bajo el cursor, y
*Eliminar entrada* lo quita de la lista.
