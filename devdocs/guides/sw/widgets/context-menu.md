<!-- source: cb0792a55b81 -->
# ContextMenu

Menyu ya wijeti yenyewe, inayofunguliwa pale mtumiaji anapoielekeza: kubofya kulia, kitufe cha Menu au Shift+F10. Ni tofauti na asili: DOS Navigator na Turbo Vision hazikuwa nayo. Vipande viwili: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-na-menuline) iliyotangazwa kama mtoto wa wijeti inayomiliki, ambayo kamwe haijiungi na upau wa menyu; na `ContextMenuHost`, mixin inayoifungua katika [PopupMenu](popup-menu.md) na kuendesha amri iliyochaguliwa kutoka kwa mwenyeji (host).

![Orodha ndani ya dirisha ikiwa na menyu yake ya muktadha imefunguliwa juu ya safu moja](../../en/widgets/shots/context-menu.svg)

## Katika markup

[Window](window.md) haihitaji mixin: `local_menu` yake ndiyo menyu inayoifungua. Taja mtoto wa `ContextMenu` hapo, au `SubMenu` ambayo upau pia huonyesha, ili hizo mbili ziwe orodha moja:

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

[InputLine](input-line.md) ina Kata, Nakili, Bandika, Futa na Chagua zote zake yenyewe.

## Katika Python

Wijeti nyingine yoyote huchanganya `ContextMenuHost` na hushikilia mtoto wa `ContextMenu`:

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

Amri iliyochaguliwa huendeshwa kutoka kwa mwenyeji, si kutoka kwa chochote kilichokuwa na kibodi, kwa hiyo vishughulikiaji vya `on_*` vya mwenyeji na `commands:` zake huijibu.

## Hook

Mwenyeji anaweza kubatilisha hizi; kila moja ina chaguomsingi.

| Mbinu | Chaguomsingi | Ni nini |
|---|---|---|
| `context_menu()` | mtoto wa kwanza wa `ContextMenu` anayeonekana | Menyu ya kuonyesha sasa, au None kwa hakuna. Ibatilishe ili kujenga moja inayotegemea kilicho chini ya kielekezi cha kipanya. |
| `prepare_context(x, y)` | hakuna kitu | Husogeza kishale cha mwenyeji mwenyewe hadi pale palipobofywa, kabla kisanduku hakijafunguka. |
| `context_point()` | chini ya kishale cha kuandika (caret), vinginevyo `(1, 1)` | Mahali kibodi hufungua kisanduku. |
| `context_focus` | `True` | Kama kufungua menyu humpa mwenyeji kibodi. |

Mwenyeji anayekipa kitufe cha kulia maana nyingine hurudisha None kutoka `context_menu()` kwa kubofya.

Msimbo mwingine huongeza vipengee kwa kila mwenyeji wa darasa kwa `contribute(HostClass, add)`, ambapo `add(host, menu)` huviongeza; huondolewa tena kisanduku kinapofungwa, na `withdraw()` hurudisha mchango huo.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Kubofya kulia | Hujiandaa kwenye kielekezi cha kipanya, kisha hufungua menyu hapo |
| Menu, Shift+F10 | Amri `ShowContextMenu`: huifungua kwenye `context_point()` |

Ndani ya kisanduku, vitufe ni vya [PopupMenu](popup-menu.md), na kitufe cha kulia huchagua pia.

## Tazama pia

- [`ContextMenu` katika marejeo ya maktaba](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
