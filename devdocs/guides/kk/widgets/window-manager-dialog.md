<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Терезе > Тізім* (Alt+0): DOS Navigator-дың *Терезелер басқарушысы*. Ол [Desktop](desktop.md) терезелерін
жоғарғысынан бастап [WindowList](window-list.md) тізімінде көрсетеді; OK меңзер астындағы тереземен жауап береді,
Close сол терезені жабады және терезелер қалғанша ашық тұрады.

![Үш терезені көрсетіп тұрған Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

Жұмыс үстелі оны `WindowManager` пәрмені үшін (Alt+0, Win+0) өзі ашады және таңдалған терезені алдыңғы жоспарға
шығарады, сондықтан қолданбаға әдетте пернеден басқа ештеңе керек емес.

## Белгілеуде

Құжат оның не айтатынын немесе Help батырмасы қай анықтама бетін сұрайтынын өзгерту үшін одан туындайды;
қолмен жазылған жартысында тізім -- `windows`, ал батырмалар -- `pick`, `shut`, `abandon` және `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-да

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

Оны кез келген диалог терезесі сияқты, өңдеуіш бастайтын тапсырмадан іске қосыңыз, ешқашан өңдеуіштің ішінде
күтпеңіз (await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Қасиеттер

| Атауы | Бұл не |
|---|---|
| `desktop` | Терезелері көрсетілетін жұмыс үстелі; конструктордың аргументі. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Жұмыс үстелінің көрінетін терезелерін жоғарғысынан бастап қайта көрсету. |
| `accept()` | Меңзер астындағы терезе: диалог терезесінің жауабы. |
| `close_selected()` | Меңзер астындағы терезені жабу, қажет болса алдымен сұрап. |

Бұл 70-ке 14 өлшемді [Dialog](dialog.md), барлық тіктөртбұрыштары түпнұсқадағыдай. Меңзер астындағы терезе
`closable` болмаған кезде Close сұр болады, ал соңғы терезе жабылғанда диалог терезесі де жабылады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Enter, Alt+K | Меңзер астындағы тереземен жауап беру |
| Alt+L | Сол терезені жабу |
| 1 .. 9 | Сол нөмірлі тереземен жауап беру |
| Esc | Болдырмау |
| Alt+H | Анықтама: қолданбаның `Help` пәрмені |

## Сондай-ақ қараңыз

- [`WindowManagerDialog` кітапхана анықтамалығында](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
