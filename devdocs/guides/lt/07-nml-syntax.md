<!-- source: a4f4642c6a46 -->
# Kalba `.nml`

`.nml` dokumentas aprašo vieną valdiklio klasę: jos savybes, vaikus ir jų išdėstymą bei vienos eilutės reakcijas į
įvykius. Kūrimas (build) jį paverčia Python kodu (žr. [Komponentai](08-components.md)). Sintaksė remiasi įtraukomis,
kaip Kivy; modelis yra QML: valdiklių medis, kurio savybių reikšmės yra išraiškos, nuolat išliekančios aktualios.

## Visas dokumentas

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

Iš viršaus į apačią: Python importai, `#:` dokumentacijos komentaras, šakninis blokas, įvardijantis klasę ir jos bazę,
aprašyta savybė, trys eilutės, nustatančios bazės aprašytas savybes, tada trys vaikai, kiekvienas savo bloke.

## Leksinės taisyklės

- Blokai sudaromi įtraukomis, tarpais. Tabuliacija yra klaida.
- Eilutė, kuri baigiasi `:` ir po jo nieko neturi, atveria bloką.
- Loginė eilutė tęsiasi tik tol, kol atviras skliaustas, kaip Python.
- `#` pradeda komentarą tik tada, kai po jo eina tarpas, eilutės pabaiga arba `:`, todėl `#1e1e2e` bloke `style:` yra
  spalva.
- `#:` eilutės tiesiai virš deklaracijos, savybės eilutės ar vaiko yra jo dokumentacija. Generatorius jas nukopijuoja
  į savo rašomą Python kodą.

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

## Importai ir šakninis blokas

Dokumentas savo tipus įvardija įprastomis Python eilutėmis `from ... import ...`, kurios pažodžiui nukopijuojamos į
sugeneruotą modulį. `import *` ir `from __future__` atmetami.

Šakninio bloko antraštė įvardija klasę. `Name(Base):` paveldi iš importuotos klasės; plikas `Name:` paveldi iš
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Šakninis blokas neturi `id`: kiekvienoje išraiškoje jis yra `root`.
- Rašykite plikai `Banner:`, niekada `Banner(Widget):`; įvardyta bazė turi būti importuota.
- Vaiko tipas turi būti sukuriamas be argumentų: vaiko blokas kompiliuojamas į `Type(parent=self)`.

## Vaikai ir id

Didžiąja raide prasidedanti antraštė bloko viduje yra vaikinis valdiklis. `id` paverčia jį šaknies atributu,
pasiekiamu iš kiekvienos dokumento išraiškos ir iš Python pusės.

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

- Id dokumente yra unikalus ir negali užgožti šaknies savybės (`name` yra `Widget.name`, todėl atmetamas).
- Python kode vaikas yra `prompt.query`.

## Savybių eilutės

`name: expression` nustato savybę. Išraiška, kuri skaito ką nors reaktyvaus, tampa **susiejimu**: ji įvertinama iš
naujo kaskart, kai pasikeičia tai, ką ji skaitė.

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

Vardai išraiškoje nustatomi šia tvarka:

| Vardas | Reiškia |
|---|---|
| `self` | valdiklį, kuriame yra eilutė |
| `parent` | to valdiklio tėvą |
| `root` | dokumento aprašomą komponentą |
| paties valdiklio savybė (`width`, `text`) | tą savybę |
| `id` | tą šaknies vaiką |
| visa kita | globalų vardą: įtaisytąjį (builtin) arba importą |

Plikas vardas pirmiausia reiškia paties valdiklio savybę: po `Label` vardas `text` yra etiketės užrašas, net jei yra
`id: text`. Norėdami pasiekti vaiką, rašykite `root.text`.

Eilutė, kuri nieko reaktyvaus neskaito, yra paprastas priskyrimas (`width: 11`). Eilutė, skaitanti importuotą modulį ar
objektą (`SETTINGS.interface.clock`), susiejama, nes tai gali pasikeisti.

## Nustatoma kartą: `name = expression`

`=` vietoj `:` įvertina išraišką vieną kartą, kuriant valdiklį, ir priskiria rezultatą. Naudokite tai savybei, kurią
vėliau keičia pats valdiklis (skydelio kelias, lango stačiakampis) ir kurios susiejimas neleistų keisti.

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

Priskyrimas per gyvą susiejimą iškelia išimtį, todėl to, kas naršo savybę, negalima su ja susieti.

## Deklaracijos

Penkios direktyvų eilutės aprašo dalykus šaknies klasėje. Visos jos yra šakninio bloko eilutės.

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

- `property` reikšmės yra išraiškos; tipas išvedamas iš numatytosios reikšmės.
- `style_property` reikšmės yra stilių lapo reikšmės, ne Python: `auto | none`, `0`, `true`.
- `alias` tikslai yra `id.attribute`, vieno lygio gylio. Susiejimas, priskirtas per pseudonimą, įvertinamas
  pseudonimą turinčio valdiklio atžvilgiu.
