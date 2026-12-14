<!-- source: cb0792a55b81 -->
# ContextMenu

Ang sariling menu ng isang widget, binubuksan kung saan ito itinuturo ng user: right-click, ang Menu key o Shift+F10. Isang paglihis: walang ganito ang DOS Navigator at ang Turbo Vision. Dalawang bahagi: ang `ContextMenu`, isang [SubMenu](menu-bar.md#submenu-menuitem-at-menuline) na idineklara bilang child ng widget na pinagmamay-arian nito, na hindi kailanman sumasali sa menu bar; at ang `ContextMenuHost`, ang mixin na nagbubukas nito sa isang [PopupMenu](popup-menu.md) at nagpapatakbo mula sa host ng utos na napili.

![Isang listahan sa isang window na bukas ang context menu nito sa ibabaw ng isang hilera](../../en/widgets/shots/context-menu.svg)

## Sa markup

Hindi kailangan ng [Window](window.md) ng mixin: ang `local_menu` nito ang menu na binubuksan nito. Pangalanan doon ang isang child na `ContextMenu`, o isang `SubMenu` na ipinapakita rin ng bar, upang iisang listahan ang dalawa:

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

May sariling *I-cut*, *Kopyahin*, *I-paste*, *I-clear* at *Piliin lahat* ang [InputLine](input-line.md).

## Sa Python

Anumang ibang widget ay nagha-halo ng `ContextMenuHost` at may hawak na child na `ContextMenu`:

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

Pinapatakbo ang napiling utos mula sa host, hindi mula sa kung anuman ang may hawak ng keyboard, kaya ang mga `on_*` handler at `commands:` ng host ang sumasagot dito.

## Ang mga hook

Maaaring i-override ng host ang mga ito; bawat isa ay may default.

| Method | Default | Ano ito |
|---|---|---|
| `context_menu()` | ang unang nakikitang child na `ContextMenu` | Ang menu na ipapakita ngayon, o None kung wala. I-override upang bumuo ng isang nakadepende sa nasa ilalim ng pointer. |
| `prepare_context(x, y)` | wala | Ilipat ang sariling cursor ng host sa isang click, bago bumukas ang kahon. |
| `context_point()` | sa ilalim ng caret, kung hindi ay `(1, 1)` | Kung saan binubuksan ng keyboard ang kahon. |
| `context_focus` | `True` | Kung ibinibigay ng pagbubukas ng menu ang keyboard sa host. |

Ang host na nagbibigay ng ibang kahulugan sa kanang button ay nagbabalik ng None mula sa `context_menu()` para sa isang click.

Nagdaragdag ang ibang code ng mga entry sa bawat host ng isang class gamit ang `contribute(HostClass, add)`, kung saan idinadagdag ng `add(host, menu)` ang mga ito; inaalis muli ang mga ito kapag nagsara ang kahon, at binabawi ng `withdraw()` ang idinagdag.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Right click | Maghanda sa pointer, pagkatapos ay buksan doon ang menu |
| Menu, Shift+F10 | Ang utos na `ShowContextMenu`: buksan ito sa `context_point()` |

Sa kahon, ang mga key ay sa isang [PopupMenu](popup-menu.md), at pumipili rin ang kanang button.

## Tingnan din

- [`ContextMenu` sa sanggunian ng library](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Mga window at menu](../10-windows-and-menus.md)
