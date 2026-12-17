# Binarios

El complemento binaries muestra qué es un ejecutable o una biblioteca. `F3` sobre uno lo abre como un árbol, igual que
`F3` muestra los datos de un archivo JSON: abra una rama con `Enter` o `Right`, busque con `F7`, copie un valor con
`Ctrl+Shift+C`. `Shift+F3` pasa a los bytes del archivo, y `Alt+F3` muestra los bytes desde el principio.

Un archivo se reconoce por sus primeros bytes, no por su nombre, así que también se abre un programa sin extensión:

| Tipo | De dónde procede |
|---|---|
| ELF | Linux, los BSD y la mayoría de los demás sistemas Unix: programas, bibliotecas `.so`, objetos `.o`, módulos del núcleo |
| PE | Windows y EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS e iOS, incluidos los archivos universales que contienen varias arquitecturas |

## Qué contiene el árbol

- **Archivo**: la ruta, el tamaño y el tipo.
- **Cabecera**: 32 o 64 bits, el orden de bytes, el procesador, el tipo (programa, biblioteca, objeto), el punto de
  entrada. En ELF, el intérprete del programa (el enlazador dinámico).
- **Cabeceras de programa**, **Secciones** (ELF, PE), **Órdenes de carga** y **Segmentos** (Mach-O): dónde está cada
  parte en el archivo y en la memoria.
- **Dinámica** (ELF): las bibliotecas que necesita, su propio soname y sus rutas de ejecución.
- **Bibliotecas necesarias**: cada biblioteca que carga, y dónde se encontraría en este equipo, o *no encontrada*. En
  ELF es lo que haría el enlazador dinámico: las rutas de ejecución, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` y los
  directorios predeterminados, aceptando solo una biblioteca del mismo procesador y tamaño. **Todas las bibliotecas
  cargadas** sigue también las necesidades de las propias bibliotecas, como hace `ldd`, sin ejecutar nada. Para un
  archivo de Windows solo se busca en su propio directorio.
- **Símbolos**, **Símbolos dinámicos** (ELF, Mach-O), **Importaciones** y **Exportaciones** (PE): cada nombre, su tipo y
  su dirección, o *sin definir* cuando lo proporciona otra biblioteca.
- **Cadenas**: los fragmentos de texto legible del archivo, tal como los encuentra `strings`, cada uno bajo su
  desplazamiento.
- **Problemas**: lo que no se pudo leer, cuando el archivo está dañado o truncado. Lo que sí se pudo leer se muestra
  igualmente.

Un archivo grande se lee bajo un cuadro *Leyendo archivo*, que `Esc` cancela. Solo los archivos del disco se leen así;
en otra unidad `F3` muestra los bytes.

El menú contextual (clic derecho) de un panel tiene, bajo *Complementos*, *Información binaria* sobre un archivo
ejecutable o una biblioteca, que abre el árbol incluso cuando `F3` está configurado para mostrar los bytes.

## Ajustes

`Opciones > Ajustes > Binarios`:

| Ajuste | Qué hace |
|---|---|
| *F3 abre la información de un ejecutable* | Desactivado, `F3` muestra los bytes de un binario como los de cualquier archivo; el menú contextual (bajo *Complementos*) sigue abriendo el árbol |
| *Cadena más corta* | El mínimo de caracteres seguidos que cuenta como cadena (6 al principio) |
| *Máximo de cadenas listadas* | El máximo de cadenas que contiene el árbol (50000 al principio); 0 no lista ninguna y lee más rápido |
