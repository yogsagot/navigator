<!-- source: a4f4642c6a46 -->
# El lenguaje `.nml`

Un documento `.nml` declara una clase de widget: sus propiedades, sus hijos y cómo se colocan, y reacciones de una
línea a los eventos. La compilación lo convierte en Python (véase [Componentes](08-components.md)). La sintaxis se
basa en la sangría, como la de Kivy; el modelo es el de QML: un árbol de widgets cuyos valores de propiedad son
expresiones que se mantienen al día.

## Un documento completo

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

De arriba abajo: importaciones de Python, un comentario de documentación `#:`, el bloque raíz que nombra la clase y su
base, una propiedad declarada, tres líneas que asignan propiedades que declara la base y, después, tres hijos, cada
uno en un bloque propio.

## Reglas léxicas

- Los bloques se forman con sangría, con espacios. Un tabulador es un error.
- Una línea que termina en `:` sin nada detrás abre un bloque.
- Una línea lógica continúa solo mientras haya un paréntesis o corchete abierto, como en Python.
- `#` inicia un comentario solo cuando le sigue un espacio, el fin de línea o `:`, así que `#1e1e2e` en un bloque
  `style:` es un color.
- Las líneas `#:` situadas justo encima de una declaración, una línea de propiedad o un hijo son su documentación. El
  generador las copia en el Python que escribe.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importaciones y el bloque raíz

Un documento nombra sus tipos con líneas `from ... import ...` normales de Python, que se copian tal cual en el
módulo generado. `import *` y `from __future__` se rechazan.

