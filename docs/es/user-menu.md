# El menú de usuario y las asociaciones de archivos

## El menú de usuario

`F2` abre un menú con sus propios comandos. Navigator busca un archivo llamado `.navigator-menu.ini` en el
directorio del panel y en cada directorio por encima de él; ese es el menú *local*. Cuando no hay ninguno, usa el
*global*, `menu.ini` en el directorio de configuración de Navigator.

![El menú de usuario que trae Navigator: cuatro comandos y cinco submenús](shots/user-menu.svg)

En el menú, `F2` cambia entre el menú local y el global, y `F4` abre en el editor el que se muestra.
*Opciones > Menú global* y *Menú local* también los editan.

### Escribir un menú

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` es un elemento. Las líneas sangradas debajo de él son más comandos del mismo elemento.
- `[Name]` inicia un submenú, y `[Name/Inner]` uno dentro de él.
- Una línea con solo `-` es un separador.
- `~` delante de una letra la convierte en la tecla rápida del elemento. Un texto que empieza por `F1` a `F12`
  seguido de un espacio se elige con esa tecla.

Estos representan el archivo bajo el cursor en el panel activo:

| Usted escribe | Se convierte en |
|---|---|
| `!` | El nombre sin su extensión |
| `.!` | La extensión, con su punto |
| `!.!` | El nombre completo |
| `!\` | El directorio, terminado en `/` |
| `!/` | El directorio, sin la `/` final |
| `!!` | Un `!` |

Los mismos con `$` en lugar de `!` representan el archivo del otro panel, así que escriba `$$` para un `$` propio.
`%1` es un archivo que lista los nombres marcados del panel activo, y `%2` los del otro panel.

`%3` a `%9` son palabras que se le piden cuando se ejecuta el elemento. Una línea `<Title` da un título a la
pregunta, y `<=text` rellena una respuesta de partida.

Los nombres se entrecomillan para el shell donde hace falta, así que no les ponga comillas. Los comandos se ejecutan
en el shell de la consola, como si los hubiera escrito usted.

## Asociaciones de archivos

Otros cinco archivos del directorio de configuración indican cómo se trata cada tipo de archivo. Cada uno tiene una
sección por máscara de archivo.

| Archivo | Qué decide | Se edita desde |
|---|---|---|
| `extensions.ini` | Qué ejecuta `Enter` para un archivo | *Opciones > Archivo de extensiones* |
| `viewers.ini` | Qué ejecuta `F3` en lugar del visor | *Opciones > Visores* |
| `editors.ini` | Qué ejecuta `F4` en lugar del editor | *Opciones > Editores* |
| `quickrun.ini` | Qué ejecutan `Ctrl+Shift+F1` a `Ctrl+Shift+F10` | *Opciones > Archivo de ejecución rápida* |
| `highlight.ini` | Cómo colorean un archivo el editor y el visor, y las opciones del editor para él | *Opciones > Archivo de resaltado* |

`Alt+F3` usa siempre el visor propio de Navigator. `Alt+F4` usa el programa de `editors.ini` mientras `F4` usa el
editor de Navigator, y al revés; véase [el editor](editor.md#abrir-un-archivo). Cada archivo se escribe con ejemplos la
primera vez que se inicia Navigator. `highlight.ini` se describe en [Resaltado de
sintaxis](editor.md#resaltado-de-sintaxis).
