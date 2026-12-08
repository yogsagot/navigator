<!-- source: a4f4642c6a46 -->
# Jezik `.nml`

Dokument `.nml` deklarira en razred gradnika: njegove lastnosti, njegove otroke in njihovo postavitev ter enovrstične
odzive na dogodke. Gradnja ga pretvori v Python (glejte [Komponente](08-components.md)). Skladnja temelji na zamikih,
kot pri Kivyju; model je QML-ov: drevo gradnikov, katerih vrednosti lastnosti so izrazi, ki ostajajo ažurni.

## Celoten dokument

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

Od zgoraj navzdol: uvozi Pythona, dokumentacijski komentar `#:`, korenski blok, ki poimenuje razred in njegov osnovni
razred, deklarirana lastnost, tri vrstice, ki nastavijo lastnosti, ki jih deklarira osnovni razred, nato trije
otroci, vsak v svojem bloku.

## Leksikalna pravila

- Bloke tvorijo zamiki s presledki. Tabulator je napaka.
- Vrstica, ki se konča z `:` in za tem nima ničesar, odpre blok.
- Logična vrstica se nadaljuje le, dokler je odprt oklepaj, kot v Pythonu.
- `#` začne komentar le, če mu sledi presledek, konec vrstice ali `:`, zato je `#1e1e2e` v bloku `style:` barva.
- Vrstice `#:` neposredno nad deklaracijo, vrstico lastnosti ali otrokom so njegova dokumentacija. Generator jih
  prepiše v Python, ki ga ustvari.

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

## Uvozi in korenski blok

Dokument poimenuje svoje tipe z običajnimi vrsticami Pythona `from ... import ...`, ki se dobesedno prepišejo v
generirani modul. `import *` in `from __future__` sta zavrnjena.

