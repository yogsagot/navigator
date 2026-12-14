<!-- source: 1c0cf3dcafd1 -->
# Desktop

Laget, vinduerne lever på: Turbo Visions `TDeskTop`, uden dens baggrund. Det holder styr på vinduernes rækkefølge
(det øverste har tastaturet), nummererer dem fra 1 til 9 og udfører vindueskommandoerne: zoom, næste, luk, side om
side, overlappende, listen. Et skrivebord tegner intet selv, så det, der ligger bag det, ses mellem vinduerne; her er
det DOS Navigators skrivebordsmønster.

![To overlappende vinduer på et skrivebord, det andet øverst og aktivt](../../en/widgets/shots/desktop.svg)

## I markup

Vinduer, der er erklæret som et skrivebords børn, er på det fra starten, nummereret i rækkefølge; det sidste ligger
øverst. Deres rektangler er tilstand, som brugeren ændrer, så de gives med `=` og bindes aldrig.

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

Placér skrivebordet, hvor vinduerne må være, som regel så det fylder båndet mellem en menulinje og en tastelinje;
dets størrelse bindes af den, der placerer det, og hvert vindue trækkes tilbage på det, når det skrumper.

## I Python

`open()` lægger et vindue øverst, nummererer det og giver det tastaturet:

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

Derefter, mens programmet kører:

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

## Egenskaber og metoder

| Navn | Hvad det er |
|---|---|
| `active_window` | Det øverste vindue, som har tastaturet; `None` på et tomt skrivebord. Reaktiv. |
| `open_windows` | Vinduerne i den rækkefølge, de kom, en tuple, der udskiftes, når et åbnes eller lukkes. Reaktiv: bind til den for at vise dem. |
| `open(window)` | Læg et vindue øverst, nummerér det og giv det tastaturet. |
| `activate(window)` | Hæv et vindue og giv det kontrolelementet tilbage, der sidst havde dets tastatur. |
| `close_window(window)` | Tag et vindue af; det næste aktiveres, og numrene rykker sammen. |
| `windows()` | Vinduerne, nederst til øverst. |
| `window_numbered(n)` | Vinduet med nummer *n*, hvis der er et. |
| `next_window()`, `previous_window()` | Aktivér det næste eller forrige vindue. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigators *Vindue > Side om side*, *Overlappende* og *Luk alle*. |

## Hændelser og taster

| Hændelse | Hvornår |
|---|---|
| `OpenedEvent` | Et vindue blev åbnet, mens programmet kører. |
| `EmptiedEvent` | Det sidste vindue blev lukket. |

| Tast | Hvad den gør |
|---|---|
| Ctrl+F5 | Ændr størrelse på eller flyt det aktive vindue |
| Alt+Z | Zoom det aktive vindue |
| F9, Shift+F9 | Det næste eller forrige vindue |
| Ctrl+F4 | Luk det aktive vindue |
| Alt+0, Win+0 | Listen over vinduer |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Vinduet med det nummer |

Tasterne når skrivebordet efter det aktive vindues egne børn, så et vindue kan tage en for sig selv.

## Se også

- [`Desktop` i biblioteksreferencen](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