- `class` turi įvardyti atributą, kurį bazė jau turi, o jo reikšmė gali naudoti tik importus.
- `event Submitted` suteikia klasei `emits` įrašą ir apdorojimo funkcijos vardą `on_submitted`. Įvykis, kurį siunčia
  Python pusė, aprašomas Python kode, niekada abiejose vietose.

## Apdorojimo funkcijos

`on_<event>: statement` valdiklyje yra vienos eilutės apdorojimo funkcija (handler). Jos vienintelis argumentas yra
`event`; ji visada sunaudoja įvykį. `await` leidžiamas.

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

- Eilutė gali apdoroti tik tą įvykį, kurį siunčia valdiklio klasė (`Button` siunčia `ClickEvent`, todėl `on_click`).
- Visa, kas ilgesnė nei vienas sakinys, yra Python pusės metodas, kurį eilutė iškviečia.
- Norėdami paleisti dialogo langą iš apdorojimo funkcijos, perduokite jį `spawn`:
  `on_click: root.spawn(root.edit_link())`. Niekada nelaukite (`await`) dialogo lango apdorojimo funkcijos viduje.

Kiekvienas vaikas su `id` taip pat gauna metodą `on_<id>_<event>` kiekvienam įvykiui, kurį siunčia jo klasė.
Sugeneruotasis nieko nedaro; perrašykite jį Python pusėje:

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

Aiški `on_click:` eilutė tame vaike pakeičia `on_browse_click` kelią.

## Įterptinė vaiko forma

Vaiko antraštė gali nešti jo savybes kaip raktinius argumentus. Kiekvienas tampa savybės eilute, kurią jis atstoja,
todėl rezultatas toks pat kaip bloko formos. Po jos vis tiek gali eiti kūnas.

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

Antraštėje neleidžiama: `id=`, `on_*=` ir blokai (`style`, `keys`, `anchors`, `when`). Šakninis blokas įterptinės
formos neturi.

## `style:`

`style:` blokas bet kuriame valdiklyje yra stilių lapo deklaracijų rinkinys tik tam valdikliui. Jis tikrinamas kūrimo
metu; `$variables` nustatomi programai veikiant. Žr. [Stilių lapai](06-stylesheets.md).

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

Tik šaknyje: komponento klavišų lentelė, klavišo aprašas -> komanda.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` yra akordas: du klavišai iš eilės. Žr. [Įvykiai, komandos ir klavišai](05-events-commands-keys.md).

## `commands:`

Tik šaknyje: komandos, kurias apdoroja šis komponentas, po vieną sakinį kiekvienai. Eilutės `enabled:` ir `checked:`
po komanda nurodo, kada ji gali būti vykdoma ir ar meniu ją pažymi varnele.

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

Kiekviena eilutė kompiliuojama į metodą, kuriam komanda pristatoma (`on_zoom_window`, `on_clear`). Apdorojimo
funkcija, kuriai reikia daugiau nei vieno sakinio arba kuri turi atsisakyti komandos, lieka Python kode.

## `anchors:`

Kur valdiklis yra, nusakyta kraštais. Kūrimas juos paverčia `x`/`y`/`width`/`height` susiejimais.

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

| Raktas | Reiškia |
|---|---|
| `left`, `top` | atitraukimas nuo tėvo pradžios krašto |
| `right`, `bottom` | atitraukimas nuo tėvo pabaigos krašto; vienas pats -- valdiklis išlaiko savo dydį |
| `after: id + gap`, `below: id + gap` | tiek toliau už brolio pabaigos krašto |
| `before: id + gap`, `above: id + gap` | tiek prieš brolio pradžios kraštą |
| pradžia ir pabaiga vienoje ašyje | ištempti tarp jų |
| `fill: N` | visi keturi atitraukimai |
| `center: horizontal`, `vertical`, `both` | centruotas tėve |

Pritvirtinto krašto negalima dar kartą užrašyti savybės eilute. Išdėstymo vaikus išdėsto išdėstymas, ir jie
pritvirtinimų neturi.

## `when` blokai

`when CONDITION:` laiko savybių eilutes (ir ne daugiau kaip vieną `anchors:` bloką), kurios pakeičia paties valdiklio
eilutes, kol sąlyga tenkinama. Kiekviena eilutė, kurią jis pakeičia, turi būti užrašyta ir už jo ribų.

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

Keli `when` blokai: laimi pirmasis, kurio sąlyga tenkinama.

## Rezervuoti vardai

- `self`, `root`, `parent` ir `event` turi reikšmę kiekvienoje išraiškoje; jų negali užimti joks id, savybė ar
  importas.
- `when` yra raktinis žodis; taip negali vadintis jokia savybė ar id.
- Viskas, ką generatorius rašo sau, prasideda `_`, todėl bet kuris kitas vardas yra laisvas.

## Užrašai verčiami

Eilutės literalas, perduotas `text`, `title`, `label_text`, `items` ar `prompt`, verčiamas automatiškai ir seka kalbos
pakeitimą. Kitų savybių eilutės (`key:`, `history_id:`) yra vardai ir lieka tokios, kaip parašytos. Žr.
[Vertimas ir tekstas iš dešinės į kairę](13-i18n.md).
