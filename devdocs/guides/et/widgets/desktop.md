<!-- source: 1c0cf3dcafd1 -->
# Desktop

Kiht, millel aknad elavad: Turbo Visioni `TDeskTop`, ilma selle taustata. See hoiab akende järjekorda (pealmisel on
klaviatuur), nummerdab need 1 kuni 9 ja täidab aknakäske: suurendamine, järgmine, sulgemine, paanimine, kaskaadi
seadmine, loend. Töölaud ise ei joonista midagi, nii et akende vahel paistab see, mis on selle taga; siin on see DOS
Navigatori töölaua muster.

![Kaks kattuvat akent töölaual, teine peal ja aktiivne](../../en/widgets/shots/desktop.svg)

## Märgistuses

Töölaua lastena kirjeldatud aknad on sellel algusest peale, järjekorras nummerdatud; viimane on peal. Nende
ristkülikud on olek, mida kasutaja muudab, seega antakse need märgiga `=`, mitte ei seota kunagi.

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

Paigutage töölaud sinna, kuhu aknad võivad minna, tavaliselt täitma riba menüüriba ja klahviriba vahel; selle suuruse
seob see, kes selle paigutab, ja töölaua kahanemisel tõmmatakse iga aken tagasi sellele.

## Pythonis

`open()` lisab akna kõige peale, nummerdab selle ja annab sellele klaviatuuri:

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

Seejärel, kui rakendus töötab:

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

## Omadused ja meetodid

| Nimi | Mis see on |
|---|---|
| `active_window` | Pealmine aken, millel on klaviatuur; tühjal töölaual `None`. Reaktiivne. |
| `open_windows` | Aknad avamise järjekorras, ennik, mis asendatakse, kui mõni avaneb või sulgub. Reaktiivne: siduge selle külge, et neid loetleda. |
| `open(window)` | Paneb akna kõige peale, nummerdab selle ja annab sellele klaviatuuri. |
| `activate(window)` | Tõstab akna esile ja annab sellele tagasi juhtelemendi, millel viimati oli selle klaviatuur. |
| `close_window(window)` | Võtab akna ära; aktiveeritakse järgmine ja numbrid nihkuvad kokku. |
| `windows()` | Aknad alt üles. |
| `window_numbered(n)` | Aken numbriga *n*, kui see on olemas. |
| `next_window()`, `previous_window()` | Aktiveerib järgmise või eelmise akna. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigatori *Aken > Paani*, *Kaskaad* ja *Sulge kõik*. |

## Sündmused ja klahvid

| Sündmus | Millal |
|---|---|
| `OpenedEvent` | Rakenduse töötamise ajal avati aken. |
| `EmptiedEvent` | Viimane aken suleti. |

| Klahv | Mida see teeb |
|---|---|
| Ctrl+F5 | Muudab aktiivse akna suurust või liigutab seda |
| Alt+Z | Suurendab aktiivse akna |
| F9, Shift+F9 | Järgmine või eelmine aken |
| Ctrl+F4 | Sulgeb aktiivse akna |
| Alt+0, Win+0 | Akende loend |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Selle numbriga aken |

Klahvid jõuavad töölauale pärast aktiivse akna enda lapsi, nii et aken võib mõne klahvi endale võtta.

## Vaata ka

- [`Desktop` teegi teatmikus](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
