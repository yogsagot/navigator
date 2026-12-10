# Árboles de directorios

Un árbol muestra los directorios con los que contienen sangrados debajo de ellos.

| Tecla | Qué hace |
|---|---|
| `Up`, `Down` | Mueven el cursor |
| `Right` | Abre el directorio y entra en él |
| `Left` | Va al directorio que lo contiene |
| `+`, `-` o `Space` | Abre o cierra el directorio |
| `*` | Abre todos los directorios |
| `Enter` | Elige el directorio |
| `Ctrl+S` | Busca: escriba el comienzo de un nombre; `/` continúa dentro del directorio encontrado |

Un árbol muestra los directorios ocultos cuando el panel los muestra (`Ctrl+H`).

## El árbol junto a un panel

`Ctrl+T` pone un árbol en lugar del panel que no está activo. El árbol sigue al panel activo, y el panel lo sigue a
él: detener el cursor sobre un directorio del árbol muestra ese directorio en el panel. Con *Cambio de directorio
auto* desmarcado en la página [Paneles](settings.md#paneles) de los ajustes, solo lo hace `Enter`.

![El árbol de directorios en lugar de un panel, con la ruta del directorio y sus archivos contados debajo](shots/tree-panel.svg)

## Cambiar de directorio

`Alt+T` abre un árbol en un cuadro para elegir el directorio del panel activo. *Crear dir* crea un directorio bajo
el cursor, y *Releer* vuelve a leer el árbol.

![El cuadro Elegir directorio: el árbol a la izquierda con el cursor sobre src, y sus botones a la derecha](shots/change-directory.svg)

## La ventana del árbol

![La ventana Árbol de directorios: los directorios del proyecto, src abierto y bajo el cursor, y abajo el número de archivos que contiene y su tamaño](shots/tree-window.svg)

*Disco > Árbol de directorios* abre el árbol en una ventana propia en el escritorio, que permanece abierta mientras
trabaja en otro sitio. `Enter` sobre un directorio lleva allí el panel activo del gestor de archivos activo. La
ventana tiene su propio menú *Árbol*, con *Releer* (`Ctrl+R`), *Búsqueda rápida* (`Ctrl+S`) y *Cerrar*; `Esc`
también la cierra.
