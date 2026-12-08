<!-- source: a4f4642c6a46 -->
# `.nml`-keel

`.nml`-dokument deklareerib ühe vidinaklassi: selle omadused, alamvidinad ja nende paigutuse ning üherealised
reaktsioonid sündmustele. Ehitus muudab selle Pythoniks (vt [Komponendid](08-components.md)). Süntaks põhineb
taandel nagu Kivy oma; mudel on QML-i oma: vidinate puu, mille omaduste väärtused on avaldised, mis püsivad ajakohased.

## Terve dokument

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

Ülevalt alla: Pythoni impordid, `#:` dokumentatsioonikommentaar, juurplokk, mis nimetab klassi ja selle baasi,
deklareeritud omadus, kolm rida, mis seavad baasi deklareeritud omadusi, ja siis kolm alamvidinat, igaüks omaette
plokina.

## Leksikaalsed reeglid

- Plokid moodustatakse taandega, tühikutega. Tabulaator on viga.
- Rida, mis lõpeb märgiga `:` ja mille järel pole midagi, avab ploki.
- Loogiline rida jätkub ainult seni, kuni sulg on avatud, nagu Pythonis.
- `#` alustab kommentaari ainult siis, kui sellele järgneb tühik, rea lõpp või `:`, nii et `#1e1e2e` `style:` plokis on
  värv.
- `#:` read vahetult deklaratsiooni, omaduse rea või alamvidina kohal on selle dokumentatsioon. Generaator kopeerib
  need enda kirjutatavasse Pythoni koodi.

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

## Impordid ja juurplokk

Dokument nimetab oma tüübid tavaliste Pythoni `from ... import ...` ridadega, mis kopeeritakse genereeritud moodulisse
muutmata kujul. `import *` ja `from __future__` lükatakse tagasi.

Juurploki päis nimetab klassi. `Name(Base):` tuletatakse imporditud klassist; paljas `Name:` tuletatakse klassist
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Juurplokil pole `id`-d: igas avaldises on see `root`.
- Kirjutage paljas `Banner:`, mitte kunagi `Banner(Widget):`; nimetatud baas peab olema imporditud.
- Alamvidina tüüp peab olema loodav ilma argumentideta: alamvidina plokk kompileeritakse kujule `Type(parent=self)`.

## Alamvidinad ja id-d

Suure algustähega päis ploki sees on alamvidin. `id` teeb sellest juure atribuudi, mis on kättesaadav dokumendi igast
avaldisest ja Pythoni poolest.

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

- Id on dokumendis unikaalne ega tohi varjata juure omadust (`name` on `Widget.name`, seega lükatakse see tagasi).
- Pythonis on alamvidin `prompt.query`.

## Omaduste read

`name: expression` seab omaduse. Avaldis, mis loeb midagi reaktiivset, muutub **sidumiseks**: see arvutatakse uuesti
iga kord, kui see, mida see luges, muutub.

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

Avaldise nimed lahendatakse selles järjekorras:

| Nimi | Tähendab |
|---|---|
| `self` | vidinat, millel rida on |
| `parent` | selle vidina vanemat |
| `root` | komponenti, mille dokument deklareerib |
| vidina enda omadus (`width`, `text`) | seda omadust |
| `id` | juure seda alamvidinat |
| kõik muu | globaalset nime: sisseehitatud nime või importi |

Paljas nimi tähendab kõigepealt vidina enda omadust: `Label` all on `text` sildi pealdis isegi siis, kui on olemas
`id: text`. Alamvidinani jõudmiseks kirjutage `root.text`.

Rida, mis ei loe midagi reaktiivset, on tavaline omistamine (`width: 11`). Rida, mis loeb imporditud moodulit või
objekti (`SETTINGS.interface.clock`), seotakse, sest see võib muutuda.

## Seada üks kord: `name = expression`

Märk `=` koolonmärgi `:` asemel arvutab avaldise üks kord, vidina ehitamise ajal, ja omistab tulemuse. Kasutage seda omaduse
jaoks, mida vidin ise hiljem muudab (paneeli tee, akna ristkülik), mida sidumine keelaks.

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

Elava sidumise üle omistamine tõstatab erindi, nii et miski, mis omadust navigeerib, ei tohi seda siduda.

## Deklaratsioonid

Viis direktiivirida deklareerivad asju juure klassil. Kõik on juurploki read.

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

- `property` väärtused on avaldised; tüüp tuletatakse vaikeväärtusest.
- `style_property` väärtused on stiililehe väärtused, mitte Python: `auto | none`, `0`, `true`.
- `alias` sihtmärgid on `id.attribute`, üks tase sügav. Aliase kaudu omistatud sidumine arvutatakse aliast omava
  vidina suhtes.
