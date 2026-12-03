# Cuadros de diálogo

Un cuadro de diálogo retiene el teclado hasta que lo cierra.

## Teclas en un cuadro de diálogo

| Tecla | Qué hace |
|---|---|
| `Tab`, `Shift+Tab` | Va al control siguiente o al anterior |
| `Alt` y una letra resaltada | Va al control con esa letra |
| `Enter` | Pulsa el botón predeterminado, el que está marcado con flechas |
| `Esc` | Cierra el cuadro sin hacer nada |
| `Space` | Marca una casilla o elige un botón de opción |
| `Down` en una línea con una `↓` al lado | Abre el historial de la línea |
| `F1` | Muestra la ayuda de este cuadro |

En una lista de historial, `Enter` toma una entrada y `Del` la olvida.

## Elegir un archivo

Varios comandos piden un archivo con el mismo cuadro: el nombre en una línea y, debajo, los archivos y los
directorios del lugar que se está mirando.

![El cuadro Abrir archivo: una línea para el nombre, los directorios a la izquierda y los archivos a la derecha](shots/file-dialog.svg)

- *Nombre* es el nombre del archivo. Puede escribir una ruta completa. Un nombre con `*` o `?`, o el nombre de un
  directorio, lista esos archivos en lugar de elegir uno.
- *Archivos* lista los archivos que coinciden. Al escribir letras allí se encuentra un nombre que empieza por
  ellas.
- *Directorios* lista los directorios; `Enter` sobre uno entra en él.
- El panel de abajo muestra la ruta, y el tamaño y la fecha del archivo bajo el cursor.
- *Aceptar*, o `Enter` sobre un archivo, lo elige.

`Left` y `Right` se mueven entre las listas y los botones.
