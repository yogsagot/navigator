# Macros

Navigator tiene dos tipos de macro: teclas que se graban y se reproducen en cualquier lugar, y macros escritas en un
archivo para el editor.

## Macros de teclas

Una macro de teclas es una grabación de lo que se teclea. Hay nueve, numeradas del 1 al 9, y se conservan de una
sesión a la siguiente.

| Tecla | Qué hace |
|---|---|
| `Ctrl+J` `R` `1` a `9` | Empieza a grabar en esa macro |
| `Ctrl+J` `R` y cualquier dígito, mientras se graba | Detiene la grabación |
| `Ctrl+J` `1` a `9` | Reproduce esa macro |

Pulse las teclas una tras otra: `Ctrl+J`, después `R` y después el dígito. Mientras se graba una macro, se muestra
`>MACRO<` junto al reloj.

Se graba todo lo que teclee, y también lo que pegue, en cualquier ventana o cuadro de diálogo. La grabación no se
puede iniciar ni detener mientras hay un cuadro de diálogo abierto, así que abra el cuadro después de empezar y
ciérrelo antes de detener.

Mientras se ejecuta un programa en la consola o en una ventana de comandos, `Ctrl+J` va al programa.

## Macros del editor

Una macro del editor es una lista de comandos del editor con un nombre. `Ctrl+J` `0` en el [editor](editor.md)
muestra la lista de macros del archivo que se está editando y reproduce la que elija.

Las macros están en `macros.ini`, que abre *Opciones > Configuración > Archivo de macros*. Una sección indica los
archivos a los que se aplican sus macros, con máscaras separadas por `;`. La sección `[*]` es para todos los
archivos.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Cada línea de una macro es una de estas:

| Línea | Qué hace |
|---|---|
| `PRINT 'text', n` | Escribe el texto `n` veces; `n` puede omitirse |
| `GOTOXY x, y` | Lleva el cursor a la columna `x` de la línea `y`, ambas contadas desde 0 |
| `GOTOX x`, `GOTOY y` | Va solo a la columna, o solo a la línea |
| `MARK n`, `GOTO n` | Pone el marcador `n`, del 1 al 9, o va a él |
| `Command, n` | Ejecuta un comando del editor `n` veces |

En `PRINT`, el texto se escribe entre comillas simples, y `''` dentro de ellas es una comilla. Fuera de las
comillas, `^M` es un carácter de control, aquí `Enter`, y `#13` es un carácter dado por su código.

Un comando se escribe con el nombre que le da DOS Navigator, como `WordLeft`, `MoveUp` o `DelChar`, o con su nombre
en `keybindings.ini`, como `word_left`. Un nombre desconocido se omite, y se le indica cuál.

Una línea que empieza por `;` es un comentario.
