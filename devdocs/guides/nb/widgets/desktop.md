<!-- source: 1c0cf3dcafd1 -->
# Desktop

Laget vinduene lever på: Turbo Visions `TDeskTop`, uten bakgrunnen. Det holder orden på vinduenes rekkefølge (det
øverste har tastaturet), nummererer dem fra 1 til 9 og kjører vinduskommandoene: zoom, neste, lukk, side ved side,
overlappende, listen. Et skrivebord tegner ingenting selv, så det som ligger bak, vises mellom vinduene; her er det
DOS Navigators skrivebordsmønster.

![To overlappende vinduer på et skrivebord, det andre øverst og aktivt](../../en/widgets/shots/desktop.svg)

## I markering

Vinduer som er deklarert som barn av et skrivebord, er på det fra starten, nummerert i rekkefølge; det siste ligger
øverst. Rektanglene deres er tilstand som brukeren endrer, så de gis med `=`, aldri bundet.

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

Plasser skrivebordet der vinduene kan være, vanligvis slik at det fyller båndet mellom en menylinje og en tastelinje;
størrelsen bindes av den som plasserer det, og hvert vindu trekkes tilbake inn på det når det krymper.

## I Python

`open()` legger et vindu øverst, nummererer det og gir det tastaturet:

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

Deretter, mens programmet kjører:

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

## Egenskaper og metoder

| Navn | Hva det er |
|---|---|
| `active_window` | Det øverste vinduet, som har tastaturet; `None` på et tomt skrivebord. Reaktiv. |
| `open_windows` | Vinduene i den rekkefølgen de kom, en tuppel som erstattes når ett åpnes eller lukkes. Reaktiv: bind til den for å liste dem. |
| `open(window)` | Legger et vindu øverst, nummererer det og gir det tastaturet. |
| `activate(window)` | Hever et vindu og gir det tilbake kontrollen som sist hadde tastaturet i det. |
| `close_window(window)` | Tar et vindu bort; det neste aktiveres, og numrene tettes. |
| `windows()` | Vinduene, fra nederst til øverst. |
| `window_numbered(n)` | Vinduet med nummer *n*, om det finnes. |
| `next_window()`, `previous_window()` | Aktiverer neste eller forrige vindu. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigators *Vindu > Side ved side*, *Overlappende* og *Lukk alle*. |

## Hendelser og taster

| Hendelse | Når |
|---|---|
| `OpenedEvent` | Et vindu ble åpnet mens programmet kjører. |
| `EmptiedEvent` | Det siste vinduet ble lukket. |

| Tast | Hva den gjør |
|---|---|
| Ctrl+F5 | Endrer størrelse på eller flytter det aktive vinduet |
| Alt+Z | Zoomer det aktive vinduet |
| F9, Shift+F9 | Neste eller forrige vindu |
| Ctrl+F4 | Lukker det aktive vinduet |
| Alt+0, Win+0 | Listen over vinduer |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Vinduet med det nummeret |

Tastene når skrivebordet etter det aktive vinduets egne barn, så et vindu kan ta en for seg selv.

## Se også

- [`Desktop` i bibliotekreferansen](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
