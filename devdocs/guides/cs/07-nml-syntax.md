<!-- source: a4f4642c6a46 -->
# Jazyk `.nml`

Dokument `.nml` deklaruje jednu třídu widgetu: její vlastnosti, její potomky a jejich umístění a jednořádkové reakce
na události. Sestavení z něj udělá Python (viz [Komponenty](08-components.md)). Syntaxe je založená na odsazení,
podobně jako v Kivy; model je převzatý z QML: strom widgetů, jejichž hodnoty vlastností jsou výrazy, které zůstávají
aktuální.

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

Odshora dolů: importy Pythonu, dokumentační komentář `#:`, kořenový blok pojmenovávající třídu a její základ,
deklarovaná vlastnost, tři řádky nastavující vlastnosti, které deklaruje základní třída, a pak tři potomci, každý ve
vlastním bloku.

## Lexikální pravidla

- Bloky se tvoří odsazením, mezerami. Tabulátor je chyba.
- Řádek končící `:`, za nímž nic nenásleduje, otevírá blok.
- Logický řádek pokračuje jen tehdy, je-li otevřená závorka, stejně jako v Pythonu.
- `#` zahajuje komentář jen tehdy, následuje-li mezera, konec řádku nebo `:`, takže `#1e1e2e` v bloku `style:` je
  barva.
- Řádky `#:` přímo nad deklarací, řádkem vlastnosti nebo potomkem jsou jeho dokumentace. Generátor je kopíruje do
  Pythonu, který píše.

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

## Importy a kořenový blok

Dokument pojmenovává své typy obyčejnými řádky Pythonu `from ... import ...`, které se doslova kopírují do
generovaného modulu. `import *` a `from __future__` jsou odmítnuty.

Hlavička kořenového bloku pojmenovává třídu. `Name(Base):` dědí z importované třídy; holé `Name:` dědí z
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Kořenový blok nemá `id`: v každém výrazu je to `root`.
- Pište holé `Banner:`, nikdy `Banner(Widget):`; pojmenovaný základ musí být importován.
- Typ potomka musí jít vytvořit bez argumentů: blok potomka se kompiluje na `Type(parent=self)`.

## Potomci a id

Hlavička s velkým počátečním písmenem uvnitř bloku je widget potomka. `id` z něj dělá atribut kořene, dostupný
z každého výrazu v dokumentu i z pythonovské poloviny.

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

- Id je v dokumentu jedinečné a nesmí zastínit vlastnost kořene (`name` je `Widget.name`, proto je odmítnuto).
- V Pythonu je potomek `prompt.query`.

## Řádky vlastností

`name: expression` nastavuje vlastnost. Výraz, který čte cokoli reaktivního, se stává **vazbou**: vyhodnotí se znovu
pokaždé, když se změní to, co četl.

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

Jména ve výrazu se vyhledávají v tomto pořadí:

| Jméno | Znamená |
|---|---|
| `self` | widget, na kterém je řádek |
| `parent` | rodič tohoto widgetu |
| `root` | komponenta, kterou dokument deklaruje |
| vlastnost samotného widgetu (`width`, `text`) | tuto vlastnost |
| `id` | tohoto potomka kořene |
| cokoli jiného | globální jméno: vestavěnou funkci nebo import |

Holé jméno znamená nejprve vlastní vlastnost widgetu: pod `Label` je `text` popisek štítku, i když existuje
`id: text`. K potomkovi se dostanete zápisem `root.text`.

Řádek, který nečte nic reaktivního, je prosté přiřazení (`width: 11`). Řádek čtoucí importovaný modul nebo objekt
(`SETTINGS.interface.clock`) je navázán, protože se to může změnit.

## Nastavit jednou: `name = expression`

`=` místo `:` vyhodnotí výraz jednou, při sestavování widgetu, a přiřadí výsledek. Použijte to pro vlastnost, kterou
widget později mění sám (cestu panelu, obdélník okna), což by vazba zakázala.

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

Přiřazení přes živou vazbu vyvolá výjimku, takže vlastnost, kterou widget mění navigací, nesmí být navázána.

## Deklarace

Pět direktiv deklaruje věci na třídě kořene. Všechny jsou řádky kořenového bloku.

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

- Hodnoty `property` jsou výrazy; typ se odvodí z výchozí hodnoty.
- Hodnoty `style_property` jsou hodnoty šablony stylů, ne Python: `auto | none`, `0`, `true`.
- Cílem `alias` je `id.attribute`, jen o jednu úroveň hlouběji. Vazba přiřazená přes alias se vyhodnocuje vůči
  widgetu, který alias definuje.
