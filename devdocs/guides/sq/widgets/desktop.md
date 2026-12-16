<!-- source: 1c0cf3dcafd1 -->
# Desktop

Shtresa mbi të cilën jetojnë dritaret: `TDeskTop` i Turbo Vision, pa sfondin e tij. Ai mban rendin e dritareve (ajo
në krye ka tastierën), i numëron nga 1 deri në 9 dhe ekzekuton komandat e dritareve: zmadhimin, tjetrën, mbylljen,
pllakat, kaskadën, listën. Një desktop vetë nuk vizaton asgjë, kështu që çfarëdo që ndodhet pas tij duket ndërmjet
dritareve; këtu kjo është motivi i desktopit të DOS Navigator.

![Dy dritare që mbivendosen në një desktop, e dyta sipër dhe aktive](../../en/widgets/shots/desktop.svg)

## Në shënjim

Dritaret e deklaruara si fëmijë të një desktopi janë në të që në fillim, të numëruara me radhë; e fundit është sipër.
Drejtkëndëshat e tyre janë gjendje që e ndryshon përdoruesi, prandaj jepen me `=`, kurrë të lidhura.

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

Vendoseni desktopin aty ku mund të shkojnë dritaret, zakonisht duke mbushur brezin ndërmjet shiritit të menysë dhe
shiritit të tasteve; madhësia e tij lidhet nga kushdo që e vendos, dhe çdo dritare tërhiqet përsëri mbi të kur ai
zvogëlohet.

## Në Python

`open()` shton një dritare sipër, e numëron dhe i jep tastierën:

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

Pastaj, me aplikacionin në ekzekutim:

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

## Vetitë dhe metodat

| Emri | Çfarë është |
|---|---|
| `active_window` | Dritarja në krye, e cila ka tastierën; `None` në një desktop bosh. Reaktive. |
| `open_windows` | Dritaret sipas radhës që erdhën, një tuple që zëvendësohet kur hapet ose mbyllet një. Reaktive: lidhuni me të për t'i listuar. |
| `open(window)` | Vendos një dritare sipër, e numëron dhe i jep tastierën. |
| `activate(window)` | Ngre një dritare dhe i kthen kontrollin që e kishte tastierën së fundi. |
| `close_window(window)` | Heq një dritare; aktivizohet tjetra dhe numrat afrohen. |
| `windows()` | Dritaret, nga poshtë lart. |
| `window_numbered(n)` | Dritarja me numrin *n*, nëse ka. |
| `next_window()`, `previous_window()` | Aktivizon dritaren tjetër ose të mëparshmen. |
| `tile()`, `cascade()`, `close_all()` | *Dritarja > Pllaka*, *Kaskadë* dhe *Mbyll të gjitha* të DOS Navigator. |

## Ngjarjet dhe tastet

| Ngjarja | Kur |
|---|---|
| `OpenedEvent` | U hap një dritare ndërsa aplikacioni është në ekzekutim. |
| `EmptiedEvent` | U mbyll dritarja e fundit. |

| Tasti | Çfarë bën |
|---|---|
| Ctrl+F5 | Ndryshon madhësinë ose zhvendos dritaren aktive |
| Alt+Z | Zmadhon dritaren aktive |
| F9, Shift+F9 | Dritarja tjetër ose e mëparshme |
| Ctrl+F4 | Mbyll dritaren aktive |
| Alt+0, Win+0 | Lista e dritareve |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Dritarja me atë numër |

Tastet arrijnë te desktopi pas fëmijëve të vetë dritares aktive, kështu që një dritare mund të marrë një prej tyre
për vete.

## Shihni edhe

- [`Desktop` në referencën e bibliotekës](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
