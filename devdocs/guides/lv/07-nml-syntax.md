<!-- source: a4f4642c6a46 -->
# Valoda `.nml`

`.nml` dokuments deklarē vienu logrīka klasi: tās īpašības, tās bērnus un to izvietojumu, kā arī vienrindas reakcijas
uz notikumiem. Būvēšana to pārvērš Python kodā (skatiet [Komponenti](08-components.md)). Sintakse balstās uz atkāpēm
kā Kivy; modelis ir QML: logrīku koks, kura īpašību vērtības ir izteiksmes, kas vienmēr ir aktuālas.

## Vesels dokuments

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

No augšas uz leju: Python importi, `#:` dokumentācijas komentārs, saknes bloks, kas nosauc klasi un tās bāzi,
deklarēta īpašība, trīs rindas, kas iestata bāzes deklarētas īpašības, tad trīs bērni, katrs savā blokā.

## Leksiskie noteikumi

- Blokus veido atkāpes ar atstarpēm. Tabulācija ir kļūda.
- Rinda, kas beidzas ar `:` un pēc kā nekā nav, atver bloku.
- Loģiskā rinda turpinās tikai tik ilgi, kamēr kāda iekava ir atvērta, tāpat kā Python.
- `#` sāk komentāru tikai tad, ja tam seko atstarpe, rindas beigas vai `:`, tāpēc `#1e1e2e` blokā `style:` ir krāsa.
- `#:` rindas tieši virs deklarācijas, īpašības rindas vai bērna ir tā dokumentācija. Ģenerators tās pārkopē Python
  kodā, ko raksta.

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

## Importi un saknes bloks

Dokuments nosauc savus tipus ar parastām Python rindām `from ... import ...`, kas tiek pārkopētas ģenerētajā modulī
burtiski. `import *` un `from __future__` tiek noraidīti.

Saknes bloka galva nosauc klasi. `Name(Base):` atvasina no importētas klases; vienkāršs `Name:` atvasina no
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Saknes blokam nav `id`: katrā izteiksmē tas ir `root`.
- Rakstiet vienkārši `Banner:`, nekad `Banner(Widget):`; nosauktai bāzei jābūt importētai.
- Bērna tipam jābūt konstruējamam bez argumentiem: bērna bloks kompilējas par `Type(parent=self)`.

## Bērni un id

Galva ar lielo sākumburtu bloka iekšienē ir bērna logrīks. `id` padara to par saknes atribūtu, kas sasniedzams no
katras dokumenta izteiksmes un no Python puses.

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

- Id dokumentā ir unikāls, un tas nedrīkst aizēnot saknes īpašību (`name` ir `Widget.name`, tāpēc tas tiek
  noraidīts).
- Python kodā bērns ir `prompt.query`.

## Īpašību rindas

`name: expression` iestata īpašību. Izteiksme, kas nolasa kaut ko reaktīvu, kļūst par **piesaisti**: to novērtē
no jauna ikreiz, kad mainās tas, ko tā nolasīja.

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

Nosaukumi izteiksmē tiek atrisināti šādā secībā:

| Nosaukums | Nozīmē |
|---|---|
| `self` | logrīku, kurā ir šī rinda |
| `parent` | šī logrīka vecāku |
| `root` | komponentu, ko dokuments deklarē |
| paša logrīka īpašība (`width`, `text`) | šo īpašību |
| `id` | šo saknes bērnu |
| jebkas cits | globālu nosaukumu: iebūvētu vai importētu |

Vienkāršs nosaukums vispirms nozīmē paša logrīka īpašību: zem `Label` `text` ir etiķetes uzraksts, pat ja ir
`id: text`. Lai sasniegtu bērnu, rakstiet `root.text`.

Rinda, kas nenolasa neko reaktīvu, ir parasta piešķiršana (`width: 11`). Rinda, kas nolasa importētu moduli vai
objektu (`SETTINGS.interface.clock`), tiek piesaistīta, jo tas var mainīties.

## Iestatīt vienreiz: `name = expression`

`=` `:` vietā novērtē izteiksmi vienreiz, kamēr logrīks tiek būvēts, un piešķir rezultātu. Izmantojiet to īpašībai,
ko logrīks pats vēlāk maina (paneļa ceļš, loga taisnstūris) un ko piesaiste aizliegtu.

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

Piešķiršana pāri dzīvai piesaistei izraisa izņēmumu, tāpēc nekas, kas īpašību maina navigējot, to nedrīkst
piesaistīt.

## Deklarācijas

Piecas direktīvu rindas deklarē lietas saknes klasē. Visas ir saknes bloka rindas.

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

- `property` vērtības ir izteiksmes; tips tiek secināts no noklusējuma vērtības.
- `style_property` vērtības ir stila lapas vērtības, nevis Python: `auto | none`, `0`, `true`.
- `alias` mērķi ir `id.attribute`, viena līmeņa dziļumā. Piesaisti, kas piešķirta caur aizstājvārdu, novērtē attiecībā
  pret logrīku, kuram ir aizstājvārds.
