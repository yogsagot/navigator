<!-- source: 805c5d2b0d41 -->
# Okna a nabídky

Okna leží na ploše [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) a překrývají se; každé je
[`Window`](../../reference/navml/widgets/window/window.md#window), které uživatel může přetáhnout, změnit mu velikost,
zvětšit a zavřít. Nabídky jsou stromy neviditelných widgetů položek, které zobrazuje
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) nebo
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Okno ve značkování

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 15
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

- **Obdélník je stav.** Přetažení, změna velikosti i zvětšení přiřazují `x`, `y`, `width` a `height`, takže jim
  dejte počáteční hodnoty pomocí `=`, nikdy vazbu.
- `first_focus` určuje ovládací prvek, na který přejde klávesnice, kdykoli se okno stane aktivním.
- `zoomable`, `resizable`, `closable` a `tileable` (všechny ve výchozím stavu zapnuté) vypínají jednotlivé části
  rámu okna.
- `zoomed = True` otevře okno přes celou plochu.

## Otevření, přenesení do popředí a zavření

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Volání | Co dělá |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | přidá okno navrch, očísluje ho a dá mu klávesnici |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | přenese okno do popředí a vrátí klávesnici ovládacímu prvku, který ji měl |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | umístí okno, ponechané na ploše a nad jeho minimální velikostí |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | vyplní plochu, nebo se vrátí zpět |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: šipky posouvají, Shift+šipky mění velikost, Enter ponechá, Esc vrátí zpět |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Okno > Dlaždice*, *Kaskáda*, *Zavřít vše* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | zavře okno, jako by o to požádal uživatel: nejdřív se zeptá, pokud okno musí |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | zavře okno hned, bez dotazů |

`Desktop.open_windows` je reaktivní n-tice oken, nahrazená, když se některé otevře nebo zavře; navažte se na ni, chcete-li
zobrazit všechna. *Okno > Seznam* (Alt+0) je příkaz `WindowManager`, který spouští plocha; vypisuje každé okno podle
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), kterou okno může přepsat.

Vlastní klávesy plochy: Ctrl+F5 velikost/přesun, Alt+Z zvětšení, F9/Shift+F9 další/předchozí, Ctrl+F4 zavřít,
Alt+0 seznam.

## Dotaz před zavřením

Okno, které má co ztratit, to oznámí v [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask),
která je synchronní, a zeptá se v
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), která smí zobrazit dialogové
okno. Prochází jimi ikona zavření, Ctrl+F4, *Zavřít vše* i ukončení programu.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## Lišta nabídek ve značkování

Nabídky se píší jako strom. `SubMenu` otevírá rozbalovací okno, `MenuItem` žádá o příkaz, `MenuLine` je oddělovač.
Zkrácený zápis drží každou položku na jednom řádku:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- Položka, jejíž příkaz právě nemůže nic spustit, je zašedlá; položka bez `command` je zašedlá vždy.
- `key` se zobrazuje, jen dokud příkaz neváže žádná tabulka kláves; navázaná klávesa se čte z vazby.
- `tooltip` se zobrazuje nad otevřenou nabídkou; `help_topic` je to, co ukáže F1, dokud je položka zvýrazněná.
- Znak ✓ u položky pochází z `checks()` příkazu (řádek `checked:` v bloku `commands:`); `ticked: True` ji zaškrtne
  bez ohledu na to.
- Každé podnabídce dejte `id`: podle něj ji najde Python (`main_menu.window`).

## Vlastní nabídka okna

`SubMenu`, které je potomkem okna, se připojí k liště, dokud je to okno aktivní, a umístí se podle `after`/`before`
(anglického popisku na liště). `local_menu` z téže nabídky udělá jeho nabídku pro pravé tlačítko myši a Shift+F10:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Lišta zobrazuje takové nabídky, když je jejím [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
toto okno; Navigator ho váže na aktivní okno plochy.

## Nabídky z Pythonu

`MenuBar` a `SubMenu` sdílejí metody třídy
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Kotvou (`before=`, `after=`,
`remove_entry`) je položka, její anglický popisek bez vlnovek, nebo příkaz.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Vyskakovací nabídky

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) zobrazí jedno `SubMenu` kdekoli
a odpoví vybraným `MenuItem`, nebo `None`. Stejně jako dialogové okno se spouští pomocí `spawn` a čeká se na ni až
tam.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Kontextové nabídky

Pravé tlačítko myši, klávesa Menu nebo Shift+F10 otevře kontextovou nabídku widgetu. Okno ji dostane z `local_menu`.
Každý jiný widget přimíchá
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) a drží potomka
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), který se k liště nikdy
nepřipojí:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

Vybraný příkaz se spustí z hostitele, ne z toho, co mělo klávesnici. Přepište
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), chcete-li
sestavit nabídku, která závisí na tom, co je pod ukazatelem.

## Paleta příkazů

Alt+Shift+P otevře paletu příkazů Navigatoru: každou povolenou i zašedlou položku `MenuItem` s příkazem, z místa,
kde byla klávesnice, a k tomu každý příkaz s titulkem, který tam váže některá tabulka kláves. Nový příkaz nepotřebuje
nic navíc, aby se v ní objevil: stačí položka nabídky nebo klávesová zkratka s `title`.
