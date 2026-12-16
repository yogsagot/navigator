<!-- source: 7ab097e11283 -->
# Window

Շրջանակով պատուհան [Desktop](desktop.md)-ի վրա, որը օգտատերը կարող է քաշել, չափափոխել, մեծացնել և փակել. Turbo Vision-ի `TWindow` դասը։ Պատուհանները ծածկում են միմյանց. վերևինն ակտիվ է, և ստեղնաշարը նրա մոտ է։

![«Bookmarks» վերնագրով պատուհան՝ ցուցակով](../../en/widgets/shots/window.svg)

## Նշագրման մեջ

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

Ուղղանկյունը վիճակ է. քաշելը, չափափոխելը և մեծացնելը նշանակում են `x`, `y`, `width` և `height`, ուստի դրանց սկզբնական արժեքները տվեք `=`-ով, երբեք կապումով։

## Python-ում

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

Պատուհանը ցույց է տրվում աշխատասեղանի վրա բացելով, որը նրան համար է տալիս, դնում է վերևում և տալիս ստեղնաշարը.

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `title` | `""` | Ցույց է տրվում կենտրոնում՝ վերևի եզրին։ |
| `number` | `0` | Նրա տեղը Win+1 .. Win+9-ում և պատուհանագոտում. տալիս է աշխատասեղանը։ |
| `closable` | `True` | Արդյոք `[■]` պատկերակը նկարվում է և փակում է այն։ |
| `zoomable` | `True` | Արդյոք `[↑]` պատկերակը նկարվում է, և վերնագրի վրա կրկնակի սեղմումը մեծացնում է։ |
| `resizable` | `True` | Արդյոք ներքևի աջ անկյունը բռնակ է։ |
| `tileable` | `True` | Արդյոք *Պատուհան > Կողք կողքի* և *Կասկադ* հրամանները դասավորում են այն։ |
| `min_width`, `min_height` | `16`, `6` | Ամենափոքրը, որքան կարող է այն դարձնել չափափոխումը։ |
| `zoomed` | `False` | Լցնում է ամբողջ աշխատասեղանը. փոխարկվում է `toggle_zoom()`-ով, երբեք չի կապվում։ |
| `first_focus` | `None` | Կառավարման տարրը, որին ստեղնաշարը գնում է ամեն անգամ, երբ պատուհանն ակտիվանում է։ |
| `local_menu` | `None` | Մենյուն, որը բացում են աջ սեղմումը կամ Shift+F10-ը նրա վրա. տե՛ս [ContextMenu](context-menu.md)։ |
| `help_topic` | `""` | Ինչ է ցույց տալիս F1-ը, քանի դեռ այն ակտիվ է։ |

Կորցնելու բան ունեցող պատուհանը `must_ask()`-ից վերադարձնում է `True` և հարցնում է `ask_to_close()`-ում. փակման պատկերակը, Ctrl+F4-ը, *Փակել բոլորը*-ն և ծրագրից դուրս գալը անցնում են դրանց միջով։

## Ստեղներ

Աշխատասեղանի ստեղները գործում են ակտիվ պատուհանի վրա.

| Ստեղն | Ինչ է անում |
|---|---|
| Ctrl+F5 | Չափ և տեղափոխում. սլաքները տեղափոխում են, Shift+սլաքները չափափոխում, Enter-ը պահում է, Esc-ը չեղարկում |
| Alt+Z | Մեծացնել կամ վերադարձնել |
| F9, Shift+F9 | Հաջորդ կամ նախորդ պատուհանը |
| Ctrl+F4 | Փակել |
| Alt+0 | Պատուհանների ցուցակը ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Այդ համարով պատուհանը |

Վերնագրի քաշելը տեղափոխում է այն, բռնակի քաշելը չափափոխում է, `[■]`-ի վրա սեղմումը փակում է։

## Տե՛ս նաև

- [`Window` գրադարանի տեղեկատուում](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
