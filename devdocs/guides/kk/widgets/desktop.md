<!-- source: 1c0cf3dcafd1 -->
# Desktop

Терезелер орналасатын қабат: Turbo Vision-ның `TDeskTop`-ы, тек фонынсыз. Ол терезелердің ретін сақтайды (ең үстіңгісінде пернетақта болады), оларды 1-ден 9-ға дейін нөмірлейді және терезе пәрмендерін орындайды: үлкейту, келесі терезе, жабу, қатар орналастыру, баспалдақпен орналастыру, тізім. Жұмыс үстелі өзі ештеңе сызбайды, сондықтан терезелер арасынан оның артындағы нәрсе көрінеді; мұнда бұл -- DOS Navigator-дың жұмыс үстелі өрнегі.

![Жұмыс үстеліндегі бірін-бірі жабатын екі терезе, екіншісі үстінде және белсенді](../../en/widgets/shots/desktop.svg)

## Белгілеуде

Жұмыс үстелінің еншілес виджеттері ретінде жарияланған терезелер басынан-ақ оның үстінде болады және ретімен нөмірленеді; соңғысы ең үстінде. Олардың тіктөртбұрыштары -- пайдаланушы өзгертетін күй, сондықтан олар байланбай, `=` арқылы беріледі.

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

Жұмыс үстелін терезелер бара алатын жерге қойыңыз, әдетте мәзір жолағы мен перне жолағы арасындағы белдеуді толтыратындай; оның өлшемін оны орналастырған виджет байлайды, ал жұмыс үстелі кішірейгенде әр терезе оның үстіне қайта тартылады.

## Python-да

`open()` терезені ең үстіне қосады, оған нөмір береді және пернетақтаны соған береді:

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

Содан кейін, қолданба жұмыс істеп тұрғанда:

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

## Қасиеттер мен әдістер

| Атауы | Бұл не |
|---|---|
| `active_window` | Пернетақта тиесілі ең үстіңгі терезе; бос жұмыс үстелінде `None`. Реактивті. |
| `open_windows` | Терезелер ашылған ретімен, біреуі ашылғанда немесе жабылғанда ауыстырылатын кортеж. Реактивті: оларды тізіп көрсету үшін соған байлаңыз. |
| `open(window)` | Терезені ең үстіне қояды, нөмірлейді және пернетақтаны соған береді. |
| `activate(window)` | Терезені жоғары көтереді және пернетақта соңғы рет тиесілі болған басқару элементін оған қайтарады. |
| `close_window(window)` | Терезені алып тастайды; келесісі белсенді болады, ал нөмірлер аралықсыз қайта реттеледі. |
| `windows()` | Терезелер, астынан үстіне қарай. |
| `window_numbered(n)` | *n* нөмірлі терезе, егер бар болса. |
| `next_window()`, `previous_window()` | Келесі немесе алдыңғы терезені белсенді етеді. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-дың *Терезе > Қатар*, *Баспалдақ* және *Барлығын жабу* пәрмендері. |

## Оқиғалар мен пернелер

| Оқиға | Қашан |
|---|---|
| `OpenedEvent` | Қолданба жұмыс істеп тұрғанда терезе ашылды. |
| `EmptiedEvent` | Соңғы терезе жабылды. |

| Перне | Не істейді |
|---|---|
| Ctrl+F5 | Белсенді терезенің өлшемін өзгертеді немесе оны жылжытады |
| Alt+Z | Белсенді терезені үлкейтеді |
| F9, Shift+F9 | Келесі немесе алдыңғы терезе |
| Ctrl+F4 | Белсенді терезені жабады |
| Alt+0, Win+0 | Терезелер тізімі |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Сол нөмірлі терезе |

Пернелер жұмыс үстеліне белсенді терезенің өз еншілес виджеттерінен кейін жетеді, сондықтан терезе біреуін өзіне ала алады.

## Сондай-ақ қараңыз

- [`Desktop` кітапхана анықтамалығында](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
