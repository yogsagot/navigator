<!-- source: 1c0cf3dcafd1 -->
# Desktop

Слоят, на който живеят прозорците: `TDeskTop` на Turbo Vision, без неговия фон. Пази реда на прозорците (горният има
клавиатурата), номерира ги от 1 до 9 и изпълнява командите за прозорци: увеличаване, следващ, затваряне, плочки,
каскада, списъкът. Работният плот сам не рисува нищо, така че между прозорците се вижда това, което е зад него; тук
това е шарката на работния плот на DOS Navigator.

![Два застъпващи се прозореца на работен плот, вторият отгоре и активен](../../en/widgets/shots/desktop.svg)

## В маркирането

Прозорците, декларирани като дъщерни на работния плот, са на него от самото начало, номерирани по ред; последният е
отгоре. Правоъгълниците им са състояние, което потребителят променя, затова се задават с `=` и никога не се обвързват.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Поставете работния плот там, където могат да отиват прозорците, обикновено запълвайки ивицата между лентата с менюта
и реда с клавиши; размерът му се обвързва от този, който го поставя, а при свиването му всеки прозорец се връща
обратно върху него.

## В Python

`open()` добавя прозорец отгоре, номерира го и му дава клавиатурата:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

После, докато приложението работи:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Свойства и методи

| Име | Какво е |
|---|---|
| `active_window` | Горният прозорец, който има клавиатурата; `None` на празен работен плот. Реактивно. |
| `open_windows` | Прозорците в реда, в който са дошли: кортеж, който се заменя, когато някой се отвори или затвори. Реактивно: обвържете се с него, за да ги изброите. |
| `open(window)` | Поставя прозорец отгоре, номерира го и му дава клавиатурата. |
| `activate(window)` | Издига прозорец и му връща контролата, която последна е имала клавиатурата му. |
| `close_window(window)` | Маха прозорец; активира се следващият, а номерата се сгъстяват. |
| `windows()` | Прозорците, отдолу нагоре. |
| `window_numbered(n)` | Прозорецът с номер *n*, ако има такъв. |
| `next_window()`, `previous_window()` | Активира следващия или предишния прозорец. |
| `tile()`, `cascade()`, `close_all()` | *Прозорец > Плочки*, *Каскада* и *Затваряне на всички* на DOS Navigator. |

## Събития и клавиши

| Събитие | Кога |
|---|---|
| `OpenedEvent` | Отворен е прозорец, докато приложението работи. |
| `EmptiedEvent` | Затворен е последният прозорец. |

| Клавиш | Какво прави |
|---|---|
| Ctrl+F5 | Преоразмерява или премества активния прозорец |
| Alt+Z | Увеличава активния прозорец |
| F9, Shift+F9 | Следващият или предишният прозорец |
| Ctrl+F4 | Затваря активния прозорец |
| Alt+0, Win+0 | Списъкът на прозорците |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Прозорецът с този номер |

Клавишите стигат до работния плот след дъщерните уиджети на активния прозорец, така че прозорецът може да вземе някой
от тях за себе си.

## Вижте също

- [`Desktop` в справочника на библиотеката](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
