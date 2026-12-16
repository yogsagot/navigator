<!-- source: cb0792a55b81 -->
# ContextMenu

Сопственото мени на виџетот, отворено таму каде што корисникот покажува кон него: десен клик, тастерот Menu или
Shift+F10. Отстапување: DOS Navigator и Turbo Vision немаа такво. Два дела: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-и-menuline) декларирано како дете на виџетот на кој му припаѓа, кое никогаш
не се приклучува на лентата со менија; и `ContextMenuHost`, миксинот што го отвора во [PopupMenu](popup-menu.md) и
ја извршува избраната команда од домаќинот.

![Листа во прозорец со отворено контекстно мени над еден ред](../../en/widgets/shots/context-menu.svg)

## Во јазикот за означување

На [Window](window.md) не му треба миксин: неговото `local_menu` е менито што го отвора. Наведете таму дете
`ContextMenu`, или `SubMenu` што го прикажува и лентата, па двете се една листа:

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

[InputLine](input-line.md) има свои *Исечи*, *Копирај*, *Залепи*, *Исчисти* и *Избери сè*.

## Во Python

Секој друг виџет го вмешува `ContextMenuHost` и држи дете `ContextMenu`:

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

Избраната команда се извршува од домаќинот, а не од она што ја имало тастатурата, па на неа одговараат ракувачите
`on_*` и `commands:` на домаќинот.

## Куките

Домаќинот може да ги препокрие; секоја има основна вредност.

| Метод | Основно | Што е |
|---|---|---|
| `context_menu()` | првото видливо дете `ContextMenu` | Менито што треба да се прикаже сега, или None за ниедно. Препокријте го за да изградите мени што зависи од она што е под покажувачот. |
| `prepare_context(x, y)` | ништо | Го поместува сопствениот курсор на домаќинот на местото на кликот, пред да се отвори кутијата. |
| `context_point()` | под курсорот за текст, инаку `(1, 1)` | Каде тастатурата ја отвора кутијата. |
| `context_focus` | `True` | Дали отворањето на менито му ја дава тастатурата на домаќинот. |

Домаќин што на десното копче му дава друго значење враќа None од `context_menu()` за клик.

Друг код додава ставки на секој домаќин од една класа со `contribute(HostClass, add)`, каде што `add(host, menu)` ги
додава; тие повторно се вадат кога кутијата ќе се затвори, а `withdraw()` го повлекува придонесот.

## Тастери

| Тастер | Што прави |
|---|---|
| Десен клик | Подготвува кај покажувачот, па го отвора менито таму |
| Menu, Shift+F10 | Командата `ShowContextMenu`: го отвора кај `context_point()` |

Во кутијата тастерите се како кај [PopupMenu](popup-menu.md), а и десното копче избира.

## Видете исто така

- [`ContextMenu` во референцата за библиотеката](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Прозорци и менија](../10-windows-and-menus.md)
