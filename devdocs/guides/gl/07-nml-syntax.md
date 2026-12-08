<!-- source: a4f4642c6a46 -->
# A linguaxe `.nml`

Un documento `.nml` declara unha clase de widget: as súas propiedades, os seus fillos e como se colocan, e reaccións
dunha liña aos eventos. A compilación convérteo en Python (vexa [Compoñentes](08-components.md)). A sintaxe baséase
na sangría, como a de Kivy; o modelo é o de QML: unha árbore de widgets cuxos valores de propiedade son expresións
que se manteñen actualizadas.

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

De arriba abaixo: as importacións de Python, un comentario de documentación `#:`, o bloque raíz que nomea a clase e
a súa base, unha propiedade declarada, tres liñas que dan valor a propiedades que declara a base, e despois tres
fillos, cada un nun bloque propio.

## Regras léxicas

- Os bloques fanse coa sangría, con espazos. Un tabulador é un erro.
- Unha liña que remata en `:` sen nada despois abre un bloque.
- Unha liña lóxica só continúa mentres hai un paréntese aberto, como en Python.
- `#` só comeza un comentario cando lle segue un espazo, o final da liña ou `:`, así que `#1e1e2e` nun bloque
  `style:` é unha cor.
- As liñas `#:` xusto enriba dunha declaración, dunha liña de propiedade ou dun fillo son a súa documentación. O
  xerador cópiaas no Python que escribe.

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

## As importacións e o bloque raíz

Un documento nomea os seus tipos con liñas `from ... import ...` normais de Python, que se copian tal cal no módulo
xerado. `import *` e `from __future__` rexéitanse.

A cabeceira do bloque raíz nomea a clase. `Name(Base):` deriva dunha clase importada; un `Name:` só deriva de
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- O bloque raíz non leva `id`: en todas as expresións é `root`.
- Escriba `Banner:` só, nunca `Banner(Widget):`; unha base con nome ten que estar importada.
- O tipo dun fillo ten que poder construírse sen argumentos: un bloque fillo compílase como `Type(parent=self)`.

## Fillos e ids

Unha cabeceira en maiúscula dentro dun bloque é un widget fillo. Un `id` convérteo nun atributo da raíz, accesible
desde todas as expresións do documento e desde a metade en Python.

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

- Un id é único no documento e non pode ocultar unha propiedade da raíz (`name` é `Widget.name`, así que se
  rexeita).
- En Python o fillo é `prompt.query`.

## Liñas de propiedade

`name: expression` dálle valor a unha propiedade. Unha expresión que le algo reactivo convértese nunha
**vinculación**: avalíase de novo sempre que cambia o que leu.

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

Os nomes dunha expresión resólvense nesta orde:

| Nome | Significa |
|---|---|
| `self` | o widget no que está a liña |
| `parent` | o pai dese widget |
| `root` | o compoñente que declara o documento |
| unha propiedade do propio widget (`width`, `text`) | esa propiedade |
| un `id` | ese fillo da raíz |
| calquera outra cousa | un global: unha función integrada ou unha importación |

Un nome só significa primeiro a propiedade do propio widget: baixo un `Label`, `text` é o texto da etiqueta aínda que
haxa un `id: text`. Escriba `root.text` para chegar ao fillo.

Unha liña que non le nada reactivo é unha asignación simple (`width: 11`). Unha liña que le un módulo ou obxecto
importado (`SETTINGS.interface.clock`) vincúlase, xa que iso pode cambiar.

## Asignar unha vez: `name = expression`

`=` en vez de `:` avalía a expresión unha soa vez, mentres se constrúe o widget, e asigna o resultado. Úseo para unha
propiedade que o propio widget cambia despois (o camiño dun panel, o rectángulo dunha xanela), cousa que unha
vinculación prohibiría.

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

Asignar sobre unha vinculación activa lanza unha excepción, así que o que navega por unha propiedade non debe
vinculala.

## Declaracións

Cinco liñas de directiva declaran cousas na clase da raíz. Todas son liñas do bloque raíz.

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

- Os valores de `property` son expresións; o tipo dedúcese do valor por defecto.
- Os valores de `style_property` son valores de folla de estilos, non Python: `auto | none`, `0`, `true`.
- Os destinos de `alias` son `id.attribute`, dun só nivel. Unha vinculación asignada a través dun alias avalíase
  respecto do widget que define o alias.
