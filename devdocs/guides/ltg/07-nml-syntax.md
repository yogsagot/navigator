<!-- source: a4f4642c6a46 -->
# Volūda `.nml`

`.nml` dokuments deklarej vīnu lūgreika klasi: juos eipašeibys, juos bārnus i tū, kai jī izkuortuoti, i vīnys rindys
reakcejis iz nūtykumim. Byuvēšona jū puorvieš Python kodā (verīs [Komponenti](08-components.md)). Sintakse ir
pamatuota iz atkuopem, kai Kivy; modelis ir kai QML: lūgreiku kūks, kura eipašeibu vierteibys ir izteiksmis, kuruos
vysod ir aktualys.

## Vysts dokuments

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

Nu augšys zamuok: Python imports, `#:` dokumentacejis komentars, saknis bloks, kurs nūsauc klasi i juos bazi, vīna
deklarāta eipašeiba, treis rindys, kuruos īstoda bazis deklarātys eipašeibys, i tod treis bārni, kotrs sovā blokā.

## Leksiskuos nūsacejumi

- Blokus taisa atkuopis ar atstarpem. Tabulacejis zeime ir klaida.
- Rinda, kura beidzās ar `:` i piec kuos nikuo nav, attaisa bloku.
- Logiskuo rinda turpynojās tik, kamār ir attaiseita īkova, kai Python.
- `#` suoc komentaru tik tod, kod piec juo īt atstarpe, rindys beigys voi `:`, tuoleļ `#1e1e2e` `style:` blokā ir
  kruosa.
- `#:` rindys tīši viers deklaracejis, eipašeibys rindys voi bārna ir juo dokumentaceja. Ģenerators juos puorkopej
  Python kodā, kuru jis roksta.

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

## Imports i saknis bloks

Dokuments nūsauc sovus tipus ar parostom Python `from ... import ...` rindom, kuruos tyka puorkopātys ģenerātajā
modulī bez izmainu. `import *` i `from __future__` atraida.

Saknis bloka golva nūsauc klasi. `Name(Base):` atvasynoj nu importātys klasis; tukšs `Name:` atvasynoj nu
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Saknis bloks najam `id`: kotrā izteiksmē jis ir `root`.
- Rakstit tukšu `Banner:`, nikod `Banner(Widget):`; nūsauktuo bazis klase ir juoimportej.
- Bārna tipam juobyut konstruejamam bez argumentu: bārna bloks kompilejās par `Type(parent=self)`.

## Bārni i id

Golva ar lelū burtu bloka īškā ir bārna lūgreiks. `id` jū padora par saknis atributu, kurs ir sasnīdzams nu kotrys
dokumenta izteiksmis i nu Python pusis.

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

- Id dokumentā ir unikals i nadreikst aizsegt saknis eipašeibu (`name` ir `Widget.name`, tuoleļ tū atraida).
- Python kodā bārns ir `prompt.query`.

## Eipašeibu rindys

`name: expression` īstoda eipašeibu. Izteiksme, kura lasa kaut kū reaktivu, kliust par **pīsaisti**: tū aprēķinoj
vēļreiz ikreiz, kod maineits tys, kū jei nūlaseja.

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

Vuordi izteiksmē tyka atrysynuoti itamā kuortā:

| Vuords | Nūzeimej |
|---|---|
| `self` | lūgreiku, kurā ir rinda |
| `parent` | tuo lūgreika vacuoku |
| `root` | komponentu, kuru deklarej dokuments |
| poša lūgreika eipašeiba (`width`, `text`) | itū eipašeibu |
| `id` | itū saknis bārnu |
| vysu cytu | globalu vuordu: ībyuvātū funkceju voi importu |

Tukšs vuords vyspyrms nūzeimej poša lūgreika eipašeibu: zam `Label` vuords `text` ir etiketis teksts, pat ka ir
`id: text`. Kab tyktu da bārna, rakstit `root.text`.

Rinda, kura nalasa nikuo reaktiva, ir parosta pīškieršona (`width: 11`). Rinda, kura lasa importātu moduli voi objektu
(`SETTINGS.interface.clock`), ir pīsaistejta, jo tys var mainētīs.

## Īstateit vīnu reizi: `name = expression`

`=` `:` vītā izteiksmi aprēķinoj vīnu reizi, kamār lūgreiks tyka byuvāts, i pīškir rezultatu. Lītojit tū eipašeibai,
kuru lūgreiks pats vāluok maina (paneļa ceļš, lūga taisnstyurs), kū pīsaiste aizlīgtu.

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

Pīškieršona par dzeivu pīsaisti izraisa izjāmumu, tuoleļ tū, kas eipašeibu puorvītoj, nadreikst pīsaisteit.

## Deklaracejis

Pīcys direktivu rindys deklarej lītys saknis klasē. Vysys ir saknis bloka rindys.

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

- `property` vierteibys ir izteiksmis; tips tyka secynuots nu nūklusiejuma vierteibys.
- `style_property` vierteibys ir stilu lopys vierteibys, na Python: `auto | none`, `0`, `true`.
- `alias` mērki ir `id.attribute`, vīnu leimini dziļi. Pīsaiste, pīškierta caur aliasu, tyka aprēķinuota attīceibā
  pret lūgreiku, kuram ir aliass.
