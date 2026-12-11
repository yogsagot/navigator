# Servidores de lenguaje

Un servidor de lenguaje es un programa que entiende un lenguaje -- Python, C, Rust, Go, TypeScript y otros -- y
dice qué está mal en un texto mientras se escribe. Con *Editor > Opciones > Servidor de lenguaje* activado, el
editor abre el texto en el servidor correspondiente a su tipo de archivo, le envía lo que se escribe y subraya lo
que el servidor notifica. Con *Números de línea* activado, una marca junto al número señala la línea: un error, una
advertencia o una nota.

El servidor también conoce los nombres del texto: dónde se define cada uno, dónde se usa y qué es.

| Tecla | Qué hace |
|---|---|
| `Alt+Down` | Ir al siguiente problema, volviendo al primero al final; su mensaje se muestra de paso |
| `Alt+Up` | Ir al anterior |
| `F12` | Ir a donde se define el nombre que está en el cursor, abriendo su archivo si es otro -- en un proyecto (complemento *projects*), en una pestaña de la ventana del proyecto; si hay varios lugares, se ofrecen en un cuadro |
| `Shift+F12` | Todos los lugares donde se usa el nombre que está en el cursor, en un cuadro; elija uno para ir a él |
| `Ctrl+Alt+Left` | Volver a donde se estaba antes del último `F12` o referencia; de nuevo para el anterior |
| `Ctrl+Shift+I` | Lo que dice el servidor sobre el nombre que está en el cursor -- su tipo, su documentación -- junto a él, hasta la siguiente tecla |
| `Ctrl+Space` | Los nombres que pueden ir en el cursor, en un cuadro debajo; al escribir se acota la lista, `Enter` pone el elegido en lugar del nombre empezado. Si solo hay uno, se inserta enseguida |
| `Ctrl+Shift+Space` | La llamada en la que está el cursor: sus parámetros, con el que se está escribiendo destacado |
| `Ctrl+Alt+L` | Disponer el texto como lo hace el servidor: sangrías, espacios, saltos de línea. Con un bloque marcado, solo sus líneas, si el servidor puede |
| `Shift+F6` | Renombrar el nombre que está en el cursor: pide el nombre nuevo y lo cambia en todos los lugares donde se usa |
| `Alt+Enter` | Lo que el servidor ofrece hacer aquí -- corregir el problema que está bajo el cursor, ordenar las importaciones -- en un cuadro; elija una opción para hacerla |

Lo que estos comandos cambian se cambia en el editor, nunca directamente en el disco: un archivo al que llega el
cambio y que no está abierto se abre en una ventana propia, con el texto cambiado y sin guardar, para que pueda
revisarlo y guardarlo -- o deshacerlo allí, un paso por cada archivo. Una finalización que necesita una importación
la trae también, en el mismo paso de deshacer.

Parte de ello llega solo mientras se escribe: tras un `.` se abre el cuadro de nombres, y tras un `(` los
parámetros de la llamada se muestran junto al cursor y le siguen de uno al siguiente a medida que se escriben las
comas -- qué caracteres hacen esto lo decide el servidor.

Todos ellos están en *Editor > Servidor de lenguaje* y, con un clic derecho en el texto, en *Herramientas del
servidor de lenguaje*, junto con *Problemas* (`Ctrl+Alt+P`), que enumera todos los problemas en un cuadro para
elegir uno. Dejar el ratón sobre una palabra subrayada también muestra su mensaje. `Ctrl+Shift+I` y
`Ctrl+Shift+Space` solo llegan a Navigator en un terminal que habla el protocolo de teclado de kitty; en los demás,
use el menú.

La opción está desactivada en un editor nuevo; *Servidor de lenguaje* en *Opciones > Ajustes > Servidor de lenguaje*
la activa para todos. Qué servidor se ejecuta para cada archivo lo dice `lsp.ini`, junto a `navigator.ini`, que abre
*Opciones > Archivo de servidores de lenguaje*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada sección es una [máscara de archivos](../panels.md#máscaras-de-archivos); la primera que coincide con el archivo elige el
  servidor.
- `command` es la línea de comandos del servidor. Vacío, o `none`, significa que no hay servidor para esos archivos.
- `language` es el nombre del lenguaje tal como lo conocen los servidores.
- `roots` nombra los archivos o carpetas que señalan la carpeta superior de un proyecto, buscados desde la carpeta
  del archivo hacia arriba. Un servidor se inicia una vez por proyecto, lo comparten todos sus archivos y se detiene
  un minuto después de cerrarse su último archivo.

El archivo enumera los servidores habituales: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` y `jdtls`. No forman parte de Navigator:
instale los que quiera. Si uno no está instalado, se avisa una vez, cuando un archivo lo pide por primera vez. Solo
los archivos del disco se abren en un servidor; un archivo en una unidad remota o en un archivo comprimido se edita
como antes.