Glava korenskega bloka poimenuje razred. `Name(Base):` izpelje razred iz uvoženega razreda; golo `Name:` ga izpelje
iz [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Korenski blok nima `id`: v vsakem izrazu je `root`.
- Pišite golo `Banner:`, nikoli `Banner(Widget):`; poimenovan osnovni razred mora biti uvožen.
- Tip otroka mora biti mogoče ustvariti brez argumentov: blok otroka se prevede v `Type(parent=self)`.

## Otroci in id-ji

Glava z veliko začetnico znotraj bloka je otroški gradnik. `id` ga naredi za atribut korena, dosegljiv iz vsakega
izraza v dokumentu in iz polovice v Pythonu.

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

- Id je v dokumentu edinstven in ne sme zakriti lastnosti korena (`name` je `Widget.name`, zato je zavrnjen).
- V Pythonu je otrok `prompt.query`.

## Vrstice lastnosti

`name: expression` nastavi lastnost. Izraz, ki bere kar koli reaktivnega, postane **vezava**: znova se izračuna
vsakič, ko se spremeni, kar je prebral.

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

Imena v izrazu se razrešujejo v tem vrstnem redu:

| Ime | Pomeni |
|---|---|
| `self` | gradnik, na katerem je vrstica |
| `parent` | starša tega gradnika |
| `root` | komponento, ki jo dokument deklarira |
| lastnost gradnika samega (`width`, `text`) | to lastnost |
| `id` | tega otroka korena |
| karkoli drugega | globalno ime: vgrajeno ime ali uvoz |

Golo ime najprej pomeni lastnost gradnika samega: pod `Label` je `text` napis oznake, tudi če obstaja `id: text`.
Za dostop do otroka pišite `root.text`.

Vrstica, ki ne bere ničesar reaktivnega, je navadna prireditev (`width: 11`). Vrstica, ki bere uvožen modul ali
objekt (`SETTINGS.interface.clock`), je vezana, ker se ta lahko spremeni.

## Nastavi enkrat: `name = expression`

`=` namesto `:` izračuna izraz enkrat, ko se gradnik gradi, in priredi rezultat. Uporabite ga za lastnost, ki jo
gradnik pozneje spreminja sam (pot plošče, pravokotnik okna), kar bi vezava prepovedala.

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

Prirejanje čez živo vezavo sproži izjemo, zato česar koli, kar lastnost spreminja med navigacijo, ne smete vezati.

## Deklaracije

Pet vrstic z direktivami deklarira stvari na razredu korena. Vse so vrstice korenskega bloka.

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

- Vrednosti `property` so izrazi; tip se izpelje iz privzete vrednosti.
- Vrednosti `style_property` so vrednosti slogovne datoteke, ne Python: `auto | none`, `0`, `true`.
- Cilji `alias` so `id.attribute`, en nivo globoko. Vezava, prirejena prek vzdevka, se izračuna glede na gradnik, ki
  vzdevek deklarira.
- `class` mora poimenovati atribut, ki ga osnovni razred že ima, njegova vrednost pa sme uporabljati le uvoze.
- `event Submitted` da razredu vnos v `emits` in ime obravnavalnika `on_submitted`. Dogodek, ki ga oddaja polovica v
  Pythonu, se namesto tega deklarira v Pythonu, nikoli na obeh mestih.

## Obravnavalniki

`on_<event>: statement` na gradniku je enovrstični obravnavalnik. Njegov edini argument je `event`; dogodek vedno
porabi. `await` je dovoljen.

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

- Vrstica sme obravnavati le dogodek, ki ga oddaja razred gradnika (`Button` oddaja `ClickEvent`, zato `on_click`).
- Vse, kar je daljše od enega stavka, je metoda v polovici v Pythonu, ki jo vrstica pokliče.
- Če želite iz obravnavalnika zagnati pogovorno okno, ga predajte `spawn`: `on_click: root.spawn(root.edit_link())`.
  Znotraj obravnavalnika nikoli ne čakajte (await) na pogovorno okno.

Vsak otrok z `id` dobi tudi metodo `on_<id>_<event>` za vsak dogodek, ki ga oddaja njegov razred. Generirana metoda
ne naredi ničesar; preglasite jo v polovici v Pythonu:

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

Izrecna vrstica `on_click:` na tem otroku nadomesti pot `on_browse_click`.

## Vrstična oblika otroka

Glava otroka lahko nosi njegove lastnosti kot imenske argumente. Vsak postane vrstica lastnosti, ki jo predstavlja,
zato je rezultat enak kot v blokovni obliki. Telo lahko še vedno sledi.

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

V glavi niso dovoljeni: `id=`, `on_*=` in bloki (`style`, `keys`, `anchors`, `when`). Korenski blok vrstične oblike
nima.

## `style:`

Blok `style:` na katerem koli gradniku je nabor deklaracij slogovne datoteke samo za ta gradnik. Preveri se ob gradnji;
`$variables` se razrešijo, ko program teče. Glejte [Slogovne datoteke](06-stylesheets.md).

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

Samo na korenu: tabela tipk komponente, opis tipke v ukaz.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` je akord: dve tipki zapored. Glejte [Dogodki, ukazi in tipke](05-events-commands-keys.md).

## `commands:`

Samo na korenu: ukazi, ki jih ta komponenta obravnava, vsak z enim stavkom. Vrstici `enabled:` in `checked:` pod
ukazom povesta, kdaj se lahko izvede in ali ga meni označi s kljukico.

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

Vsaka vrstica se prevede v metodo, ki ji je ukaz dostavljen (`on_zoom_window`, `on_clear`). Obravnavalnik, ki
potrebuje več kot en stavek ali mora ukaz zavrniti, ostane v Pythonu.

## `anchors:`

Kje gradnik stoji, izraženo z robovi. Gradnja jih pretvori v vezave `x`/`y`/`width`/`height`.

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

| Ključ | Pomeni |
|---|---|
| `left`, `top` | odmik od začetnega roba starša |
| `right`, `bottom` | odmik od končnega roba starša; sam zase gradnik obdrži svojo velikost |
| `after: id + gap`, `below: id + gap` | toliko za končnim robom sorodnika |
| `before: id + gap`, `above: id + gap` | toliko pred začetnim robom sorodnika |
| začetek in konec na isti osi | raztegne med njima |
| `fill: N` | vsi štirje odmiki |
| `center: horizontal`, `vertical`, `both` | sredinsko v staršu |

Zasidrane stranice ni mogoče hkrati zapisati še kot vrstico lastnosti. Otroke postavitve (layout) razporedi
postavitev sama, zato nimajo sider.

## Bloki `when`

`when CONDITION:` vsebuje vrstice lastnosti (in največ en blok `anchors:`), ki nadomestijo gradnikove lastne, dokler
pogoj velja. Vsaka vrstica, ki jo nadomesti, mora biti zapisana tudi zunaj njega.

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

Več blokov `when`: zmaga prvi, katerega pogoj velja.

## Rezervirana imena

- `self`, `root`, `parent` in `event` nekaj pomenijo v vsakem izrazu; noben id, lastnost ali uvoz jih ne sme
  prevzeti.
- `when` je ključna beseda; nobena lastnost ali id se ne sme tako imenovati.
- Vse, kar generator zapiše zase, se začne z `_`, zato je vsako drugo ime prosto.

## Napisi se prevajajo

Nizovni literal, podan lastnostim `text`, `title`, `label_text`, `items` ali `prompt`, se samodejno prevede in sledi
menjavi jezika. Nizi drugih lastnosti (`key:`, `history_id:`) so imena in ostanejo, kot so zapisani. Glejte
[Prevod in besedilo od desne proti levi](13-i18n.md).
