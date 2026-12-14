<!-- source: 1c0cf3dcafd1 -->
# Desktop

Lagret som fönstren bor på: Turbo Visions `TDeskTop`, utan dess bakgrund. Det håller ordning på fönstren (det översta
har tangentbordet), numrerar dem 1 till 9 och kör fönsterkommandona: zooma, nästa, stäng, sida vid sida, överlappande,
listan. Ett skrivbord ritar ingenting självt, så det som ligger bakom syns mellan fönstren; här är det DOS Navigators
skrivbordsmönster.

![Två överlappande fönster på ett skrivbord, det andra överst och aktivt](../../en/widgets/shots/desktop.svg)

## I märkspråket

Fönster som deklareras som ett skrivbords barn finns på det från början, numrerade i ordning; det sista ligger
överst. Deras rektanglar är tillstånd som användaren ändrar, så de ges med `=`, binds aldrig.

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

Placera skrivbordet där fönstren får vara, oftast så att det fyller bandet mellan en menyrad och en tangentrad; dess
storlek binds av den som placerar det, och varje fönster dras tillbaka in på det när det krymper.

## I Python

`open()` lägger ett fönster överst, numrerar det och ger det tangentbordet:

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

Sedan, medan programmet kör:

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

## Egenskaper och metoder

| Namn | Vad det är |
|---|---|
| `active_window` | Det översta fönstret, som har tangentbordet; `None` på ett tomt skrivbord. Reaktivt. |
| `open_windows` | Fönstren i den ordning de kom, en tupel som ersätts när ett öppnas eller stängs. Reaktivt: bind till den för att lista dem. |
| `open(window)` | Lägger ett fönster överst, numrerar det och ger det tangentbordet. |
| `activate(window)` | Lyfter fram ett fönster och ger det tillbaka den kontroll som senast hade dess tangentbord. |
| `close_window(window)` | Tar bort ett fönster; nästa aktiveras och numren sluter sig. |
| `windows()` | Fönstren, nerifrån och upp. |
| `window_numbered(n)` | Fönstret med nummer *n*, om det finns. |
| `next_window()`, `previous_window()` | Aktiverar nästa eller föregående fönster. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigators *Fönster > Sida vid sida*, *Överlappande* och *Stäng alla*. |

## Händelser och tangenter

| Händelse | När |
|---|---|
| `OpenedEvent` | Ett fönster öppnades medan programmet kör. |
| `EmptiedEvent` | Det sista fönstret stängdes. |

| Tangent | Vad den gör |
|---|---|
| Ctrl+F5 | Ändrar storlek på eller flyttar det aktiva fönstret |
| Alt+Z | Zoomar det aktiva fönstret |
| F9, Shift+F9 | Nästa eller föregående fönster |
| Ctrl+F4 | Stänger det aktiva fönstret |
| Alt+0, Win+0 | Listan över fönster |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Fönstret med det numret |

Tangenterna når skrivbordet efter det aktiva fönstrets egna barn, så ett fönster kan ta en för egen räkning.

## Se även

- [`Desktop` i biblioteksreferensen](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Fönster och menyer](../10-windows-and-menus.md)
