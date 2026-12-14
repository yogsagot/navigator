<!-- source: 1c0cf3dcafd1 -->
# Desktop

Слој на коме живе прозори: `TDeskTop` из Turbo Vision-а, без своје позадине. Чува редослед прозора (горњи има
тастатуру), нумерише их од 1 до 9 и извршава наредбе прозора: увећавање, следећи, затварање, поплочавање, каскадно
ређање, списак. Радна површ сама ништа не исцртава, па се између прозора види оно што је иза ње; овде је то шара радне
површи програма DOS Navigator.

![Два прозора која се преклапају на радној површи, други одозго и активан](../../en/widgets/shots/desktop.svg)

## У означавању

Прозори декларисани као деца радне површи налазе се на њој од почетка, нумерисани редом; последњи је одозго. Њихови
правоугаоници су стање које корисник мења, па се задају са `=`, никада везивањем.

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

Поставите радну површ тамо где прозори смеју да иду, обично тако да испуњава појас између траке менија и траке
тастера; њену величину везује онај ко је поставља, а сваки прозор се враћа на њу када се она смањи.

## У Python-у

`open()` додаје прозор одозго, нумерише га и даје му тастатуру:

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

Затим, док апликација ради:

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

## Својства и методе

| Име | Шта је |
|---|---|
| `active_window` | Горњи прозор, који има тастатуру; `None` на празној радној површи. Реактивно. |
| `open_windows` | Прозори редом којим су дошли, торка која се замењује када се неки отвори или затвори. Реактивно: вежите се за њу да бисте их набројали. |
| `open(window)` | Ставља прозор одозго, нумерише га и даје му тастатуру. |
| `activate(window)` | Подиже прозор и враћа му контролу која је последња имала његову тастатуру. |
| `close_window(window)` | Скида прозор; активира се следећи, а бројеви се сабијају. |
| `windows()` | Прозори, одоздо нагоре. |
| `window_numbered(n)` | Прозор са бројем *n*, ако постоји. |
| `next_window()`, `previous_window()` | Активира следећи или претходни прозор. |
| `tile()`, `cascade()`, `close_all()` | *Прозор > Поплочај*, *Каскадно* и *Затвори све* програма DOS Navigator. |

## Догађаји и тастери

| Догађај | Када |
|---|---|
| `OpenedEvent` | Прозор је отворен док апликација ради. |
| `EmptiedEvent` | Последњи прозор је затворен. |

| Тастер | Шта ради |
|---|---|
| Ctrl+F5 | Мења величину или помера активни прозор |
| Alt+Z | Увећава активни прозор |
| F9, Shift+F9 | Следећи или претходни прозор |
| Ctrl+F4 | Затвара активни прозор |
| Alt+0, Win+0 | Списак прозора |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Прозор са тим бројем |

Тастери стижу до радне површи после деце активног прозора, па прозор може неки од њих да задржи за себе.

## Видети такође

- [`Desktop` у референтном приручнику библиотеке](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Прозори и менији](../10-windows-and-menus.md)
