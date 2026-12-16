<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Терезе > Тизме* (Alt+0): DOS Navigator'дун *Терезелер башкаргычы*. Ал [Desktop](desktop.md) терезелерин, үстүңкүсүн
биринчи, [WindowList](window-list.md) ичинде тизмелейт; OK курсор астындагы терезе менен жооп берет, *Жабуу* ошол
терезени жабат жана терезелер калганча ачык турат.

![Үч терезени тизмелеген Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

Иш такта аны `WindowManager` буйругу үчүн (Alt+0, Win+0) өзү ачат жана тандалган терезени алдыга чыгарат, ошондуктан
тиркемеге адатта баскычтан башка эч нерсе керек эмес.

## Белгилөөдө

Документ анын эмне дээрин же *Жардам* баскычы кайсы жардам барагын сураарын өзгөртүү үчүн андан туунду болот; кол
менен жазылган жарымда тизме — `windows`, баскычтар — `pick`, `shut`, `abandon` жана `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python'до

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

Аны каалаган диалог сыяктуу, иштеткич баштаган тапшырмадан иштетиңиз, эч качан иштеткичтин ичинде күтпөңүз:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Касиеттер

| Аты | Эмне |
|---|---|
| `desktop` | Терезелери тизмеленген иш такта; конструктордун аргументи. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Иш тактанын көрүнгөн терезелерин кайра тизмелөө, үстүңкүсүн биринчи. |
| `accept()` | Курсор астындагы терезе: диалогдун жообу. |
| `close_selected()` | Курсор астындагы терезени жабуу, керек болсо адегенде сурап. |

Бул 70ке 14 [Dialog](dialog.md), ар бир тик бурчтугу түпнускадагыдай. Курсор астындагы терезе `closable` болбогондо
*Жабуу* боз болот, ал эми акыркы терезе жабылганда диалог да жабылат.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Enter, Alt+K | Курсор астындагы терезе менен жооп берүү |
| Alt+L | Ошол терезени жабуу |
| 1 .. 9 | Ошол номердеги терезе менен жооп берүү |
| Esc | Токтотуу |
| Alt+H | Жардам: тиркеменин `Help` буйругу |

## Ошондой эле караңыз

- [`WindowManagerDialog` китепкананын маалымдамасында](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