- `class` juonūsauc atributs, kurs bazei jau ir, i juo vierteiba var lītuot tik importus.
- `event Submitted` dūd klasei `emits` īrakstu i apstruoduotuoja vuordu `on_submitted`. Nūtykumu, kuru izsyuta
  Python puse, deklarej Python kodā, nikod obejuos vītuos.

## Apstruoduotuoji

`on_<event>: statement` pi lūgreika ir vīnys rindys apstruoduotuojs. Juo vīneigais arguments ir `event`; jis vysod
patārej nūtykumu. `await` ir atļauts.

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

- Rinda var apstruoduot tik nūtykumu, kuru izsyuta lūgreika klase (`Button` izsyuta `ClickEvent`, tuoleļ
  `on_click`).
- Vys, kas garuoks par vīnu apgolvuojumu, ir metode Python pusē, kuru rinda izsauc.
- Kab nu apstruoduotuoja palaistu dialogu, padūdit jū `spawn`: `on_click: root.spawn(root.edit_link())`. Nikod
  nagaidit dialogu (await) apstruoduotuoja īškā.

Kotrs bārns ar `id` daboun ari `on_<id>_<event>` metodi kotram nūtykumam, kuru izsyuta juo klase. Ģenerātuo nikuo
nadora; puorrakstit jū Python pusē:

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

Skaidri pīrakstāta `on_click:` rinda pi itī bārna aizvītoj `on_browse_click` ceļu.

## Bārna forma vīnā rindā

Bārna golva var nest juo eipašeibys kai atslāgvuordu argumentus. Kotrs kliust par eipašeibys rindu, kuru jis
aizvītoj, tuoleļ rezultats ir taids pats kai bloka formā. Piec tuo vēļ var sekuot kermiņs.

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

Golvā nav atļauti: `id=`, `on_*=` i bloki (`style`, `keys`, `anchors`, `when`). Saknis blokam vīnys rindys formys
nav.

## `style:`

`style:` bloks pi jebkura lūgreika ir stilu lopys deklaraceju kūps tik itam lūgreikam. Jū puorbauda byuvēšonys
laikā; `$variables` atrysynoj, kod programa dorbojās. Verīs [Stilu lopys](06-stylesheets.md).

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

Tik saknē: komponenta taustenu tabula, nu taustenu apraksta iz komandu.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ir akords: div tausteni piec kuortys. Verīs [Nūtykumi, komandys i tausteni](05-events-commands-keys.md).

## `commands:`

Tik saknē: komandys, kuruos itys komponents apstruoduoj, kotrai vīns apgolvuojums. `enabled:` i `checked:` rindys zam
komandys pasoka, kod jū var palaist i voi izvieļne jū atzeimej ar kežeiti.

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

Kotra rinda kompilejās par metodi, kurai komanda tyka padūta (`on_zoom_window`, `on_clear`). Apstruoduotuojs, kuram
vajag vairuok kai vīna apgolvuojuma voi kuram juoatsoka komanda, palīk Python kodā.

## `anchors:`

Kur lūgreiks atsarūn, pasaceits ar molom. Byuvēšona jūs puorvieš par `x`/`y`/`width`/`height` pīsaistem.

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

| Atslāga | Nūzeimej |
|---|---|
| `left`, `top` | atkuope nu vacuoka suoku molys |
| `right`, `bottom` | atkuope nu vacuoka beigu molys; vīna pati -- lūgreiks patur sovu izmāru |
| `after: id + gap`, `below: id + gap` | tik tuoli aiz bruoļa beigu molys |
| `before: id + gap`, `above: id + gap` | tik tuoli pyrma bruoļa suoku molys |
| suoku i beigu mola vīnā asī | izstīpt storp jom |
| `fill: N` | vysys četrys atkuopis |
| `center: horizontal`, `vertical`, `both` | centrāts vacuokā |

Enkuratu molu navar vēļ i pīrakstēt kai eipašeibys rindu. Izkuortuojuma bārnus izvītoj izkuortuojums, i jī najam
enkuru.

## `when` bloki

`when CONDITION:` ītur eipašeibu rindys (i na vairuok kai vīnu `anchors:` bloku), kuruos aizvītoj lūgreika pošys,
kamār nūsacejums ir patīss. Kotra rinda, kuru jis aizvītoj, juopīroksta ari uorpus juo.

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

Vairuoki `when` bloki: uzvar pyrmais, kura nūsacejums ir patīss.

## Rezervāti vuordi

- `self`, `root`, `parent` i `event` kotrā izteiksmē kaut kū nūzeimej; nivīns id, eipašeiba voi imports jūs
  nadreikst jimt.
- `when` ir atslāgvuords; nivīna eipašeiba voi id tai nadreikst saukt.
- Vys, kū ģenerators roksta sev, suocās ar `_`, tuoleļ jebkurs cyts vuords ir breivs.

## Uzroksti tyka tulkuoti

Virkņu literals, kas dūts `text`, `title`, `label_text`, `items` voi `prompt`, tyka tulkuots automatiski i sekoj
volūdys maiņai. Cytu eipašeibu virknis (`key:`, `history_id:`) ir vuordi i palīk, kai pīrakstāti. Verīs
[Tulkuojums i teksts nu lobuos iz kreisū](13-i18n.md).
