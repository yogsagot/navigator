<!-- source: 1c0cf3dcafd1 -->
# Desktop

Слојот на кој живеат прозорците: `TDeskTop` од Turbo Vision, без неговата позадина. Го чува редоследот на прозорците
(најгорниот ја има тастатурата), ги нумерира од 1 до 9 и ги извршува командите за прозорци: зголемување, следен,
затворање, поплочување, каскадно, листата. Работната површина сама не исцртува ништо, па она што е зад неа се гледа
меѓу прозорците; тука тоа е шарата на работната површина на DOS Navigator.

![Два прозорци што се преклопуваат на работна површина, вториот одозгора и активен](../../en/widgets/shots/desktop.svg)

## Во јазикот за означување

Прозорците декларирани како деца на работната површина се на неа од почетокот, нумерирани по ред; последниот е
одозгора. Нивните правоаголници се состојба што ја менува корисникот, па се задаваат со `=`, никогаш не се врзуваат.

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

Поставете ја работната површина таму каде што смеат да одат прозорците, обично да го пополнува појасот меѓу лентата со
менија и лентата со тастери; нејзината големина ја врзува оној што ја поставува, и секој прозорец се враќа на неа кога
таа ќе се намали.

## Во Python

`open()` додава прозорец одозгора, го нумерира и му ја дава тастатурата:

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

Потоа, додека апликацијата работи:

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

## Својства и методи

| Име | Што е |
|---|---|
| `active_window` | Најгорниот прозорец, што ја има тастатурата; `None` на празна работна површина. Реактивно. |
| `open_windows` | Прозорците по редот по кој дошле, торка што се заменува кога некој ќе се отвори или затвори. Реактивно: врзете се за неа за да ги наведете. |
| `open(window)` | Става прозорец одозгора, го нумерира и му ја дава тастатурата. |
| `activate(window)` | Подига прозорец и му ја враќа контролата што последна ја имала неговата тастатура. |
| `close_window(window)` | Тргнува прозорец; се активира следниот, а броевите се збиваат. |
| `windows()` | Прозорците, од долу нагоре. |
| `window_numbered(n)` | Прозорецот со број *n*, ако постои. |
| `next_window()`, `previous_window()` | Го активираат следниот или претходниот прозорец. |
| `tile()`, `cascade()`, `close_all()` | *Прозорец > Поплочи*, *Каскада* и *Затвори ги сите* од DOS Navigator. |

## Настани и тастери

| Настан | Кога |
|---|---|
| `OpenedEvent` | Отворен е прозорец додека апликацијата работи. |
| `EmptiedEvent` | Затворен е последниот прозорец. |

| Тастер | Што прави |
|---|---|
| Ctrl+F5 | Менување на големината или поместување на активниот прозорец |
| Alt+Z | Зголемување на активниот прозорец |
| F9, Shift+F9 | Следниот или претходниот прозорец |
| Ctrl+F4 | Затворање на активниот прозорец |
| Alt+0, Win+0 | Листата на прозорци |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Прозорецот со тој број |

Тастерите стигнуваат до работната површина по сопствените деца на активниот прозорец, па прозорецот може да земе некој
за себе.

## Видете исто така

- [`Desktop` во референцата за библиотеката](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Прозорци и менија](../10-windows-and-menus.md)
