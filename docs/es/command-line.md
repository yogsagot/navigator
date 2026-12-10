# Iniciar Navigator

El comando es `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` y `RIGHT` son los directorios en los que se abren los dos paneles. Con uno, ambos paneles se abren allí; sin
ninguno, ambos se abren en el directorio actual. Cualquiera de ellos puede ser la dirección de un lugar distinto del
disco, como `sftp://user@host/dir` o `trash:///`, o una que añade un [complemento](plugins.md), como `ftp://host/`; véase
[Lugares distintos del disco](drives.md).

Una opción dada en la línea de comandos vale solo para esa sesión. Prevalece sobre los [ajustes](settings.md) y
nunca se escribe en ellos.

## Archivos y lugares

| Opción | Qué hace |
|---|---|
| `-e FILE`, `--edit FILE` | Abre el archivo en el [editor](editor.md) al inicio. Indíquela más de una vez para más archivos. Un nombre que aún no existe se crea al guardar |
| `--config PATH` | Lee y guarda los ajustes en un archivo distinto de `~/.config/navigator/navigator.ini` |
| `--database PATH` | Guarda los historiales y los marcadores en un archivo distinto de `~/.local/state/navigator/navigator.db` |
| `--version` | Muestra la versión y qué copia de Navigator está instalada, y termina |

Los archivos que están junto a `navigator.ini` -- el [menú de usuario y las asociaciones de archivos](user-menu.md),
las asignaciones de teclas, las paletas -- no se mueven con `--config`: permanecen en `~/.config/navigator`.

## Colores y caracteres

| Opción | Qué hace |
|---|---|
| `--theme NAME` | Usa otro esquema de colores |
| `--list-themes` | Muestra los nombres de los esquemas de colores, y termina |
| `--palette dos` | Muestra cada color como lo mostraba la tarjeta VGA de DOS Navigator, sea cual sea el esquema de colores propio del terminal |
| `--palette terminal` | Deja los dieciséis colores al esquema de colores propio del terminal |
| `--reprogram-palette` | Fija los dieciséis colores del terminal a los de DOS mientras Navigator se ejecuta, para un terminal al que no se le pueden dar colores de otra forma |
| `--colors DEPTH` | Cuántos colores muestra el terminal: `mono`, `8`, `16`, `256` o `truecolor`. `auto` se guía por `$COLORTERM` y `$TERM` |
| `--glyphs SET` | Qué caracteres dibuja la fuente del terminal: `ascii` dibuja los marcos con `+` y `-`, `unicode` dibuja recuadros, `nerd` añade un icono junto a cada nombre de archivo para una Nerd Font. `auto` lo adivina |
| `--marks LOOK` | El aspecto de las casillas y los botones de opción: `dos` es `[X]` y `(•)`, `brackets` es `[✓]` y `(●)`, `boxes` no lleva corchetes |
| `--charset NAME` | El juego de caracteres de un terminal que no es UTF-8, como `koi8-r`, `cp866` o `iso8859-2`. Sin ella se usa el de la configuración regional |
| `--graphics HOW` | Cómo dibuja el visor una imagen: `kitty`, `sixel`, o `none` para mostrar sus bytes. Sin ella se pregunta al terminal |
| `--no-dim-modal` | Deja lo que está detrás de un cuadro de diálogo a todo color, en lugar de atenuado; `--dim-modal` lo vuelve a activar |

[Teclas y colores](customizing.md#colores) explica más sobre los temas.

## Idioma y dirección

| Opción | Qué hace |
|---|---|
| `--language CODE` | El idioma de los textos y los mensajes, como `lv`, `ru`, `ja` o `en`. Sin ella se usa el *Idioma* de los ajustes, o si no `$LANG` |
| `--direction auto` | Refleja la pantalla cuando el idioma se escribe de derecha a izquierda, como el hebreo o el árabe. Sin la opción se usa la *Dirección texto* de los ajustes, que empieza con este valor |
| `--direction rtl` | Refleja la pantalla sea cual sea el idioma, para que se lea de derecha a izquierda |
| `--direction ltr` | No refleja nunca la pantalla |
| `--bidi app` | Navigator dispone por sí mismo el texto de derecha a izquierda antes de enviarlo. Sin la opción se reconoce el terminal y se elige la forma correcta |
| `--bidi words` | Cada palabra de derecha a izquierda se envía invertida, para un terminal como kitty que la vuelve a dar la vuelta |

Las mismas opciones están en la página [Interfaz](settings.md#interfaz) de los ajustes.

## Cuando algo sale mal

| Opción | Qué hace |
|---|---|
| `--on-error dialog` | Un error inesperado muestra un cuadro con sus detalles, y se puede continuar |
| `--on-error crash` | Un error inesperado cierra Navigator y muestra sus detalles |

En ambos casos el error se añade a `errors.log`, junto a la base de datos: en `~/.local/state/navigator`, o en el
directorio que indique `--database`. La página [Sistema](settings.md#sistema) de los ajustes tiene la misma opción.

## Dentro de Navigator

Escribir `nav` en la propia línea de comandos de Navigator no inicia una segunda copia: indica que Navigator ya se
está ejecutando y que `Ctrl+O` vuelve a él.
