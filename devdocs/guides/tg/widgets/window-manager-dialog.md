<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Тиреза > Рӯйхат* (Alt+0): *Мудири тирезаҳо*-и DOS Navigator. Он тирезаҳои [Desktop](desktop.md)-ро, аз болоӣ сар карда, дар [WindowList](window-list.md) нишон медиҳад; OK бо тирезаи зери курсор ҷавоб медиҳад, Close он тирезаро мепӯшад ва то он даме ки тирезаҳо боқӣ мондаанд, кушода мемонад.

![Мудири тирезаҳо, ки се тирезаро нишон медиҳад](../../en/widgets/shots/window-manager-dialog.svg)

Мизи корӣ онро барои фармони `WindowManager` (Alt+0, Win+0) худаш мекушояд ва тирезаи интихобшударо ба пеш меорад, бинобар ин ба барнома одатан ба ҷуз аз тугма чизи дигаре лозим нест.

## Дар нишонагузорӣ

Ҳуҷҷат аз он мерос мегирад, то он чи мегӯяд ё кадом саҳифаи ёриро тугмаи Help-и он мепурсад, тағйир диҳад; дар нимаи дастнавис рӯйхат `windows` ва тугмаҳо `pick`, `shut`, `abandon` ва `helper` мебошанд:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Дар Python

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

Онро мисли ҳар равзанаи гуфтугӯ, аз вазифае, ки коркардкунанда оғоз мекунад, иҷро кунед, ҳеҷ гоҳ дар дохили коркардкунанда интизор накунед (await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Хосиятҳо

| Ном | Чист |
|---|---|
| `desktop` | Мизи корие, ки тирезаҳояш нишон дода мешаванд; аргументи конструктор. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Тирезаҳои намоёни мизи кориро аз нав, аз болоӣ сар карда, нишон медиҳад. |
| `accept()` | Тирезаи зери курсор: ҷавоби равзанаи гуфтугӯ. |
| `close_selected()` | Тирезаи зери курсорро мепӯшад ва агар лозим бошад, аввал мепурсад. |

Ин [Dialog](dialog.md)-и 70 ба 14 аст, ҳар росткунҷааш аз они асл. Close то он даме хокистарӣ аст, ки тирезаи зери курсор `closable` нест ва равзанаи гуфтугӯ ҳангоми пӯшидани тирезаи охирин пӯшида мешавад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Enter, Alt+K | Бо тирезаи зери курсор ҷавоб медиҳад |
| Alt+L | Он тирезаро мепӯшад |
| 1 .. 9 | Бо тирезаи ҳамон рақам ҷавоб медиҳад |
| Esc | Бекор мекунад |
| Alt+H | Ёрӣ: фармони `Help`-и барнома |

## Инчунин нигаред

- [`WindowManagerDialog` дар маълумотномаи китобхона](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
