<!-- source: a4f4642c6a46 -->
# El llenguatge `.nml`

Un document `.nml` declara una classe de giny: les seves propietats, els seus fills i com es col·loquen, i reaccions
d'una línia als esdeveniments. La construcció el converteix en Python (vegeu [Components](08-components.md)). La
sintaxi es basa en el sagnat, com la de Kivy; el model és el de QML: un arbre de ginys els valors de propietat dels
quals són expressions que es mantenen al dia.

## Un document sencer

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

De dalt a baix: importacions de Python, un comentari de documentació `#:`, el bloc arrel que anomena la classe i la
seva base, una propietat declarada, tres línies que assignen propietats que declara la base, i després tres fills,
cadascun en un bloc propi.

## Regles lèxiques

- Els blocs es fan amb sagnat, amb espais. Un tabulador és un error.
- Una línia acabada en `:` sense res més obre un bloc.
- Una línia lògica només continua mentre hi ha un parèntesi obert, com a Python.
- `#` només comença un comentari quan el segueix un espai, el final de la línia o `:`, de manera que `#1e1e2e` en un
  bloc `style:` és un color.
- Les línies `#:` just a sobre d'una declaració, d'una línia de propietat o d'un fill en són la documentació. El
  generador les copia al Python que escriu.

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

## Importacions i el bloc arrel

Un document anomena els seus tipus amb línies Python normals `from ... import ...`, copiades literalment al mòdul
generat. `import *` i `from __future__` es rebutgen.

La capçalera del bloc arrel anomena la classe. `Name(Base):` deriva d'una classe importada; un `Name:` sol deriva de
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- El bloc arrel no pren cap `id`: és `root` a totes les expressions.
- Escriviu un `Banner:` sol, mai `Banner(Widget):`; una base amb nom s'ha d'importar.
- El tipus d'un fill s'ha de poder construir sense arguments: un bloc fill es compila a `Type(parent=self)`.

## Fills i ids

Una capçalera amb majúscula inicial dins d'un bloc és un giny fill. Un `id` el converteix en un atribut de l'arrel,
accessible des de totes les expressions del document i des de la meitat en Python.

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

- Un id és únic al document i no pot amagar una propietat de l'arrel (`name` és `Widget.name`, així que es rebutja).
- A Python el fill és `prompt.query`.

## Línies de propietat

`name: expression` assigna una propietat. Una expressió que llegeix alguna cosa reactiva esdevé una **vinculació**
(binding): es torna a avaluar cada vegada que canvia el que ha llegit.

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

Els noms d'una expressió es resolen en aquest ordre:

| Nom | Significa |
|---|---|
| `self` | el giny on és la línia |
| `parent` | el pare d'aquest giny |
| `root` | el component que declara el document |
| una propietat del mateix giny (`width`, `text`) | aquesta propietat |
| un `id` | aquest fill de l'arrel |
| qualsevol altra cosa | un global: una funció integrada o una importació |

Un nom sol vol dir primer la propietat del mateix giny: sota un `Label`, `text` és el text de l'etiqueta encara que
hi hagi un `id: text`. Escriviu `root.text` per arribar al fill.

Una línia que no llegeix res reactiu és una assignació simple (`width: 11`). Una línia que llegeix un mòdul o un
objecte importat (`SETTINGS.interface.clock`) es vincula, perquè això pot canviar.

## Assignat una vegada: `name = expression`

`=` en lloc de `:` avalua l'expressió una sola vegada, mentre es construeix el giny, i n'assigna el resultat. Useu-lo
per a una propietat que el mateix giny canvia després (el camí d'un plafó, el rectangle d'una finestra), cosa que una
vinculació prohibiria.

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

Assignar per sobre d'una vinculació activa llança una excepció, de manera que res que navegui una propietat no la pot
vincular.

## Declaracions

Cinc línies de directiva declaren coses a la classe de l'arrel. Totes són línies del bloc arrel.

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

- Els valors de `property` són expressions; el tipus s'infereix del valor per defecte.
- Els valors de `style_property` són valors de full d'estils, no Python: `auto | none`, `0`, `true`.
- Les destinacions d'`alias` són `id.attribute`, d'un sol nivell de profunditat. Una vinculació assignada a través
  d'un àlies s'avalua respecte al giny que té l'àlies.
