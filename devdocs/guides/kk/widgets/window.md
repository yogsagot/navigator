<!-- source: 7ab097e11283 -->
# Window

Пайдаланушы сүйреп апара, өлшемін өзгерте, үлкейте және жаба алатын [Desktop](desktop.md) үстіндегі жақтаулы терезе:
Turbo Vision-ның `TWindow`-ы. Терезелер бір-бірін жабады; ең үстіңгісі белсенді және пернетақта соныкі.

![Тізімі бар "Bookmarks" тақырыпты терезе](../../en/widgets/shots/window.svg)

## Белгілеуде

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Тіктөртбұрыш -- күй: сүйреу, өлшемін өзгерту және үлкейту `x`, `y`, `width` және `height` мәндерін береді,
сондықтан оларға байлау емес, `=` арқылы бастапқы мән беріңіз.

## Python-да

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Терезе жұмыс үстелінде ашылғанда көрсетіледі; жұмыс үстелі оны нөмірлейді, ең үстіне қояды және пернетақтаны
береді:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `title` | `""` | Жоғарғы жиектің ортасында көрсетіледі. |
| `number` | `0` | Оның Win+1 .. Win+9 және терезе жолағындағы орны; оны жұмыс үстелі береді. |
| `closable` | `True` | `[■]` белгішесі салынып, терезені жаба ма. |
| `zoomable` | `True` | `[↑]` белгішесі салына ма және тақырыпты қос шерту терезені үлкейте ме. |
| `resizable` | `True` | Төменгі оң жақ бұрыш өлшемін өзгертетін тұтқа ма. |
| `tileable` | `True` | *Терезе > Қатар* және *Баспалдақ* оны орналастыра ма. |
| `min_width`, `min_height` | `16`, `6` | Өлшемін өзгерту оны ең кіші қандай ете алады. |
| `zoomed` | `False` | Бүкіл жұмыс үстелін толтырып тұр ма; `toggle_zoom()` ауыстырады, ешқашан байланбайды. |
| `first_focus` | `None` | Терезе белсенді болған сайын пернетақта өтетін басқару элементі. |
| `local_menu` | `None` | Оның үстінде оң жақ шерту немесе Shift+F10 ашатын мәзір; [ContextMenu](context-menu.md) қараңыз. |
| `help_topic` | `""` | Терезе белсенді кезде F1 не көрсетеді. |

Жоғалтатын нәрсесі бар терезе `must_ask()`-тан `True` қайтарады және `ask_to_close()` ішінде сұрайды; жабу
белгішесі, Ctrl+F4, *Барлығын жабу* және шығу солар арқылы өтеді.

## Пернелер

Жұмыс үстелінің пернелері белсенді терезеге әрекет етеді:

| Перне | Не істейді |
|---|---|
| Ctrl+F5 | Өлшем және орын: көрсеткілер жылжытады, Shift+көрсеткілер өлшемін өзгертеді, Enter сақтайды, Esc болдырмайды |
| Alt+Z | Үлкейтеді немесе бұрынғы өлшеміне қайтарады |
| F9, Shift+F9 | Келесі немесе алдыңғы терезе |
| Ctrl+F4 | Жабады |
| Alt+0 | Терезелер тізімі ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Сол нөмірлі терезе |

Тақырыпты сүйреу терезені жылжытады, тұтқаны сүйреу өлшемін өзгертеді, `[■]` шерту оны жабады.

## Сондай-ақ қараңыз

- [`Window` кітапхана анықтамалығында](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
