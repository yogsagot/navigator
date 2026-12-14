<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Window > Listahan* (Alt+0): ang *Windows Manager* ng DOS Navigator (sa salin: *Tagapamahala ng Window*). Inililista
nito ang mga window ng isang [Desktop](desktop.md), ang pinakaitaas muna, sa isang [WindowList](window-list.md);
sumasagot ang OK ng window sa ilalim ng cursor, isinasara ng *Isara* ang window na iyon at nananatiling bukas habang
may natitira pa.

![Ang Windows Manager na naglilista ng tatlong window](../../en/widgets/shots/window-manager-dialog.svg)

Ang desktop mismo ang nagbubukas nito para sa utos na `WindowManager` (Alt+0, Win+0) at inilalabas sa harap ang
napiling window, kaya kadalasan ay wala nang kailangan ang application bukod sa key.

## Sa markup

Ang isang dokumento ay nagmumula rito para baguhin ang sinasabi nito o kung aling pahina ng tulong ang hinihingi ng
button nitong Help; sa kalahating sinulat ng kamay, ang listahan ay `windows` at ang mga button ay `pick`, `shut`,
`abandon` at `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Sa Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Patakbuhin ito gaya ng anumang dialog box, mula sa isang task na sinisimulan ng handler, hindi kailanman ina-await
sa loob ng handler:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Mga property

| Pangalan | Ano ito |
|---|---|
| `desktop` | Ang desktop na ang mga window ay inililista; ang argument ng constructor. |
| `windows` | Ang [WindowList](window-list.md). |
| `refresh()` | Ilista muli ang mga nakikitang window ng desktop, ang pinakaitaas muna. |
| `accept()` | Ang window sa ilalim ng cursor: ang sagot ng dialog box. |
| `close_selected()` | Isara ang window sa ilalim ng cursor, nagtatanong muna kung kailangan. |

Isa itong [Dialog](dialog.md) na 70 por 14, bawat rectangle ay sa orihinal. Kulay-abo ang *Isara* habang hindi
`closable` ang window sa ilalim ng cursor, at nagsasara ang dialog box kapag nagsara ang huling window.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Enter, Alt+K | Sumagot ng window sa ilalim ng cursor |
| Alt+L | Isara ang window na iyon |
| 1 .. 9 | Sumagot ng window na may numerong iyon |
| Esc | Kanselahin |
| Alt+H | Tulong: ang utos na `Help` ng application |

## Tingnan din

- [`WindowManagerDialog` sa sanggunian ng library](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Mga window at menu](../10-windows-and-menus.md)