- `class` peab nimetama atribuuti, mis baasil juba on, ja selle väärtus võib kasutada ainult importe.
- `event Submitted` annab klassile `emits` kirje ja käsitleja nime `on_submitted`. Sündmus, mida saadab Pythoni pool,
  deklareeritakse hoopis Pythonis, mitte kunagi mõlemas.

## Käsitlejad

`on_<event>: statement` vidinal on üherealine käsitleja. Selle ainus argument on `event`; see tarbib sündmuse alati.
`await` on lubatud.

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

- Rida võib käsitleda ainult sündmust, mida vidina klass saadab (`Button` saadab `ClickEvent`, seega `on_click`).
- Kõik, mis on pikem kui üks lause, on meetod Pythoni pooles, mida rida kutsub.
- Dialoogi alustamiseks käsitlejast andke see üle `spawn`-ile: `on_click: root.spawn(root.edit_link())`. Ärge kunagi
  oodake (`await`) dialoogi käsitleja sees.

Iga `id`-ga alamvidin saab ka `on_<id>_<event>` meetodi iga sündmuse jaoks, mida selle klass saadab. Genereeritud
meetod ei tee midagi; kirjutage see Pythoni pooles üle:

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

Selle alamvidina selgesõnaline `on_click:` rida asendab `on_browse_click` tee.

## Alamvidina reasisene kuju

Alamvidina päis võib kanda selle omadusi nimeliste argumentidena. Igaüks muutub omaduse reaks, mida see tähistab, nii
et tulemus on sama mis plokikuju puhul. Keha võib siiski järgneda.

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

Päises pole lubatud: `id=`, `on_*=` ja plokid (`style`, `keys`, `anchors`, `when`). Juurplokil reasisest kuju pole.

## `style:`

`style:` plokk mis tahes vidinal on stiililehe deklaratsioonide komplekt ainult selle vidina jaoks. Seda kontrollitakse
ehitamise ajal; `$variables` lahendatakse programmi töötamise ajal. Vt [Stiililehed](06-stylesheets.md).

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

Ainult juurplokis: komponendi klahvitabel, klahvikirjeldusest käsuni.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` on akord: kaks klahvi järjest. Vt [Sündmused, käsud ja klahvid](05-events-commands-keys.md).

## `commands:`

Ainult juurplokis: käsud, mida see komponent käsitleb, igaüks ühe lausega. Käsu all olevad read `enabled:` ja
`checked:` ütlevad, millal see saab töötada ja kas menüü märgib selle linnukesega.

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

Iga rida kompileeritakse meetodiks, millele käsk edastatakse (`on_zoom_window`, `on_clear`). Käsitleja, mis vajab
rohkem kui üht lauset või peab käsust keelduma, jääb Pythonisse.

## `anchors:`

Kus vidin asub, väljendatuna servadena. Ehitus muudab need `x`/`y`/`width`/`height` sidumisteks.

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

| Võti | Tähendab |
|---|---|
| `left`, `top` | taane vanema alguse servast |
| `right`, `bottom` | taane vanema lõpu servast; üksi jääb vidin oma suurusega |
| `after: id + gap`, `below: id + gap` | nii kaugel naabri lõpu servast edasi |
| `before: id + gap`, `above: id + gap` | nii kaugel enne naabri alguse serva |
| algus ja lõpp ühel teljel | venitab nende vahele |
| `fill: N` | kõik neli taanet |
| `center: horizontal`, `vertical`, `both` | vanema keskel |

Ankurdatud külge ei saa kirjutada ka omaduse reana. Paigutuse alamvidinad paigutab paigutus ise ja need ei võta
ankruid.

## `when`-plokid

`when CONDITION:` sisaldab omaduste ridu (ja kõige rohkem ühe `anchors:` ploki), mis asendavad vidina enda omi seni,
kuni tingimus kehtib. Iga rida, mille see asendab, peab olema kirjutatud ka väljaspool seda.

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

Mitme `when`-ploki korral võidab esimene, mille tingimus kehtib.

## Reserveeritud nimed

- `self`, `root`, `parent` ja `event` tähendavad midagi igas avaldises; ükski id, omadus ega import ei tohi neid
  nimesid võtta.
- `when` on võtmesõna; ühegi omaduse ega id nimi ei tohi seda olla.
- Kõik, mida generaator enda jaoks kirjutab, algab märgiga `_`, nii et iga muu nimi on vaba.

## Pealdised tõlgitakse

Stringliteraal, mis antakse omadusele `text`, `title`, `label_text`, `items` või `prompt`, tõlgitakse automaatselt ja
see järgib keele muutmist. Teiste omaduste stringid (`key:`, `history_id:`) on nimed ja jäävad kirjutatud kujule. Vt
[Tõlkimine ja paremalt vasakule kirjutatav tekst](13-i18n.md).
