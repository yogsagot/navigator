<!-- source: 7ab097e11283 -->
# Window

Raamitud aken [Desktop](desktop.md)-il, mida kasutaja saab lohistada, suurust muuta, suurendada ja sulgeda: Turbo
Visioni `TWindow`. Aknad kattuvad; ülemine on aktiivne ja sellel on klaviatuur.

![Aken pealkirjaga „Bookmarks“, milles on loend](../../en/widgets/shots/window.svg)

## Märgistuses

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

Ristkülik on olek: lohistamine, suuruse muutmine ja suurendamine omistavad väärtused `x`, `y`, `width` ja `height`,
seega andke neile algväärtused märgiga `=`, mitte kunagi sidumisega.

## Pythonis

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

Aken näidatakse, avades selle töölaual, mis annab sellele numbri, paneb selle kõige peale ja annab sellele
klaviatuuri:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `title` | `""` | Näidatakse ülemise serva keskel. |
| `number` | `0` | Selle koht klahvides Win+1 .. Win+9 ja aknaribal; selle annab töölaud. |
| `closable` | `True` | Kas ikoon `[■]` joonistatakse ja see sulgeb akna. |
| `zoomable` | `True` | Kas ikoon `[↑]` joonistatakse ja topeltklõps pealkirjal suurendab. |
| `resizable` | `True` | Kas alumine parem nurk on haarats. |
| `tileable` | `True` | Kas *Aken > Paani* ja *Kaskaad* selle paigutavad. |
| `min_width`, `min_height` | `16`, `6` | Kõige väiksem, milleks suuruse muutmine selle teha võib. |
| `zoomed` | `False` | Täidab kogu töölaua; lülitatakse meetodiga `toggle_zoom()`, mitte kunagi seotud. |
| `first_focus` | `None` | Juhtelement, kuhu klaviatuur läheb, kui aken muutub aktiivseks. |
| `local_menu` | `None` | Menüü, mille paremklõps või Shift+F10 akna kohal avab; vt [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Mida F1 näitab, kui aken on aktiivne. |

Aken, millel on midagi kaotada, tagastab meetodist `must_ask()` väärtuse `True` ja küsib meetodis `ask_to_close()`;
sulgemisikoon, Ctrl+F4, *Sulge kõik* ja väljumine käivad nende kaudu.

## Klahvid

Töölaua klahvid toimivad aktiivsele aknale:

| Klahv | Mida see teeb |
|---|---|
| Ctrl+F5 | Suurus ja asukoht: nooled liigutavad, Shift+nooled muudavad suurust, Enter jätab, Esc võtab tagasi |
| Alt+Z | Suurendab või taastab |
| F9, Shift+F9 | Järgmine või eelmine aken |
| Ctrl+F4 | Sulgeb |
| Alt+0 | Aknaloend ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Selle numbriga aken |

Lohistamine pealkirjal liigutab akent, lohistamine haaratsil muudab selle suurust, klõps ikoonil `[■]` sulgeb selle.

## Vaata ka

- [`Window` teegi teatmikus](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