- `class` musí jmenovat atribut, který základní třída už má, a jeho hodnota smí používat jen importy.
- `event Submitted` dá třídě položku `emits` a jméno obsluhy, `on_submitted`. Událost, kterou vysílá pythonovská
  polovina, se deklaruje v Pythonu, nikdy na obou místech.

## Obsluhy

`on_<event>: statement` na widgetu je jednořádková obsluha. Jejím jediným argumentem je `event`; událost vždy
spotřebuje. `await` je povolen.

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

- Řádek smí obsluhovat jen událost, kterou třída widgetu vysílá (`Button` vysílá `ClickEvent`, tedy `on_click`).
- Cokoli delšího než jeden příkaz je metoda v pythonovské polovině, kterou řádek zavolá.
- Chcete-li z obsluhy spustit dialogové okno, předejte ho `spawn`: `on_click: root.spawn(root.edit_link())`. Nikdy
  na dialogové okno uvnitř obsluhy nečekejte pomocí `await`.

Každý potomek s `id` navíc dostane metodu `on_<id>_<event>` pro každou událost, kterou jeho třída vysílá. Generovaná
metoda nedělá nic; přepište ji v pythonovské polovině:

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

Explicitní řádek `on_click:` na tomto potomkovi nahradí cestu přes `on_browse_click`.

## Inline forma potomka

Hlavička potomka může nést jeho vlastnosti jako pojmenované argumenty. Každý se stane řádkem vlastnosti, který
zastupuje, takže výsledek je stejný jako u blokové formy. Tělo může přesto následovat.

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

V hlavičce nejsou povoleny: `id=`, `on_*=` a bloky (`style`, `keys`, `anchors`, `when`). Kořenový blok inline formu
nemá.

## `style:`

Blok `style:` na libovolném widgetu je sada deklarací šablony stylů jen pro tento widget. Kontroluje se při sestavení;
`$variables` se vyhodnocují až za běhu programu. Viz [Šablony stylů](06-stylesheets.md).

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

Jen na kořeni: tabulka kláves komponenty, specifikace klávesy na příkaz.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` je akord: dvě klávesy po sobě. Viz [Události, příkazy a klávesy](05-events-commands-keys.md).

## `commands:`

Jen na kořeni: příkazy, které tato komponenta obsluhuje, každý jedním příkazem jazyka. Řádky `enabled:` a `checked:`
pod příkazem říkají, kdy jej lze spustit a zda jej nabídka zaškrtne.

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

Každý řádek se kompiluje na metodu, které se příkaz doručí (`on_zoom_window`, `on_clear`). Obsluha, která potřebuje
víc než jeden příkaz jazyka nebo musí příkaz odmítnout, zůstává v Pythonu.

## `anchors:`

Kde widget sedí, vyjádřeno okraji. Sestavení z nich udělá vazby `x`/`y`/`width`/`height`.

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

| Klíč | Znamená |
|---|---|
| `left`, `top` | odsazení od počátečního okraje rodiče |
| `right`, `bottom` | odsazení od koncového okraje rodiče; je-li uvedeno samo, widget si ponechá svou velikost |
| `after: id + gap`, `below: id + gap` | o tolik za koncovým okrajem sourozence |
| `before: id + gap`, `above: id + gap` | o tolik před počátečním okrajem sourozence |
| začátek a konec na jedné ose | roztažení mezi nimi |
| `fill: N` | všechna čtyři odsazení |
| `center: horizontal`, `vertical`, `both` | vystředění v rodiči |

Ukotvenou stranu nelze zároveň zapsat jako řádek vlastnosti. Potomky rozvržení umísťuje rozvržení a kotvy nepřijímají.

## Bloky `when`

`when CONDITION:` obsahuje řádky vlastností (a nejvýše jeden blok `anchors:`), které nahrazují vlastní řádky widgetu,
dokud podmínka platí. Každý řádek, který nahrazuje, musí být zapsán i mimo něj.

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

Několik bloků `when`: vyhrává první, jehož podmínka platí.

## Vyhrazená jména

- `self`, `root`, `parent` a `event` mají význam v každém výrazu; žádné id, vlastnost ani import je nesmí použít.
- `when` je klíčové slovo; žádná vlastnost ani id se tak nesmí jmenovat.
- Vše, co generátor píše pro sebe, začíná `_`, takže každé jiné jméno je volné.

## Popisky se překládají

Řetězcový literál předaný vlastnostem `text`, `title`, `label_text`, `items` nebo `prompt` se automaticky překládá
a sleduje změnu jazyka. Řetězce jiných vlastností (`key:`, `history_id:`) jsou jména a zůstávají, jak jsou zapsány.
Viz [Překlad a text zprava doleva](13-i18n.md).
