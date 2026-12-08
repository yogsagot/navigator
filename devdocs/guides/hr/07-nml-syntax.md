<!-- source: a4f4642c6a46 -->
# Jezik `.nml`

Dokument `.nml` deklarira jednu klasu widgeta: njezina svojstva, djecu i način na koji su smještena te jednoretčane
reakcije na događaje. Izgradnja (build) ga pretvara u Python (vidi [Komponente](08-components.md)). Sintaksa se
temelji na uvlačenju, kao u Kivyju; model je QML-ov: stablo widgeta čije su vrijednosti svojstava izrazi koji ostaju
ažurni.

## Cijeli dokument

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

Od vrha prema dnu: uvozi Pythona, dokumentacijski komentar `#:`, korijenski blok koji imenuje klasu i njezinu
osnovnu klasu, deklarirano svojstvo, tri retka koja postavljaju svojstva što ih deklarira osnovna klasa, zatim troje
djece, svako u vlastitom bloku.

## Leksička pravila

- Blokovi nastaju uvlačenjem, razmacima. Tabulator je pogreška.
- Redak koji završava s `:` i iza kojeg nema ničega otvara blok.
- Logički se redak nastavlja samo dok je zagrada otvorena, kao u Pythonu.
- `#` započinje komentar samo kada iza njega slijedi razmak, kraj retka ili `:`, pa je `#1e1e2e` u bloku `style:`
  boja.
- Retci `#:` neposredno iznad deklaracije, retka svojstva ili djeteta njihova su dokumentacija. Generator ih kopira u
  Python koji piše.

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

## Uvozi i korijenski blok

Dokument imenuje svoje tipove običnim Pythonovim retcima `from ... import ...`, koji se doslovno kopiraju u
generirani modul. `import *` i `from __future__` odbijaju se.

Zaglavlje korijenskog bloka imenuje klasu. `Name(Base):` izvodi se iz uvezene klase; goli `Name:` izvodi se iz
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Korijenski blok ne prima `id`: u svakom je izrazu to `root`.
- Pišite goli `Banner:`, nikad `Banner(Widget):`; imenovana osnovna klasa mora biti uvezena.
- Tip djeteta mora se moći konstruirati bez argumenata: blok djeteta prevodi se u `Type(parent=self)`.

## Djeca i id-ovi

Zaglavlje s velikim početnim slovom unutar bloka jest widget dijete. `id` ga čini atributom korijena, dostupnim iz
svakog izraza u dokumentu i iz Python polovice.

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

- Id je jedinstven u dokumentu i ne smije zasjeniti svojstvo korijena (`name` je `Widget.name`, pa se odbija).
- U Pythonu je dijete `prompt.query`.

## Retci svojstava

`name: expression` postavlja svojstvo. Izraz koji čita bilo što reaktivno postaje **vezanje** (binding): ponovno se
izračunava kad god se promijeni ono što je pročitao.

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

Imena u izrazu razrješuju se ovim redom:

| Ime | Znači |
|---|---|
| `self` | widget na kojem je redak |
| `parent` | roditelj tog widgeta |
| `root` | komponenta koju dokument deklarira |
| svojstvo samog widgeta (`width`, `text`) | to svojstvo |
| `id` | to dijete korijena |
| sve ostalo | globalno ime: ugrađeno ime ili uvoz |

Golo ime najprije znači vlastito svojstvo widgeta: ispod `Label`, `text` je natpis oznake čak i ako postoji
`id: text`. Napišite `root.text` da dođete do djeteta.

Redak koji ne čita ništa reaktivno obična je dodjela (`width: 11`). Redak koji čita uvezeni modul ili objekt
(`SETTINGS.interface.clock`) vezan je, jer se to može promijeniti.

## Jednokratno postavljanje: `name = expression`

`=` umjesto `:` izračunava izraz jednom, dok se widget gradi, i dodjeljuje rezultat. Koristite ga za svojstvo koje
widget sam kasnije mijenja (putanju ploče, pravokutnik prozora), što bi vezanje zabranilo.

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

Dodjela preko živog vezanja baca iznimku, pa ništa što navigira svojstvom ne smije ga vezati.

## Deklaracije

Pet direktiva deklarira stvari na klasi korijena. Sve su retci korijenskog bloka.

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

- Vrijednosti `property` su izrazi; tip se zaključuje iz zadane vrijednosti.
- Vrijednosti `style_property` vrijednosti su stilske tablice, a ne Python: `auto | none`, `0`, `true`.
- Ciljevi `alias` jesu `id.attribute`, jednu razinu duboko. Vezanje dodijeljeno preko aliasa izračunava se u odnosu
  na widget koji definira alias.
