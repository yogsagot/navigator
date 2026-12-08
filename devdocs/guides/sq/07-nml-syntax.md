<!-- source: a4f4642c6a46 -->
# Gjuha `.nml`

Një dokument `.nml` deklaron një klasë widget-i: vetitë e saj, fëmijët dhe si vendosen ata, si dhe reagime
njëreshtore ndaj ngjarjeve. Ndërtimi e kthen në Python (shihni [Komponentët](08-components.md)). Sintaksa bazohet në
dhëmbëzim, si ajo e Kivy-t; modeli është ai i QML-së: një pemë widget-esh, vlerat e vetive të të cilëve janë shprehje
që mbahen gjithmonë të përditësuara.

## Një dokument i plotë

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

Nga lart poshtë: importet e Python-it, një koment dokumentimi `#:`, blloku rrënjë që emërton klasën dhe bazën e saj,
një veti e deklaruar, tre rreshta që caktojnë veti që i deklaron baza, pastaj tre fëmijë, secili një bllok më vete.

## Rregullat leksikore

- Blloqet krijohen me dhëmbëzim, me hapësira. Një tabulator është gabim.
- Një rresht që mbaron me `:` pa asgjë pas tij hap një bllok.
- Një rresht logjik vazhdon vetëm sa kohë që një kllapë është e hapur, si në Python.
- `#` e nis një koment vetëm kur pas tij vjen një hapësirë, fundi i rreshtit ose `:`, kështu që `#1e1e2e` në një
  bllok `style:` është ngjyrë.
- Rreshtat `#:` drejtpërdrejt mbi një deklarim, një rresht vetie ose një fëmijë janë dokumentimi i tij. Gjeneruesi i
  kopjon në Python-in që shkruan.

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

## Importet dhe blloku rrënjë

Një dokument i emërton llojet e tij me rreshta të zakonshëm `from ... import ...` të Python-it, që kopjohen tekstualisht
në modulin e gjeneruar. `import *` dhe `from __future__` refuzohen.

