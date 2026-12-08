<!-- source: a4f4642c6a46 -->
# Jazyk `.nml`

Dokument `.nml` deklaruje jednu triedu widgetu: jej vlastnosti, jej potomkov a ich umiestnenie a jednoriadkové
reakcie na udalosti. Zostavenie z neho urobí Python (pozri [Komponenty](08-components.md)). Syntax je založená na
odsadení ako v Kivy; model je z QML: strom widgetov, ktorých hodnoty vlastností sú výrazy, ktoré zostávajú aktuálne.

## Celý dokument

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

Zhora nadol: importy Pythonu, dokumentačný komentár `#:`, koreňový blok, ktorý menuje triedu a jej základ,
deklarovaná vlastnosť, tri riadky nastavujúce vlastnosti, ktoré deklaruje základ, a potom traja potomkovia, každý vo
vlastnom bloku.

## Lexikálne pravidlá

- Bloky sa tvoria odsadením, medzerami. Tabulátor je chyba.
- Riadok, ktorý končí `:` a nič za ním nenasleduje, otvára blok.
- Logický riadok pokračuje, len kým je otvorená zátvorka, ako v Pythone.
- `#` začína komentár, len keď za ním nasleduje medzera, koniec riadka alebo `:`, takže `#1e1e2e` v bloku `style:`
  je farba.
- Riadky `#:` priamo nad deklaráciou, riadkom vlastnosti alebo potomkom sú ich dokumentácia. Generátor ich skopíruje
  do Pythonu, ktorý zapíše.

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

## Importy a koreňový blok

Dokument pomenúva svoje typy obyčajnými riadkami Pythonu `from ... import ...`, ktoré sa doslovne skopírujú do
generovaného modulu. `import *` a `from __future__` sa odmietnu.

Hlavička koreňového bloku menuje triedu. `Name(Base):` dedí z importovanej triedy; holé `Name:` dedí z
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Koreňový blok nemá `id`: v každom výraze je to `root`.
- Píšte holé `Banner:`, nikdy `Banner(Widget):`; pomenovaný základ musí byť importovaný.
- Typ potomka sa musí dať vytvoriť bez argumentov: blok potomka sa skompiluje na `Type(parent=self)`.

## Potomkovia a id

Hlavička s veľkým začiatočným písmenom vnútri bloku je widget-potomok. `id` z neho urobí atribút koreňa, dostupný
z každého výrazu v dokumente aj z pythonovej polovice.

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

- Id je v dokumente jedinečné a nesmie zakrývať vlastnosť koreňa (`name` je `Widget.name`, preto sa odmietne).
- V Pythone je potomok `prompt.query`.

## Riadky vlastností

`name: expression` nastaví vlastnosť. Výraz, ktorý číta čokoľvek reaktívne, sa stane **väzbou**: vyhodnotí sa znova
vždy, keď sa zmení to, čo čítal.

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

Mená vo výraze sa vyhodnocujú v tomto poradí:

| Meno | Znamená |
|---|---|
| `self` | widget, na ktorom je riadok |
| `parent` | rodiča tohto widgetu |
| `root` | komponent, ktorý dokument deklaruje |
| vlastnosť samotného widgetu (`width`, `text`) | túto vlastnosť |
| `id` | tohto potomka koreňa |
| čokoľvek iné | globálne meno: vstavanú funkciu alebo import |

Holé meno znamená najprv vlastnú vlastnosť widgetu: pod `Label` je `text` popis návestia, aj keď existuje
`id: text`. Na potomka sa dostanete zápisom `root.text`.

Riadok, ktorý nečíta nič reaktívne, je obyčajné priradenie (`width: 11`). Riadok, ktorý číta importovaný modul alebo
objekt (`SETTINGS.interface.clock`), je naviazaný, pretože ten sa môže zmeniť.

## Nastaviť raz: `name = expression`

`=` namiesto `:` vyhodnotí výraz raz, počas vytvárania widgetu, a výsledok priradí. Použite ho pre vlastnosť, ktorú
widget neskôr mení sám (cesta panelu, obdĺžnik okna), čo by väzba zakázala.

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

Priradenie cez živú väzbu vyvolá výnimku, preto vlastnosť, ktorú widget pri navigácii mení, sa nesmie viazať.

## Deklarácie

Päť direktívnych riadkov deklaruje veci na triede koreňa. Všetky sú riadkami koreňového bloku.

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

- Hodnoty `property` sú výrazy; typ sa odvodí z predvolenej hodnoty.
- Hodnoty `style_property` sú hodnoty šablóny štýlov, nie Python: `auto | none`, `0`, `true`.
- Ciele `alias` sú `id.attribute`, jedna úroveň hĺbky. Väzba priradená cez alias sa vyhodnocuje voči widgetu, ktorý
  alias má.
