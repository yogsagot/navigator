<!-- source: cb0792a55b81 -->
# ContextMenu

Paties valdiklio meniu, atveriamas ten, kur naudotojas į jį rodo: dešiniojo mygtuko spustelėjimu, klavišu Menu arba
Shift+F10. Nukrypimas: DOS Navigator ir Turbo Vision tokio neturėjo. Dvi dalys: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-ir-menuline), deklaruojamas kaip valdiklio, kuriam jis priklauso, vaikas ir
niekada neprisijungiantis prie meniu juostos; ir `ContextMenuHost`, priemaiša (mixin), kuri jį atveria
[PopupMenu](popup-menu.md) ir vykdo pasirinktą komandą iš šeimininko.

![Sąrašas lange su kontekstiniu meniu, atvertu virš eilutės](../../en/widgets/shots/context-menu.svg)

## Žymėjime

[Window](window.md) priemaišos nereikia: jo `local_menu` yra meniu, kurį jis atveria. Nurodykite ten `ContextMenu`
vaiką arba `SubMenu`, kurį rodo ir juosta, kad abu būtų vienas sąrašas:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md) turi savo „Iškirpti“, „Kopijuoti“, „Įdėti“, „Valyti“ ir „Žymėti viską“.

## Python kalba

Bet kuris kitas valdiklis įmaišo `ContextMenuHost` ir turi `ContextMenu` vaiką:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Pasirinkta komanda vykdoma iš šeimininko, o ne iš to, kas turėjo klaviatūrą, todėl į ją atsako šeimininko `on_*`
apdorojimo funkcijos ir `commands:`.

## Kabliukai

Šeimininkas gali juos perrašyti; kiekvienas turi numatytąją reikšmę.

| Metodas | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `context_menu()` | pirmasis matomas `ContextMenu` vaikas | Meniu, kurį rodyti dabar, arba None, jei jokio. Perrašykite, kad sukurtumėte meniu, priklausantį nuo to, kas yra po žymikliu. |
| `prepare_context(x, y)` | nieko | Perkelia paties šeimininko žymeklį prie spustelėjimo, prieš atsiveriant langeliui. |
| `context_point()` | po teksto žymekliu, kitaip `(1, 1)` | Kur langelį atveria klaviatūra. |
| `context_focus` | `True` | Ar meniu atvėrimas atiduoda šeimininkui klaviatūrą. |

Šeimininkas, kuriam dešinysis mygtukas reiškia ką kita, spustelėjimui grąžina None iš `context_menu()`.

Kitas kodas prideda punktų kiekvienam klasės šeimininkui per `contribute(HostClass, add)`, kur `add(host, menu)` juos
prideda; uždarius langelį jie vėl pašalinami, o `withdraw()` atšaukia įnašą.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Dešiniojo mygtuko spustelėjimas | Pasirengia ties žymikliu, tada ten atveria meniu |
| Menu, Shift+F10 | Komanda `ShowContextMenu`: atveria jį ties `context_point()` |

Langelyje galioja [PopupMenu](popup-menu.md) klavišai, o pasirinkti galima ir dešiniuoju mygtuku.

## Taip pat žr.

- [`ContextMenu` bibliotekos žinyne](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Langai ir meniu](../10-windows-and-menus.md)
