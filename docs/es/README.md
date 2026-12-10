# Ayuda de Navigator

Navigator es una recreación del gestor de archivos de dos paneles DOS Navigator para terminales modernos. Estas
páginas son su manual: los mismos archivos son los que muestra `F1` dentro de Navigator.

## Primeros pasos

La pantalla tiene una barra de menús arriba, dos [paneles](panels.md) de archivos, una
[línea de comandos](console.md) debajo de ellos y una barra de teclas en la última línea que indica qué hacen las
teclas de función. En un terminal que lo comunica, mantener pulsada `Alt`, `Ctrl` o `Shift` muestra lo que hacen
las teclas con ella pulsada.

| Tecla | Qué hace |
|---|---|
| `Tab` | Pasa de un panel a otro |
| `Enter` | Entra en un directorio o abre un archivo |
| `F3`, `F4` | [Ver](viewer.md) o [editar](editor.md) el archivo |
| `F5`, `F6` | [Copiar, o renombrar y mover](file-operations.md#copiar-y-mover) |
| `F7` | Crea un directorio |
| `F8` | Elimina |
| `F10` | Abre el menú |
| `Ctrl+O` | Muestra la [consola](console.md) detrás de las ventanas |
| `Alt+X` | Sale |
| `F1` | Ayuda sobre lo que está haciendo; consulte [Ayuda sobre la ayuda](help.md) |

Todos los comandos están en los menús, con su tecla al lado. `Alt+Shift+P` encuentra un comando escribiendo parte
de su nombre.

![El menú Archivo abierto bajo la barra de menús, cada comando con su tecla](shots/file-menu.svg)

## Contenido

Archivos y directorios:

- [Paneles](panels.md): desplazarse, vistas, ordenación, marcado, el panel de información, columnas, el filtro,
  buscar archivos y duplicados, archivos de lista
- [Operaciones con archivos](file-operations.md): copiar y mover, renombrar, eliminar, deshacer, atributos,
  enlaces, dividir y unir, UU, sumas de comprobación, conversión de texto, abrir con otra aplicación,
  imprimir
- [Archivos comprimidos](archives.md): los formatos, abrir, comprobar, crear un archivo comprimido y extraer de él
- [Comparar](compare.md): directorios, la ventana Sincronizar, dos archivos
- [Árboles de directorios](trees.md): el árbol junto a un panel, cambiar de directorio, la ventana del árbol
- [Lugares distintos del disco](drives.md): archivos comprimidos, servidores, contenedores, volúmenes, imágenes de
  disco, la Papelera
- [Trabajar como root](as-root.md): hacer aquello para lo que le faltan permisos, y el acceso de root
- [Conexiones](connections.md): el gestor de conexiones, contraseñas, claves de host, reenvíos de puertos,
  conexiones guardadas
- [Marcadores](bookmarks.md): la lista y sus teclas

Ver archivos y modificarlos:

- [El visor](viewer.md): sus teclas, abrir un archivo, páginas, PDF e imágenes, buscar, filtrar líneas, el árbol
  de datos, tablas
- [El editor](editor.md): sus teclas, abrir un archivo, bloques, buscar y reemplazar, ir a una línea, márgenes,
  resaltado de sintaxis
- [Macros](macros.md): teclas grabadas y las macros del editor

Trabajar con Navigator:

- [La línea de comandos y la consola](console.md): ejecutar comandos, ventanas de comandos, los historiales
- [Iniciar Navigator](command-line.md): las opciones del comando `nav`
- [Ventanas](windows.md): pasar de una ventana a otra, dos vistas de un mismo texto, operaciones en segundo plano,
  guardar el escritorio, la lista de ventanas, la paleta de comandos
- [Cuadros de diálogo](dialogs.md): sus teclas y la elección de un archivo
- [Copiar y pegar](clipboard.md): las teclas, las herramientas del portapapeles y lo que hace cada terminal con
  ellas
- [Ajustes](settings.md): todas las páginas de Opciones > Ajustes
- [Teclas y colores](customizing.md): asignación de teclas, los colores de un tema
- [El menú de usuario y las asociaciones de archivos](user-menu.md)
- [Complementos](plugins.md): habilitarlos, deshabilitarlos, instalarlos y eliminarlos, el catálogo, `nav plugin`

Herramientas:

- [La calculadora](calculator.md): sus cuatro caras, expresiones y teclas
- [Utilidades](utilities.md): el entorno, la
  información del sistema, el calendario, la tabla de caracteres, SmartPad, el menú del sistema
- [El juego](game.md): sus teclas, el Top Ten, su configuración

- [Ayuda sobre la ayuda](help.md): ayuda donde se encuentre, y las teclas de esta ventana