- `class` ten que nomear un atributo que a base xa ten, e o seu valor só pode usar as importacións.
- `event Submitted` dálle á clase unha entrada en `emits` e un nome de manexador, `on_submitted`. Un evento que emite
  a metade en Python declárase en Python, nunca nos dous sitios.

## Manexadores

`on_<event>: statement` nun widget é un manexador dunha liña. O seu único argumento é `event`; sempre consume o
evento. Permítese `await`.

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

- Unha liña só pode manexar un evento que emite a clase do widget (`Button` emite `ClickEvent`, polo tanto
  `on_click`).
- Calquera cousa máis longa ca unha instrución é un método na metade en Python, ao que chama a liña.
- Para abrir unha caixa de diálogo desde un manexador, pásella a `spawn`:
  `on_click: root.spawn(root.edit_link())`. Nunca agarde por unha caixa de diálogo dentro dun manexador.

Todo fillo con `id` recibe tamén un método `on_<id>_<event>` por cada evento que emite a súa clase. O xerado non fai
nada; sobrescríbao na metade en Python:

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

Unha liña `on_click:` explícita nese fillo substitúe a ruta por `on_browse_click`.

## A forma en liña dun fillo

A cabeceira dun fillo pode levar as súas propiedades como argumentos con nome. Cada un convértese na liña de
propiedade que representa, así que o resultado é o mesmo ca coa forma de bloque. Aínda pode seguir un corpo.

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

Non se permiten na cabeceira: `id=`, `on_*=` e os bloques (`style`, `keys`, `anchors`, `when`). O bloque raíz non ten
forma en liña.

## `style:`

Un bloque `style:` en calquera widget é un conxunto de declaracións de folla de estilos só para ese widget.
Compróbase no momento da compilación; as `$variables` resólvense cando se executa o programa. Vexa
[Follas de estilos](06-stylesheets.md).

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

Só na raíz: a táboa de teclas do compoñente, de especificación de tecla a orde.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` é un acorde: dúas teclas seguidas. Vexa [Eventos, ordes e teclas](05-events-commands-keys.md).

## `commands:`

Só na raíz: as ordes que manexa este compoñente, unha instrución cada unha. As liñas `enabled:` e `checked:` baixo
unha orde din cando se pode executar e se un menú a marca.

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

Cada liña compílase no método ao que se entrega a orde (`on_zoom_window`, `on_clear`). Un manexador que necesita
máis dunha instrución, ou que ten que rexeitar a orde, queda en Python.

## `anchors:`

Onde está un widget, dito como bordos. A compilación convérteos en vinculacións de `x`/`y`/`width`/`height`.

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
| `left`, `top` | separación desde o bordo inicial do pai |
| `right`, `bottom` | separación desde o bordo final do pai; soas, o widget mantén o seu tamaño |
| `after: id + gap`, `below: id + gap` | esa distancia máis alá do bordo final dun irmán |
| `before: id + gap`, `above: id + gap` | esa distancia antes do bordo inicial dun irmán |
| un inicio e un final no mesmo eixe | estirar entre eles |
| `fill: N` | as catro separacións |
| `center: horizontal`, `vertical`, `both` | centrado no pai |

Un lado ancorado non se pode escribir tamén como liña de propiedade. Os fillos dunha disposición (layout) colócaos a
disposición e non levan áncoras.

## Bloques `when`

`when CONDITION:` contén liñas de propiedade (e como moito un bloque `anchors:`) que substitúen as do propio widget
mentres se cumpre a condición. Cada liña que substitúe ten que estar escrita tamén fóra del.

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

Con varios bloques `when`, gaña o primeiro cuxa condición se cumpre.

## Nomes reservados

- `self`, `root`, `parent` e `event` significan algo en todas as expresións; ningún id, propiedade nin importación
  pode usalos.
- `when` é unha palabra clave; ningunha propiedade nin id pode chamarse así.
- Todo o que o xerador escribe para si mesmo comeza por `_`, así que calquera outro nome está libre.

## Os textos tradúcense

Un literal de cadea dado a `text`, `title`, `label_text`, `items` ou `prompt` tradúcese automaticamente e segue un
cambio de idioma. As cadeas doutras propiedades (`key:`, `history_id:`) son nomes e quedan como están escritas. Vexa
[Tradución e texto de dereita a esquerda](13-i18n.md).