- `class` musí menovať atribút, ktorý základ už má, a jeho hodnota smie používať len importy.
- `event Submitted` dá triede položku v `emits` a meno obsluhy, `on_submitted`. Udalosť, ktorú vysiela pythonová
  polovica, sa deklaruje v Pythone, nikdy na oboch miestach.

## Obsluhy

`on_<event>: statement` na widgete je jednoriadková obsluha. Jej jediný argument je `event`; udalosť vždy spotrebuje.
`await` je dovolené.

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

- Riadok smie obsluhovať len udalosť, ktorú trieda widgetu vysiela (`Button` vysiela `ClickEvent`, teda `on_click`).
- Čokoľvek dlhšie ako jeden príkaz je metóda v pythonovej polovici, ktorú riadok zavolá.
- Ak chcete z obsluhy spustiť dialógové okno, odovzdajte ho `spawn`: `on_click: root.spawn(root.edit_link())`.
  Nikdy nečakajte (await) na dialóg vnútri obsluhy.

Každý potomok s `id` dostane aj metódu `on_<id>_<event>` pre každú udalosť, ktorú jeho trieda vysiela. Vygenerovaná
nerobí nič; prepíšte ju v pythonovej polovici:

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

Explicitný riadok `on_click:` na tomto potomkovi nahradí cestu cez `on_browse_click`.

## Vnorený tvar potomka

Hlavička potomka môže niesť jeho vlastnosti ako kľúčové argumenty. Každý sa stane riadkom vlastnosti, ktorý
zastupuje, takže výsledok je rovnaký ako pri tvare bloku. Telo môže stále nasledovať.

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

V hlavičke nie sú dovolené: `id=`, `on_*=` a bloky (`style`, `keys`, `anchors`, `when`). Koreňový blok vnorený
tvar nemá.

## `style:`

Blok `style:` na ľubovoľnom widgete je sada deklarácií šablóny štýlov len pre tento widget. Kontroluje sa pri
zostavení; `$variables` sa vyhodnotia pri behu programu. Pozri [Šablóny štýlov](06-stylesheets.md).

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

Len na koreni: tabuľka klávesov komponentu, špecifikácia klávesu na príkaz.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` je akord: dva klávesy po sebe. Pozri [Udalosti, príkazy a klávesy](05-events-commands-keys.md).

## `commands:`

Len na koreni: príkazy, ktoré tento komponent obsluhuje, každý jedným príkazom jazyka. Riadky `enabled:` a `checked:`
pod príkazom hovoria, kedy sa môže spustiť a či ho ponuka označí ako začiarknutý.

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

Každý riadok sa skompiluje na metódu, ktorej sa príkaz doručí (`on_zoom_window`, `on_clear`). Obsluha, ktorá
potrebuje viac ako jeden príkaz jazyka alebo musí príkaz odmietnuť, zostáva v Pythone.

## `anchors:`

Kde widget sedí, vyjadrené okrajmi. Zostavenie ich premení na väzby `x`/`y`/`width`/`height`.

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

| Kľúč | Znamená |
|---|---|
| `left`, `top` | odsadenie od počiatočného okraja rodiča |
| `right`, `bottom` | odsadenie od koncového okraja rodiča; samotné nechá widgetu jeho veľkosť |
| `after: id + gap`, `below: id + gap` | toľko za koncovým okrajom súrodenca |
| `before: id + gap`, `above: id + gap` | toľko pred počiatočným okrajom súrodenca |
| počiatok a koniec na jednej osi | roztiahnuť medzi nimi |
| `fill: N` | všetky štyri odsadenia |
| `center: horizontal`, `vertical`, `both` | vycentrovaný v rodičovi |

Ukotvená strana sa nedá zároveň zapísať ako riadok vlastnosti. Potomkov rozloženia umiestňuje rozloženie a kotvy
nemajú.

## Bloky `when`

`when CONDITION:` obsahuje riadky vlastností (a najviac jeden blok `anchors:`), ktoré nahrádzajú vlastné riadky
widgetu, kým podmienka platí. Každý riadok, ktorý nahrádza, musí byť zapísaný aj mimo neho.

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

Pri viacerých blokoch `when` vyhráva prvý, ktorého podmienka platí.

## Vyhradené mená

- `self`, `root`, `parent` a `event` majú význam v každom výraze; žiadne id, vlastnosť ani import ich nesmie použiť.
- `when` je kľúčové slovo; žiadna vlastnosť ani id sa tak nesmie volať.
- Všetko, čo generátor zapisuje pre seba, začína `_`, takže každé iné meno je voľné.

## Popisy sa prekladajú

Reťazcový literál odovzdaný `text`, `title`, `label_text`, `items` alebo `prompt` sa prekladá automaticky a
nasleduje zmenu jazyka. Reťazce ostatných vlastností (`key:`, `history_id:`) sú mená a zostávajú tak, ako sú
napísané. Pozri [Preklad a text sprava doľava](13-i18n.md).
