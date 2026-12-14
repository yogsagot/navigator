<!-- source: 1c0cf3dcafd1 -->
# Desktop

Шар, на якому живуть вікна: `TDeskTop` із Turbo Vision, але без його тла. Він зберігає порядок вікон (верхнє має клавіатуру), нумерує їх від 1 до 9 і виконує команди вікон: розгорнути, наступне, закрити, мозаїка, каскад, список. Робочий стіл сам нічого не малює, тож між вікнами видно те, що лежить за ним; тут це візерунок робочого столу DOS Navigator.

![Два вікна, що перекриваються, на робочому столі; друге — зверху й активне](../../en/widgets/shots/desktop.svg)

## У розмітці

Вікна, оголошені як дочірні елементи робочого столу, є на ньому від початку й нумеруються по порядку; останнє — зверху. Їхні прямокутники — це стан, який змінює користувач, тому вони задаються через `=` і ніколи не прив'язуються.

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

Розмістіть робочий стіл там, де можуть бути вікна, — зазвичай він заповнює смугу між рядком меню та рядком клавіш; його розмір прив'язує той, хто його розміщує, і коли він зменшується, кожне вікно повертається назад на нього.

## У Python

`open()` додає вікно зверху, нумерує його й віддає йому клавіатуру:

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

Потім, коли застосунок працює:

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

## Властивості та методи

| Назва | Що це |
|---|---|
| `active_window` | Верхнє вікно, що має клавіатуру; `None` на порожньому робочому столі. Реактивна. |
| `open_windows` | Вікна в порядку появи — кортеж, який замінюється, коли якесь вікно відкривається чи закривається. Реактивна: прив'яжіться до неї, щоб показати їх списком. |
| `open(window)` | Кладе вікно зверху, нумерує його й віддає йому клавіатуру. |
| `activate(window)` | Піднімає вікно й повертає йому елемент керування, який останнім мав його клавіатуру. |
| `close_window(window)` | Прибирає вікно; активується наступне, а номери стискаються. |
| `windows()` | Вікна, знизу догори. |
| `window_numbered(n)` | Вікно з номером *n*, якщо воно є. |
| `next_window()`, `previous_window()` | Активує наступне або попереднє вікно. |
| `tile()`, `cascade()`, `close_all()` | *Вікно > Мозаїка*, *Каскад* і *Закрити всі* з DOS Navigator. |

## Події та клавіші

| Подія | Коли |
|---|---|
| `OpenedEvent` | Вікно відкрито, поки застосунок працює. |
| `EmptiedEvent` | Закрито останнє вікно. |

| Клавіша | Що робить |
|---|---|
| Ctrl+F5 | Змінити розмір або перемістити активне вікно |
| Alt+Z | Розгорнути активне вікно |
| F9, Shift+F9 | Наступне або попереднє вікно |
| Ctrl+F4 | Закрити активне вікно |
| Alt+0, Win+0 | Список вікон |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Вікно з цим номером |

Клавіші доходять до робочого столу після дочірніх елементів активного вікна, тож вікно може забрати клавішу собі.

## Див. також

- [`Desktop` у довіднику бібліотеки](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Вікна та меню](../10-windows-and-menus.md)
