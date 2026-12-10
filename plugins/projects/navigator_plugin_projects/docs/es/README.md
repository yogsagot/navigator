# Proyectos

![Un proyecto: el árbol de su carpeta a la izquierda, dos archivos en pestañas y el texto del segundo](shots/project.svg)

*Archivo > Proyectos > Abrir* elige una carpeta en un [árbol](../trees.md#cambiar-de-directorio) y la abre como proyecto: una
ventana del editor con los archivos de la carpeta en un árbol a la izquierda y una pestaña por cada archivo abierto
encima del texto. La carpeta puede estar en el disco o en cualquier lugar al que llegue un panel, como un servidor
SFTP, un archivo comprimido o un contenedor; un archivo de otra unidad se trae y se devuelve al guardarlo, como hace
`F4` allí.

| Tecla o ratón | Qué hace |
|---|---|
| `Enter` o un doble clic en un archivo del árbol | Abrirlo en una pestaña, o traer su pestaña al frente |
| `Enter` en un directorio, `+`, `-` | Abrir o cerrar la rama |
| `Alt+F1` | Pasar del árbol al texto y viceversa |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestaña siguiente, la anterior |
| Un clic en una pestaña | Mostrar su archivo |
| Un clic en la `×` de una pestaña | Cerrarla; pregunta antes si el texto se ha modificado |
| Arrastrar una pestaña | Moverla a lo largo de la tira |
| Un clic derecho en una pestaña | *Cerrar*, *Cerrar todo*, *Cerrar las demás* |
| Arrastrar la línea entre el árbol y el texto | Ensanchar o estrechar el árbol; un doble clic lo devuelve a su sitio |
| `Ctrl+R`, `Ctrl+H` en el árbol | Volver a leer el árbol; mostrar u ocultar los archivos que empiezan por punto |

Cada pestaña conserva su propio cursor, bloque, marcadores y deshacer, y `F2`, la búsqueda y el menú *Editor*
actúan sobre la pestaña mostrada. `Ctrl+F2` guarda todas las pestañas modificadas. Al cerrar la ventana se pregunta
por cada archivo modificado, uno tras otro.

*Archivo > Proyectos > Lista* enumera los proyectos abiertos antes, los más recientes primero, igual que la lista de
archivos editados anteriormente (`Space` fija uno, `Delete` lo olvida). Un proyecto se vuelve a abrir tal como se
dejó: sus pestañas, la que se mostraba, la posición en cada archivo, el ancho del árbol y sus ramas abiertas. Los
cinco últimos proyectos abiertos también aparecen al final del propio menú *Proyectos*, numerados del `1` al `5`.