- Rindai `class` jānosauc atribūts, kas bāzei jau ir, un tā vērtība drīkst izmantot tikai importus.
- `event Submitted` piešķir klasei ierakstu `emits` un apstrādātāja nosaukumu `on_submitted`. Notikumu, ko izsūta
  Python puse, tā vietā deklarē Python kodā, nekad abās vietās.

## Apstrādātāji

`on_<event>: statement` logrīkā ir vienrindas apstrādātājs. Tā vienīgais arguments ir `event`; tas vienmēr notikumu
patērē. `await` ir atļauts.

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

- Rinda drīkst apstrādāt tikai notikumu, ko izsūta logrīka klase (`Button` izsūta `ClickEvent`, tātad `on_click`).
- Viss, kas garāks par vienu priekšrakstu, ir metode Python pusē, ko rinda izsauc.
- Lai no apstrādātāja palaistu dialogu, nododiet to `spawn`: `on_click: root.spawn(root.edit_link())`. Nekad
  negaidiet (await) dialogu apstrādātāja iekšienē.

Katrs bērns ar `id` saņem arī metodi `on_<id>_<event>` katram notikumam, ko izsūta tā klase. Ģenerētā neko nedara;
pārdefinējiet to Python pusē:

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

Skaidri uzrakstīta rinda `on_click:` šajā bērnā aizstāj maršrutu `on_browse_click`.

## Bērna vienrindas forma

Bērna galva var nest tā īpašības kā atslēgvārdu argumentus. Katrs kļūst par īpašības rindu, ko tas aizstāj, tāpēc
rezultāts ir tāds pats kā bloka formā. Tam joprojām var sekot ķermenis.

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

Galvā nav atļauti: `id=`, `on_*=` un bloki (`style`, `keys`, `anchors`, `when`). Saknes blokam vienrindas formas nav.

## `style:`

`style:` bloks jebkurā logrīkā ir stila lapas deklarāciju kopa tikai šim logrīkam. To pārbauda būvēšanas laikā;
`$variables` tiek atrisināti, kad programma darbojas. Skatiet [Stila lapas](06-stylesheets.md).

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

Tikai saknē: komponenta taustiņu tabula, taustiņa apraksts pret komandu.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ir akords: divi taustiņi pēc kārtas. Skatiet [Notikumi, komandas un taustiņi](05-events-commands-keys.md).

## `commands:`

Tikai saknē: komandas, ko šis komponents apstrādā, katra ar vienu priekšrakstu. Rindas `enabled:` un `checked:` zem
komandas nosaka, kad to var izpildīt un vai izvēlne to atzīmē.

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

Katra rinda kompilējas par metodi, kurai komanda tiek nodota (`on_zoom_window`, `on_clear`). Apstrādātājs, kam
vajag vairāk par vienu priekšrakstu vai kam jāatsakās no komandas, paliek Python kodā.

## `anchors:`

Kur logrīks atrodas, izteikts ar malām. Būvēšana tās pārvērš `x`/`y`/`width`/`height` piesaistēs.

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

| Atslēga | Nozīmē |
|---|---|
| `left`, `top` | atkāpe no vecāka sākuma malas |
| `right`, `bottom` | atkāpe no vecāka beigu malas; viena pati — logrīks saglabā savu izmēru |
| `after: id + gap`, `below: id + gap` | tik tālu aiz brāļa beigu malas |
| `before: id + gap`, `above: id + gap` | tik tālu pirms brāļa sākuma malas |
| sākums un beigas uz vienas ass | izstiepj starp tiem |
| `fill: N` | visas četras atkāpes |
| `center: horizontal`, `vertical`, `both` | centrēts vecākā |

Enkurotu malu nevar vienlaikus uzrakstīt arī kā īpašības rindu. Izkārtojuma bērnus izvieto izkārtojums, un tiem nav
enkuru.

## Bloki `when`

`when CONDITION:` satur īpašību rindas (un ne vairāk kā vienu `anchors:` bloku), kas aizstāj logrīka paša rindas,
kamēr nosacījums ir spēkā. Katrai rindai, ko tas aizstāj, jābūt uzrakstītai arī ārpus tā.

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

Ja ir vairāki `when` bloki, uzvar pirmais, kura nosacījums ir spēkā.

## Rezervētie nosaukumi

- `self`, `root`, `parent` un `event` kaut ko nozīmē katrā izteiksmē; neviens id, īpašība vai imports nedrīkst tos
  aizņemt.
- `when` ir atslēgvārds; nevienu īpašību vai id nedrīkst tā nosaukt.
- Viss, ko ģenerators raksta sev, sākas ar `_`, tāpēc jebkurš cits nosaukums ir brīvs.

## Uzraksti tiek tulkoti

Virknes literālis, kas nodots `text`, `title`, `label_text`, `items` vai `prompt`, tiek tulkots automātiski un seko
valodas maiņai. Citu īpašību virknes (`key:`, `history_id:`) ir nosaukumi un paliek, kā uzrakstītas. Skatiet
[Tulkošana un teksts no labās uz kreiso](13-i18n.md).
