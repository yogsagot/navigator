<!-- source: 7ab097e11283 -->
# Window

Paceyeke bi çarçove li ser [Desktop](desktop.md)-ê ku bikarhêner dikare bikişîne, mezinahiya wê biguherîne, mezin
bike û bigire: `TWindow`-a Turbo Vision-ê. Pace li ser hev dikevin; ya herî jor çalak e û klavye di destê wê de ye.

![Paceyek bi sernavê "Bookmarks" ku lîsteyekê digire](../../en/widgets/shots/window.svg)

## Di nîşankirinê de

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

Çargoşe rewş e: kişandin, guherandina mezinahiyê û mezin kirin `x`, `y`, `width` û `height` didin, ji ber vê yekê
nirxên wan ên destpêkê bi `=` bide, qet ne bi girêdanê.

## Di Python-ê de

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

Pace bi vekirina wê li ser sermaseyekê tê nîşandan, ku hejmarekê didiyê, wê dixe ser hemûyan û klavyeyê didiyê:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `title` | `""` | Li navenda qeraxa jorîn tê nîşandan. |
| `number` | `0` | Cihê wê di Win+1 .. Win+9 û di rêza paceyan de; sermase wê didiyê. |
| `closable` | `True` | Gelo îkona `[■]` tê xêz kirin û wê digire. |
| `zoomable` | `True` | Gelo îkona `[↑]` tê xêz kirin û du tikandin li ser sernavê mezin dike. |
| `resizable` | `True` | Gelo quncika jêr-rastê destik e. |
| `tileable` | `True` | Gelo *Pace > Kêlek bi kêlek* û *Pêlik* wê rêz dikin. |
| `min_width`, `min_height` | `16`, `6` | Ya herî biçûk ku guherandina mezinahiyê dikare wê bike. |
| `zoomed` | `False` | Tevahiya sermaseyê tije dike; bi `toggle_zoom()` tê guhertin, qet nayê girêdan. |
| `first_focus` | `None` | Kontrola ku klavye her gava ku ew çalak dibe diçe ser. |
| `local_menu` | `None` | Menuya ku tikandina rastê an Shift+F10 li ser wê vedike; binêre [ContextMenu](context-menu.md). |
| `help_topic` | `""` | F1 çi nîşan dide dema ew çalak e. |

Paceya ku tiştekî wê heye ku winda bike, ji `must_ask()` `True` vedigerîne û di `ask_to_close()` de dipirse; îkona
girtinê, Ctrl+F4, *Hemûyan bigire* û derketin di wan re derbas dibin.

## Bişkojk

Bişkojkên sermaseyê li ser paceya çalak dixebitin:

| Bişkojk | Çi dike |
|---|---|
| Ctrl+F5 | Mezinahî û cih: tîr diguhêzin, Shift+tîr mezinahiyê diguherînin, Enter diparêze, Esc betal dike |
| Alt+Z | Mezin dike, an vedigere |
| F9, Shift+F9 | Paceya din an ya berê |
| Ctrl+F4 | Digire |
| Alt+0 | Lîsteya paceyan ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Paceya bi wê hejmarê |

Kişandina li ser sernavê wê diguhêze, kişandina li ser destikê mezinahiya wê diguherîne, tikandina li ser `[■]` wê
digire.

## Binêre jî

- [`Window` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Pace û menu](../10-windows-and-menus.md)