- `class` ha d'anomenar un atribut que la base ja té, i el seu valor només pot usar les importacions.
- `event Submitted` dona a la classe una entrada a `emits` i un nom de gestor, `on_submitted`. Un esdeveniment que
  emet la meitat en Python es declara a Python, mai a tots dos llocs.

## Gestors

`on_<event>: statement` en un giny és un gestor d'una línia. El seu únic argument és `event`; sempre consumeix
l'esdeveniment. S'hi permet `await`.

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

- Una línia només pot gestionar un esdeveniment que emet la classe del giny (`Button` emet `ClickEvent`, per tant
  `on_click`).
- Qualsevol cosa més llarga que una instrucció és un mètode de la meitat en Python, que la línia crida.
- Per obrir un quadre de diàleg des d'un gestor, passeu-lo a `spawn`: `on_click: root.spawn(root.edit_link())`. No
  espereu mai (`await`) un diàleg dins d'un gestor.

Cada fill amb un `id` també rep un mètode `on_<id>_<event>` per a cada esdeveniment que emet la seva classe. El
generat no fa res; sobreescriviu-lo a la meitat en Python:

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

Una línia `on_click:` explícita en aquest fill substitueix la ruta `on_browse_click`.

## La forma de fill en línia

La capçalera d'un fill pot portar les seves propietats com a arguments amb nom. Cadascun esdevé la línia de propietat
que representa, de manera que el resultat és el mateix que en la forma de bloc. Encara hi pot seguir un cos.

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

No es permeten a la capçalera: `id=`, `on_*=` ni els blocs (`style`, `keys`, `anchors`, `when`). El bloc arrel no té
forma en línia.

## `style:`

Un bloc `style:` en qualsevol giny és un conjunt de declaracions de full d'estils només per a aquell giny. Es
comprova en temps de construcció; les `$variables` es resolen quan s'executa el programa. Vegeu
[Fulls d'estils](06-stylesheets.md).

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

Només a l'arrel: la taula de tecles del component, d'especificació de tecla a ordre.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` és un acord: dues tecles una darrere l'altra. Vegeu
[Esdeveniments, ordres i tecles](05-events-commands-keys.md).

## `commands:`

Només a l'arrel: les ordres que gestiona aquest component, una instrucció cadascuna. Les línies `enabled:` i
`checked:` sota una ordre diuen quan es pot executar i si un menú la marca.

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

Cada línia es compila al mètode al qual s'entrega l'ordre (`on_zoom_window`, `on_clear`). Un gestor que necessita
més d'una instrucció, o que ha de declinar l'ordre, es queda a Python.

## `anchors:`

On és un giny, expressat com a vores. La construcció les converteix en vinculacions de `x`/`y`/`width`/`height`.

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

| Clau | Significa |
|---|---|
| `left`, `top` | separació des de la vora inicial del pare |
| `right`, `bottom` | separació des de la vora final del pare; sola, el giny conserva la mida |
| `after: id + gap`, `below: id + gap` | aquesta distància més enllà de la vora final d'un germà |
| `before: id + gap`, `above: id + gap` | aquesta distància abans de la vora inicial d'un germà |
| un inici i un final en un mateix eix | s'estira entre tots dos |
| `fill: N` | les quatre separacions |
| `center: horizontal`, `vertical`, `both` | centrat al pare |

Un costat ancorat no es pot escriure també com a línia de propietat. Els fills d'una disposició (layout) els col·loca
la disposició i no prenen àncores.

## Blocs `when`

`when CONDITION:` conté línies de propietat (i com a màxim un bloc `anchors:`) que substitueixen les del giny mentre
es compleix la condició. Cada línia que substitueix també s'ha d'escriure fora del bloc.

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

Amb diversos blocs `when`, guanya el primer la condició del qual es compleix.

## Noms reservats

- `self`, `root`, `parent` i `event` signifiquen alguna cosa a totes les expressions; cap id, propietat ni importació
  no els pot prendre.
- `when` és una paraula clau; cap propietat ni id no es pot dir així.
- Tot el que el generador escriu per a si mateix comença amb `_`, de manera que qualsevol altre nom és lliure.

## Els textos es tradueixen

Un literal de cadena donat a `text`, `title`, `label_text`, `items` o `prompt` es tradueix automàticament i segueix
un canvi d'idioma. Les cadenes d'altres propietats (`key:`, `history_id:`) són noms i es queden tal com s'han escrit.
Vegeu [Traducció i text de dreta a esquerra](13-i18n.md).
