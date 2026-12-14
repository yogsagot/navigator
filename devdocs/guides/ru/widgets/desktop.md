<!-- source: 1c0cf3dcafd1 -->
# Desktop

Слой, на котором живут окна: `TDeskTop` из Turbo Vision, без его фона. Он хранит порядок окон (верхнее владеет
клавиатурой), нумерует их от 1 до 9 и выполняет оконные команды: развернуть, следующее, закрыть, мозаика, каскад,
список. Рабочий стол сам ничего не рисует, поэтому между окнами видно то, что находится за ним; здесь это узор
рабочего стола DOS Navigator.

![Два перекрывающихся окна на рабочем столе, второе сверху и активно](../../en/widgets/shots/desktop.svg)

## В разметке

Окна, объявленные дочерними элементами рабочего стола, находятся на нём с самого начала и нумеруются по порядку;
последнее — сверху. Их прямоугольники — это состояние, которое меняет пользователь, поэтому они задаются через `=`
и никогда не привязываются.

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

Поместите рабочий стол туда, где могут быть окна, обычно заполнив полосу между строкой меню и строкой клавиш; его
размер привязывает тот, кто его размещает, и каждое окно возвращается на него, когда он уменьшается.

## На Python

`open()` добавляет окно сверху, даёт ему номер и передаёт ему клавиатуру:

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

Затем, когда приложение работает:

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

## Свойства и методы

| Имя | Что это |
|---|---|
| `active_window` | Верхнее окно, владеющее клавиатурой; `None` на пустом рабочем столе. Реактивное. |
| `open_windows` | Окна в порядке появления — кортеж, заменяемый при открытии или закрытии окна. Реактивное: привяжитесь к нему, чтобы показать их список. |
| `open(window)` | Положить окно сверху, дать ему номер и передать ему клавиатуру. |
| `activate(window)` | Поднять окно и вернуть ему элемент управления, у которого последним была его клавиатура. |
| `close_window(window)` | Убрать окно; активируется следующее, а номера сдвигаются без пропусков. |
| `windows()` | Окна снизу вверх. |
| `window_numbered(n)` | Окно с номером *n*, если оно есть. |
| `next_window()`, `previous_window()` | Активировать следующее или предыдущее окно. |
| `tile()`, `cascade()`, `close_all()` | *Окна > Уложить черепицей*, *Каскад* и *Закрыть все* DOS Navigator. |

## События и клавиши

| Событие | Когда |
|---|---|
| `OpenedEvent` | Окно открыто, пока приложение работает. |
| `EmptiedEvent` | Закрыто последнее окно. |

| Клавиша | Что делает |
|---|---|
| Ctrl+F5 | Изменить размер или положение активного окна |
| Alt+Z | Развернуть активное окно |
| F9, Shift+F9 | Следующее или предыдущее окно |
| Ctrl+F4 | Закрыть активное окно |
| Alt+0, Win+0 | Список окон |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Окно с этим номером |

Клавиши доходят до рабочего стола после собственных дочерних элементов активного окна, так что окно может забрать
клавишу себе.

## См. также

- [`Desktop` в справочнике по библиотеке](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Окна и меню](../10-windows-and-menus.md)
