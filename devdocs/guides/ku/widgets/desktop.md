<!-- source: 1c0cf3dcafd1 -->
# Desktop

Qata ku pace li ser dijîn: `TDeskTop`-a Turbo Vision, bê paşxaneya wê. Ew rêza paceyan diparêze (ya herî jor
klavyeyê digire), wan ji 1 heta 9 jimare dike, û fermanên paceyan dixebitîne: mezin kirin, ya din, girtin, kêlek bi
kêlek rêz kirin, pêlik rêz kirin, lîste. Sermase bi xwe tiştekî xêz nake, ji ber vê yekê çi li pişt wê be di navbera
paceyan de xuya dibe; li vir ew nexşeya sermaseyê ya DOS Navigator e.

![Du paceyên ku li ser hev in li ser sermaseyekê, ya duyem li jor û çalak](../../en/widgets/shots/desktop.svg)

## Di nîşankirinê de

Paceyên ku wek zarokên sermaseyê hatine danasîn ji destpêkê ve li ser wê ne, bi rêzê jimarekirî; ya dawî li jor e.
Çargoşeyên wan rewşek in ku bikarhêner diguherîne, ji ber vê yekê bi `=` têne dayîn, qet nayên girê dan.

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

Sermaseyê li cihê ku pace dikarin biçin deyne, bi gelemperî tije kirina bendê di navbera barika menuyê û rêza
bişkojkan de; mezinahiya wê ji aliyê kî ku wê datîne ve tê girê dan, û dema ew piçûk dibe her pace dîsa li ser wê tê
kişandin.

## Di Python-ê de

`open()` paceyekê li jor zêde dike, jimarekê didiyê û klavyeyê didiyê:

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

Paşê, dema sepan dixebite:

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

## Taybetmendî û metod

| Nav | Çi ye |
|---|---|
| `active_window` | Paceya herî jor, ya ku klavye pê re ye; li ser sermaseyeke vala `None`. Reaktîf. |
| `open_windows` | Pace bi rêza ku hatin, tuple-ek ku dema yek vedibe an tê girtin tê guhertin. Reaktîf: ji bo lîstekirina wan pê ve girê bide. |
| `open(window)` | Paceyekê li jor deyne, jimarekê bidiyê û klavyeyê bidiyê. |
| `activate(window)` | Paceyekê bilind bike û kontrola ku herî dawî klavyeya wê hebû vegerîne wê. |
| `close_window(window)` | Paceyekê rake; ya din çalak dibe û jimare li hev tên girtin. |
| `windows()` | Pace, ji jêr ber bi jor. |
| `window_numbered(n)` | Paceya bi jimara *n*, heke hebe. |
| `next_window()`, `previous_window()` | Paceya din an ya berê çalak bike. |
| `tile()`, `cascade()`, `close_all()` | *Pace > Kêlek bi kêlek*, *Pêlik* û *Hemûyan bigire* ya DOS Navigator. |

## Bûyer û bişkojk

| Bûyer | Kengî |
|---|---|
| `OpenedEvent` | Dema sepan dixebite paceyek hate vekirin. |
| `EmptiedEvent` | Paceya dawî hate girtin. |

| Bişkojk | Çi dike |
|---|---|
| Ctrl+F5 | Mezinahî an cihê paceya çalak diguherîne |
| Alt+Z | Paceya çalak mezin dike |
| F9, Shift+F9 | Paceya din an ya berê |
| Ctrl+F4 | Paceya çalak digire |
| Alt+0, Win+0 | Lîsteya paceyan |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Paceya bi wê jimarê |

Bişkojk piştî zarokên paceya çalak bi xwe digihîjin sermaseyê, ji ber vê yekê pace dikare yekê ji xwe re bigire.

## Binêre jî

- [`Desktop` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Pace û menu](../10-windows-and-menus.md)
