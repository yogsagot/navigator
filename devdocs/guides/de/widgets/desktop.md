<!-- source: 1c0cf3dcafd1 -->
# Desktop

Die Ebene, auf der die Fenster leben: Turbo Visions `TDeskTop`, ohne dessen Hintergrund. Er verwaltet die Reihenfolge
der Fenster (das oberste hat die Tastatur), nummeriert sie von 1 bis 9 und führt die Fensterbefehle aus: Zoomen,
nächstes, Schließen, Nebeneinander, Überlappend, die Liste. Ein Desktop zeichnet selbst nichts, sodass zwischen den
Fenstern zu sehen ist, was dahinter liegt; hier ist das das Desktop-Muster von DOS Navigator.

![Zwei überlappende Fenster auf einem Desktop, das zweite oben und aktiv](../../en/widgets/shots/desktop.svg)

## In Markup

Fenster, die als Kinder eines Desktops deklariert sind, liegen von Anfang an darauf, der Reihe nach nummeriert; das
letzte liegt oben. Ihre Rechtecke sind Zustand, den der Benutzer ändert, deshalb werden sie mit `=` angegeben, nie
gebunden.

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

Platzieren Sie den Desktop dort, wo die Fenster hin dürfen, meist füllend im Streifen zwischen einer Menüleiste und
einer Tastenleiste; seine Größe bindet, wer ihn platziert, und jedes Fenster wird auf ihn zurückgezogen, wenn er
schrumpft.

## In Python

`open()` legt ein Fenster obenauf, nummeriert es und gibt ihm die Tastatur:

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

Danach, bei laufender Anwendung:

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

## Eigenschaften und Methoden

| Name | Bedeutung |
|---|---|
| `active_window` | Das oberste Fenster, das die Tastatur hat; `None` auf einem leeren Desktop. Reaktiv. |
| `open_windows` | Die Fenster in der Reihenfolge, in der sie kamen, als Tupel, das ersetzt wird, wenn eines geöffnet oder geschlossen wird. Reaktiv: Binden Sie daran, um sie aufzulisten. |
| `open(window)` | Ein Fenster obenauf legen, nummerieren und ihm die Tastatur geben. |
| `activate(window)` | Ein Fenster nach vorn holen und ihm das Steuerelement zurückgeben, das zuletzt seine Tastatur hatte. |
| `close_window(window)` | Ein Fenster entfernen; das nächste wird aktiviert, und die Nummern rücken auf. |
| `windows()` | Die Fenster, von unten nach oben. |
| `window_numbered(n)` | Das Fenster mit der Nummer *n*, falls vorhanden. |
| `next_window()`, `previous_window()` | Das nächste oder vorige Fenster aktivieren. |
| `tile()`, `cascade()`, `close_all()` | *Fenster > Nebeneinander*, *Überlappend* und *Alle schließen* von DOS Navigator. |

## Ereignisse und Tasten

| Ereignis | Wann |
|---|---|
| `OpenedEvent` | Ein Fenster wurde geöffnet, während die Anwendung läuft. |
| `EmptiedEvent` | Das letzte Fenster wurde geschlossen. |

| Taste | Wirkung |
|---|---|
| Ctrl+F5 | Größe oder Lage des aktiven Fensters ändern |
| Alt+Z | Das aktive Fenster zoomen |
| F9, Shift+F9 | Das nächste oder vorige Fenster |
| Ctrl+F4 | Das aktive Fenster schließen |
| Alt+0, Win+0 | Die Liste der Fenster |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Das Fenster mit dieser Nummer |

Die Tasten erreichen den Desktop nach den eigenen Kindern des aktiven Fensters, sodass ein Fenster eine davon für
sich nehmen kann.

## Siehe auch

- [`Desktop` in der Bibliotheksreferenz](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
