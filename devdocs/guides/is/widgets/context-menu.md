<!-- source: cb0792a55b81 -->
# ContextMenu

Eigin valmynd viðmótshluta, opnuð þar sem notandinn bendir á hann: hægrismellur, Menu-lykillinn eða Shift+F10.
Frávik: DOS Navigator og Turbo Vision höfðu enga slíka. Tveir hlutar: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-og-menuline)
sem er skilgreind sem barn viðmótshlutans sem hún tilheyrir og fer aldrei á valmyndastikuna; og `ContextMenuHost`,
íblöndunarklasinn (mixin) sem opnar hana í [PopupMenu](popup-menu.md) og keyrir skipunina sem valin er frá hýslinum.

![Listi í glugga með samhengisvalmyndina opna yfir línu](../../en/widgets/shots/context-menu.svg)

## Í ívafi

[Window](window.md) þarf engan íblöndunarklasa: `local_menu` hans er valmyndin sem hann opnar. Nefndu þar barn af
gerðinni `ContextMenu`, eða `SubMenu` sem stikan sýnir líka, svo að þetta tvennt sé einn og sami listinn:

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

[InputLine](input-line.md) hefur sín eigin *Klippa*, *Afrita*, *Líma*, *Hreinsa* og *Velja allt*.

## Í Python

Allir aðrir viðmótshlutar blanda inn `ContextMenuHost` og hafa barn af gerðinni `ContextMenu`:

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

Valda skipunin keyrir frá hýslinum, ekki frá því sem hafði lyklaborðið, svo að meðhöndlarar `on_*` hýsilsins og
`commands:` hans svara henni.

## Krókarnir

Hýsill má yfirskrifa þessar aðferðir; hver hefur sjálfgefna hegðun.

| Aðferð | Sjálfgefið | Hvað hún er |
|---|---|---|
| `context_menu()` | fyrsta sýnilega barnið af gerðinni `ContextMenu` | Valmyndin sem á að sýna núna, eða None fyrir enga. Yfirskrifaðu til að smíða valmynd sem fer eftir því sem er undir músarbendlinum. |
| `prepare_context(x, y)` | ekkert | Færir eigin bendil hýsilsins að smelli, áður en kassinn opnast. |
| `context_point()` | undir innsetningarbendlinum, annars `(1, 1)` | Hvar lyklaborðið opnar kassann. |
| `context_focus` | `True` | Hvort það að opna valmyndina gefur hýslinum lyklaborðið. |

Hýsill sem gefur hægri hnappinum aðra merkingu skilar None úr `context_menu()` við smell.

Annar kóði bætir atriðum við alla hýsla tiltekins klasa með `contribute(HostClass, add)`, þar sem `add(host, menu)`
bætir þeim við; þau eru tekin út aftur þegar kassinn lokast, og `withdraw()` dregur framlagið til baka.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Hægrismellur | Undirbýr við músarbendilinn og opnar síðan valmyndina þar |
| Menu, Shift+F10 | Skipunin `ShowContextMenu`: opnar hana við `context_point()` |

Í kassanum eru lyklarnir þeir sömu og í [PopupMenu](popup-menu.md), og hægri hnappurinn velur líka.

## Sjá einnig

- [`ContextMenu` í uppflettiriti forritasafns](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