Koka e bllokut rrënjë emërton klasën. `Name(Base):` trashëgon nga një klasë e importuar; një `Name:` i thjeshtë
trashëgon nga [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Blloku rrënjë nuk merr `id`: në çdo shprehje ai është `root`.
- Shkruani një `Banner:` të thjeshtë, kurrë `Banner(Widget):`; një bazë me emër duhet të jetë e importuar.
- Lloji i një fëmije duhet të jetë i ndërtueshëm pa argumente: një bllok fëmije kompilohet në `Type(parent=self)`.

## Fëmijët dhe id-të

Një kokë me shkronjë të madhe brenda një blloku është një widget fëmijë. Një `id` e bën atë atribut të rrënjës, të
arritshëm nga çdo shprehje e dokumentit dhe nga gjysma në Python.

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

- Një id është unik në dokument dhe nuk duhet të fshehë një veti të rrënjës (`name` është `Widget.name`, prandaj
  refuzohet).
- Në Python fëmija është `prompt.query`.

## Rreshtat e vetive

`name: expression` cakton një veti. Një shprehje që lexon diçka reaktive bëhet **lidhje (binding)**: vlerësohet
përsëri sa herë që ndryshon ajo që lexoi.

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

Emrat në një shprehje zgjidhen në këtë rend:

| Emri | Do të thotë |
|---|---|
| `self` | widget-i ku ndodhet rreshti |
| `parent` | prindi i atij widget-i |
| `root` | komponenti që deklaron dokumenti |
| një veti e vetë widget-it (`width`, `text`) | ajo veti |
| një `id` | ai fëmijë i rrënjës |
| çdo gjë tjetër | një emër global: një funksion i integruar ose një import |

Një emër i thjeshtë do të thotë së pari vetinë e vetë widget-it: nën një `Label`, `text` është titulli i etiketës
edhe nëse ekziston një `id: text`. Shkruani `root.text` për të arritur te fëmija.

Një rresht që nuk lexon asgjë reaktive është caktim i thjeshtë (`width: 11`). Një rresht që lexon një modul ose objekt
të importuar (`SETTINGS.interface.clock`) lidhet, sepse ai mund të ndryshojë.

## Caktim një herë: `name = expression`

`=` në vend të `:` e vlerëson shprehjen një herë, ndërsa ndërtohet widget-i, dhe cakton rezultatin. Përdoreni për
një veti që widget-i vetë e ndryshon më vonë (shtegun e një paneli, drejtkëndëshin e një dritareje), gjë që një
lidhje do ta ndalonte.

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

Caktimi mbi një lidhje aktive ngre një përjashtim, prandaj çdo gjë që lëviz nëpër një veti nuk duhet ta lidhë atë.

## Deklarimet

Pesë rreshta direktivash deklarojnë gjëra në klasën e rrënjës. Të gjithë janë rreshta të bllokut rrënjë.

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

- Vlerat e `property` janë shprehje; lloji nxirret nga vlera e paracaktuar.
- Vlerat e `style_property` janë vlera të fletës së stilit, jo Python: `auto | none`, `0`, `true`.
- Objektivat e `alias` janë `id.attribute`, një nivel thellë. Një lidhje e caktuar përmes një pseudonimi vlerësohet
  ndaj widget-it që e ka pseudonimin.
- `class` duhet të emërtojë një atribut që baza e ka tashmë, dhe vlera e tij mund të përdorë vetëm importet.
- `event Submitted` i jep klasës një element te `emits` dhe një emër trajtuesi, `on_submitted`. Një ngjarje që e
  lëshon gjysma në Python deklarohet në Python, kurrë në të dyja.

## Trajtuesit

`on_<event>: statement` te një widget është një trajtues njëreshtor. Argumenti i tij i vetëm është `event`; ai e
konsumon gjithmonë ngjarjen. `await` lejohet.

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

- Një rresht mund të trajtojë vetëm një ngjarje që lëshon klasa e widget-it (`Button` lëshon `ClickEvent`, pra
  `on_click`).
- Çdo gjë më e gjatë se një deklaratë është metodë në gjysmën në Python, të cilën e thërret rreshti.
- Për të nisur një kuti dialogu nga një trajtues, jepjani `spawn`: `on_click: root.spawn(root.edit_link())`. Kurrë mos
  prisni me `await` një kuti dialogu brenda një trajtuesi.

Çdo fëmijë me `id` merr gjithashtu një metodë `on_<id>_<event>` për secilën ngjarje që lëshon klasa e tij. Ajo e
gjeneruara nuk bën asgjë; mbishkruajeni në gjysmën në Python:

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

Një rresht `on_click:` i shkruar shprehimisht te ai fëmijë e zëvendëson rrugën `on_browse_click`.

## Forma inline e fëmijës

Koka e një fëmije mund t'i mbajë vetitë e tij si argumente me emër. Secili bëhet rreshti i vetisë që përfaqëson,
kështu që rezultati është i njëjtë me formën e bllokut. Një trup mund të vijë sërish pas saj.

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

Nuk lejohen në kokë: `id=`, `on_*=` dhe blloqet (`style`, `keys`, `anchors`, `when`). Blloku rrënjë nuk ka formë
inline.

## `style:`

Një bllok `style:` te çdo widget është një grup deklarimesh të fletës së stilit vetëm për atë widget. Kontrollohet në
kohën e ndërtimit; `$variables` zgjidhen kur ekzekutohet programi. Shihni [Fletët e stilit](06-stylesheets.md).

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

Vetëm te rrënja: tabela e tasteve e komponentit, specifikim tasti te komanda.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` është akord: dy taste njëri pas tjetrit. Shihni [Ngjarjet, komandat dhe tastet](05-events-commands-keys.md).

## `commands:`

Vetëm te rrënja: komandat që trajton ky komponent, një deklaratë për secilën. Rreshtat `enabled:` dhe `checked:` nën
një komandë thonë kur mund të ekzekutohet dhe nëse menyja e shënon me shenjë.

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

Çdo rresht kompilohet në metodën së cilës i dorëzohet komanda (`on_zoom_window`, `on_clear`). Një trajtues që ka
nevojë për më shumë se një deklaratë, ose që duhet ta refuzojë komandën, mbetet në Python.

## `anchors:`

Ku qëndron një widget, e thënë me anë të skajeve. Ndërtimi i kthen në lidhje `x`/`y`/`width`/`height`.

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

| Çelësi | Do të thotë |
|---|---|
| `left`, `top` | largësia nga skaji i fillimit të prindit |
| `right`, `bottom` | largësia nga skaji i fundit të prindit; i vetëm, widget-i e ruan madhësinë |
| `after: id + gap`, `below: id + gap` | aq larg përtej skajit të fundit të një vëllai |
| `before: id + gap`, `above: id + gap` | aq larg para skajit të fillimit të një vëllai |
| një fillim dhe një fund në të njëjtin bosht | shtrihet midis tyre |
| `fill: N` | të katër largësitë |
| `center: horizontal`, `vertical`, `both` | në qendër të prindit |

Një anë e ankoruar nuk mund të shkruhet edhe si rresht vetie. Fëmijët e një layout-i i vendos layout-i dhe ata nuk
marrin ankora.

## Blloqet `when`

`when CONDITION:` mban rreshta vetish (dhe më së shumti një bllok `anchors:`) që zëvendësojnë ato të vetë widget-it
sa kohë që kushti vlen. Çdo rresht që zëvendëson duhet të jetë shkruar edhe jashtë tij.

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

Disa blloqe `when`: fiton i pari, kushti i të cilit vlen.

## Emrat e rezervuar

- `self`, `root`, `parent` dhe `event` kanë kuptim në çdo shprehje; asnjë id, veti ose import nuk mund t'i marrë.
- `when` është fjalë kyçe; asnjë veti ose id nuk mund të quhet kështu.
- Çdo gjë që gjeneruesi shkruan për vete fillon me `_`, kështu që çdo emër tjetër është i lirë.

## Titujt përkthehen

Një literal vargu i dhënë te `text`, `title`, `label_text`, `items` ose `prompt` përkthehet automatikisht dhe ndjek
ndryshimin e gjuhës. Vargjet e vetive të tjera (`key:`, `history_id:`) janë emra dhe mbeten siç janë shkruar. Shihni
[Përkthimi dhe teksti nga e djathta në të majtë](13-i18n.md).