La cabecera del bloque raíz nombra la clase. `Name(Base):` deriva de una clase importada; un `Name:` sin más deriva
de [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- El bloque raíz no lleva `id`: es `root` en todas las expresiones.
- Escriba `Banner:` sin más, nunca `Banner(Widget):`; una base con nombre debe importarse.
- El tipo de un hijo debe poder construirse sin argumentos: un bloque hijo se compila como `Type(parent=self)`.

## Hijos e ids

Una cabecera en mayúscula dentro de un bloque es un widget hijo. Un `id` lo convierte en un atributo de la raíz,
accesible desde todas las expresiones del documento y desde la mitad en Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Un id es único en el documento y no debe ocultar una propiedad de la raíz (`name` es `Widget.name`, así que se
  rechaza).
- En Python, el hijo es `prompt.query`.

## Líneas de propiedad

`name: expression` asigna una propiedad. Una expresión que lee algo reactivo se convierte en un **enlace (binding)**:
se evalúa de nuevo cada vez que cambia lo que leyó.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Los nombres de una expresión se resuelven en este orden:

| Nombre | Significa |
|---|---|
| `self` | el widget en el que está la línea |
| `parent` | el padre de ese widget |
| `root` | el componente que declara el documento |
| una propiedad del propio widget (`width`, `text`) | esa propiedad |
| un `id` | ese hijo de la raíz |
| cualquier otra cosa | un global: una función integrada o una importación |

Un nombre sin más designa primero la propiedad del propio widget: dentro de un `Label`, `text` es el texto de la
etiqueta aunque exista un `id: text`. Escriba `root.text` para llegar al hijo.

Una línea que no lee nada reactivo es una asignación simple (`width: 11`). Una línea que lee un módulo u objeto
importado (`SETTINGS.interface.clock`) queda enlazada, ya que eso puede cambiar.

## Asignar una vez: `name = expression`

`=` en lugar de `:` evalúa la expresión una sola vez, mientras se construye el widget, y asigna el resultado. Úselo
para una propiedad que el propio widget cambia más tarde (la ruta de un panel, el rectángulo de una ventana), algo que
un enlace prohibiría.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Asignar sobre un enlace activo lanza una excepción, así que nada que navegue por una propiedad debe enlazarla.

## Declaraciones

Cinco líneas de directiva declaran cosas en la clase de la raíz. Todas son líneas del bloque raíz.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Los valores de `property` son expresiones; el tipo se deduce del valor predeterminado.
- Los valores de `style_property` son valores de hoja de estilos, no Python: `auto | none`, `0`, `true`.
- Los destinos de `alias` son `id.attribute`, de un solo nivel. Un enlace asignado a través de un alias se evalúa
  respecto al widget que define el alias.
- `class` debe nombrar un atributo que la base ya tiene, y su valor solo puede usar las importaciones.
- `event Submitted` da a la clase una entrada en `emits` y un nombre de manejador, `on_submitted`. Un evento que emite
  la mitad en Python se declara en Python, nunca en ambas.

## Manejadores

`on_<event>: statement` en un widget es un manejador de una línea. Su único argumento es `event`; siempre consume el
evento. Se permite `await`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Una línea solo puede manejar un evento que emite la clase del widget (`Button` emite `ClickEvent`, de ahí
  `on_click`).
- Todo lo que ocupe más de una sentencia es un método de la mitad en Python, al que llama la línea.
- Para abrir un cuadro de diálogo desde un manejador, páselo a `spawn`: `on_click: root.spawn(root.edit_link())`.
  Nunca espere a un diálogo dentro de un manejador.

Todo hijo con un `id` recibe además un método `on_<id>_<event>` para cada evento que emite su clase. El generado no
hace nada; redefínalo en la mitad en Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Una línea `on_click:` explícita en ese hijo sustituye la ruta `on_browse_click`.

## La forma de hijo en línea

La cabecera de un hijo puede llevar sus propiedades como argumentos con nombre. Cada uno se convierte en la línea de
propiedad que representa, así que el resultado es el mismo que con la forma de bloque. Aún puede seguir un cuerpo.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

No se permiten en la cabecera: `id=`, `on_*=` ni los bloques (`style`, `keys`, `anchors`, `when`). El bloque raíz no
tiene forma en línea.

## `style:`

Un bloque `style:` en cualquier widget es un conjunto de declaraciones de hoja de estilos solo para ese widget. Se
comprueba en la compilación; las `$variables` se resuelven cuando se ejecuta el programa. Véase
[Hojas de estilos](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Solo en la raíz: la tabla de teclas del componente, de especificación de tecla a comando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` es un acorde: dos teclas seguidas. Véase [Eventos, comandos y teclas](05-events-commands-keys.md).

## `commands:`

Solo en la raíz: los comandos que maneja este componente, una sentencia cada uno. Las líneas `enabled:` y `checked:`
bajo un comando dicen cuándo puede ejecutarse y si un menú lo marca.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Cada línea se compila como el método al que se entrega el comando (`on_zoom_window`, `on_clear`). Un manejador que
necesita más de una sentencia, o que debe rechazar el comando, se queda en Python.

## `anchors:`

Dónde se sitúa un widget, expresado mediante bordes. La compilación los convierte en enlaces de
`x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Clave | Significa |
|---|---|
| `left`, `top` | margen desde el borde inicial del padre |
| `right`, `bottom` | margen desde el borde final del padre; si va solo, el widget conserva su tamaño |
| `after: id + gap`, `below: id + gap` | esa distancia más allá del borde final de un hermano |
| `before: id + gap`, `above: id + gap` | esa distancia antes del borde inicial de un hermano |
| un inicio y un final en un mismo eje | se estira entre ambos |
| `fill: N` | los cuatro márgenes |
| `center: horizontal`, `vertical`, `both` | centrado en el padre |

Un lado anclado no puede escribirse además como línea de propiedad. Los hijos de una disposición (layout) los coloca
la disposición y no llevan anclajes.

## Bloques `when`

`when CONDITION:` contiene líneas de propiedad (y como mucho un bloque `anchors:`) que sustituyen a las del propio
widget mientras se cumple la condición. Cada línea que sustituye debe escribirse también fuera de él.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Con varios bloques `when`, gana el primero cuya condición se cumple.

## Nombres reservados

- `self`, `root`, `parent` y `event` significan algo en todas las expresiones; ningún id, propiedad o importación
  puede usarlos.
- `when` es una palabra clave; ninguna propiedad ni id puede llamarse así.
- Todo lo que el generador escribe para sí mismo empieza por `_`, así que cualquier otro nombre está libre.

## Los textos se traducen

Un literal de cadena dado a `text`, `title`, `label_text`, `items` o `prompt` se traduce automáticamente y sigue los
cambios de idioma. Las cadenas de otras propiedades (`key:`, `history_id:`) son nombres y se quedan como están
escritas. Véase [Traducción y texto de derecha a izquierda](13-i18n.md).