- `class` mora imenovati atribut koji osnovna klasa već ima, a njegova vrijednost smije koristiti samo uvoze.
- `event Submitted` daje klasi unos u `emits` i ime rukovatelja, `on_submitted`. Događaj koji odašilje Python
  polovica deklarira se u Pythonu, nikad na oba mjesta.

## Rukovatelji

`on_<event>: statement` na widgetu jest jednoretčani rukovatelj (handler). Njegov je jedini argument `event`; uvijek
troši događaj. `await` je dopušten.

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

- Redak smije obrađivati samo događaj koji klasa widgeta odašilje (`Button` odašilje `ClickEvent`, dakle `on_click`).
- Sve što je dulje od jedne naredbe jest metoda u Python polovici, koju redak poziva.
- Da biste iz rukovatelja pokrenuli dijaloški okvir, predajte ga `spawn`: `on_click: root.spawn(root.edit_link())`.
  Nikad ne čekajte (await) dijaloški okvir unutar rukovatelja.

Svako dijete s `id` dobiva i metodu `on_<id>_<event>` za svaki događaj koji njegova klasa odašilje. Generirana
metoda ne radi ništa; nadjačajte je u Python polovici:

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

Izričiti redak `on_click:` na tom djetetu zamjenjuje put kroz `on_browse_click`.

## Ugrađeni oblik djeteta

Zaglavlje djeteta može nositi njegova svojstva kao imenovane argumente. Svaki postaje redak svojstva koji zamjenjuje,
pa je rezultat isti kao u obliku bloka. Tijelo i dalje može slijediti.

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

U zaglavlju nije dopušteno: `id=`, `on_*=` i blokovi (`style`, `keys`, `anchors`, `when`). Korijenski blok nema
ugrađeni oblik.

## `style:`

Blok `style:` na bilo kojem widgetu skup je deklaracija stilske tablice samo za taj widget. Provjerava se pri
izgradnji; `$variables` razrješuju se kada se program pokrene. Vidi [Stilske tablice](06-stylesheets.md).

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

Samo na korijenu: tablica tipki komponente, specifikacija tipke u naredbu.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` je akord: dvije tipke jedna za drugom. Vidi [Događaji, naredbe i tipke](05-events-commands-keys.md).

## `commands:`

Samo na korijenu: naredbe koje ova komponenta obrađuje, svaka jednom naredbom (statement). Retci `enabled:` i
`checked:` ispod naredbe govore kada se ona može izvršiti i označava li je izbornik kvačicom.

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

Svaki se redak prevodi u metodu kojoj se naredba isporučuje (`on_zoom_window`, `on_clear`). Rukovatelj kojem treba
više od jedne naredbe, ili koji mora odbiti naredbu, ostaje u Pythonu.

## `anchors:`

Gdje widget stoji, izraženo rubovima. Izgradnja ih pretvara u vezanja `x`/`y`/`width`/`height`.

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

| Ključ | Znači |
|---|---|
| `left`, `top` | odmak od početnog ruba roditelja |
| `right`, `bottom` | odmak od završnog ruba roditelja; sam, widget zadržava svoju veličinu |
| `after: id + gap`, `below: id + gap` | toliko iza završnog ruba susjeda |
| `before: id + gap`, `above: id + gap` | toliko prije početnog ruba susjeda |
| početak i kraj na jednoj osi | rastezanje između njih |
| `fill: N` | sva četiri odmaka |
| `center: horizontal`, `vertical`, `both` | centrirano u roditelju |

Usidrena strana ne može se ujedno napisati kao redak svojstva. Djecu rasporeda smješta raspored i ona ne primaju
sidra.

## Blokovi `when`

`when CONDITION:` sadrži retke svojstava (i najviše jedan blok `anchors:`) koji zamjenjuju vlastite retke widgeta dok
uvjet vrijedi. Svaki redak koji zamjenjuje mora biti napisan i izvan njega.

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

Više blokova `when`: pobjeđuje prvi čiji uvjet vrijedi.

## Rezervirana imena

- `self`, `root`, `parent` i `event` imaju značenje u svakom izrazu; nijedan id, svojstvo ili uvoz ne smije ih
  zauzeti.
- `when` je ključna riječ; nijedno svojstvo ni id ne smije se tako zvati.
- Sve što generator piše za sebe počinje s `_`, pa je svako drugo ime slobodno.

## Natpisi se prevode

Znakovni literal predan svojstvu `text`, `title`, `label_text`, `items` ili `prompt` prevodi se automatski i prati
promjenu jezika. Nizovi ostalih svojstava (`key:`, `history_id:`) imena su i ostaju kako su napisani. Vidi
[Prijevod i tekst zdesna nalijevo](13-i18n.md).
