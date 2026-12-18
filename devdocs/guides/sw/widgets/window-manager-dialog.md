<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Dirisha > Orodha* (Alt+0): *Kidhibiti cha madirisha* cha DOS Navigator. Huorodhesha madirisha ya [Desktop](desktop.md), la juu kwanza, katika [WindowList](window-list.md); OK hujibu kwa dirisha lililo chini ya kishale, Close hufunga dirisha hilo na kubaki wazi madamu yapo yaliyobaki.

![Kidhibiti cha madirisha kikiorodhesha madirisha matatu](../../en/widgets/shots/window-manager-dialog.svg)

Eneo-kazi hukifungua lenyewe kwa amri ya `WindowManager` (Alt+0, Win+0) na huleta mbele dirisha lililochaguliwa, kwa hiyo kwa kawaida programu haihitaji chochote zaidi ya kitufe.

## Katika markup

Hati hurithi kutoka kwake ili kubadilisha kile kinachosema au ukurasa upi wa msaada kitufe chake cha Help huomba; katika nusu iliyoandikwa kwa mkono orodha ni `windows` na vitufe ni `pick`, `shut`, `abandon` na `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Katika Python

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

Kiendeshe kama kisanduku chochote cha mazungumzo, kutoka kwa kazi (task) ambayo kishughulikiaji huianzisha, kamwe kisisubiriwe ndani ya kishughulikiaji:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Sifa

| Jina | Ni nini |
|---|---|
| `desktop` | Eneo-kazi ambalo madirisha yake yanaorodheshwa; hoja ya kiunda. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Huorodhesha tena madirisha yanayoonekana ya eneo-kazi, la juu kwanza. |
| `accept()` | Dirisha lililo chini ya kishale: jibu la kisanduku. |
| `close_selected()` | Hufunga dirisha lililo chini ya kishale, likiuliza kwanza ikibidi. |

Ni [Dialog](dialog.md) ya 70 kwa 14, kila mstatili ukiwa wa asili. Close huwa kijivu wakati dirisha lililo chini ya kishale si `closable`, na kisanduku hufungwa dirisha la mwisho linapofungwa.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Enter, Alt+K | Hujibu kwa dirisha lililo chini ya kishale |
| Alt+L | Hufunga dirisha hilo |
| 1 .. 9 | Hujibu kwa dirisha la nambari hiyo |
| Esc | Hughairi |
| Alt+H | Usaidizi: amri ya `Help` ya programu |

## Tazama pia

- [`WindowManagerDialog` katika marejeo ya maktaba](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
