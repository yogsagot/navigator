<!-- source: 1c0cf3dcafd1 -->
# Desktop

Терезелер жашаган катмар: Turbo Vision'дун `TDeskTop`'у, анын фонусуз. Ал терезелердин тартибин сактайт (эң
үстүндөгүсүндө клавиатура болот), аларды 1ден 9га чейин номерлейт жана терезе буйруктарын аткарат: чоңойтуу, кийинки,
жабуу, катар жайгаштыруу, тепкич менен жайгаштыруу, тизме. Иш такта өзү эч нерсе тартпайт, ошондуктан анын артындагы
нерсе терезелердин ортосунда көрүнөт; бул жерде бул — DOS Navigator'дун иш тактанын оюм-чийими.

![Иш тактадагы бири-бирин жапкан эки терезе, экинчиси үстүндө жана активдүү](../../en/widgets/shots/desktop.svg)

## Белгилөөдө

Иш тактанын балдары катары жарыяланган терезелер башынан эле анда болот, тартиби боюнча номерленет; акыркысы
үстүндө. Алардын тик бурчтуктары колдонуучу өзгөртүүчү абал, ошондуктан алар `=` менен берилет, эч качан
байланыштырылбайт.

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

Иш тактаны терезелер бара турган жерге коюңуз, адатта меню тилкеси менен баскыч тилкесинин ортосундагы тилкени
толтуруп; анын өлчөмүн аны жайгаштырган тарап байланыштырат, ал кичирейгенде ар бир терезе кайра анын үстүнө тартылат.

## Python'до

`open()` терезени үстүнө кошот, аны номерлейт жана ага клавиатураны берет:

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

Андан кийин, тиркеме иштеп турганда:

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

## Касиеттер жана методдор

| Аты | Эмне |
|---|---|
| `active_window` | Эң үстүндөгү, клавиатурасы бар терезе; бош иш тактада `None`. Реактивдүү. |
| `open_windows` | Терезелер келген тартибинде, бири ачылганда же жабылганда алмаштырылуучу кортеж. Реактивдүү: аларды тизмелөө үчүн ага байланыштырыңыз. |
| `open(window)` | Терезени үстүнө коюу, аны номерлөө жана ага клавиатураны берүү. |
| `activate(window)` | Терезени көтөрүү жана ага клавиатурасы акыркы жолу болгон башкаруу элементин кайтарып берүү. |
| `close_window(window)` | Терезени алып салуу; кийинкиси активдешет жана номерлер жабылат. |
| `windows()` | Терезелер, астынан үстүнө карай. |
| `window_numbered(n)` | *n* номерлүү терезе, эгер бар болсо. |
| `next_window()`, `previous_window()` | Кийинки же мурунку терезени активдештирүү. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator'дун *Терезе > Катар*, *Тепкич* жана *Баарын жабуу* буйруктары. |

## Окуялар жана баскычтар

| Окуя | Качан |
|---|---|
| `OpenedEvent` | Тиркеме иштеп жатканда терезе ачылды. |
| `EmptiedEvent` | Акыркы терезе жабылды. |

| Баскыч | Эмне кылат |
|---|---|
| Ctrl+F5 | Активдүү терезенин өлчөмүн өзгөртүү же аны жылдыруу |
| Alt+Z | Активдүү терезени чоңойтуу |
| F9, Shift+F9 | Кийинки же мурунку терезе |
| Ctrl+F4 | Активдүү терезени жабуу |
| Alt+0, Win+0 | Терезелердин тизмеси |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Ошол номердеги терезе |

Баскычтар иш тактага активдүү терезенин өз балдарынан кийин жетет, ошондуктан терезе баскычты өзү үчүн алып калышы мүмкүн.

## Ошондой эле караңыз

- [`Desktop` китепкананын маалымдамасында](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
