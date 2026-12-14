<!-- source: f217fd9d443a -->
# WindowStrip

Le finestre di un [Desktop](desktop.md) su una sola riga, per numero, con quella in cima evidenziata; un clic su una
la porta in primo piano e la rotellina le scorre una dopo l'altra. Navigator la mette all'estremità destra della sua
barra dei menu. Non disegna nulla finché le finestre sono meno di due, perché una sola non è mai nascosta.

![Una barra dei menu con la striscia delle finestre all'estremità destra, sopra tre finestre](../../en/widgets/shots/window-strip.svg)

## Nel markup

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

La striscia viene dopo la barra, così la disegna sopra.

## In Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `desktop` | `None` | Il desktop di cui si elencano le finestre. |
| `labels` | `False` | Se un chip porta lo `short_name()` della finestra dopo il suo numero. |
| `align` | `"left"` | A quale estremità della sua larghezza si tengono i chip: `"left"` o `"right"`. |

I nomi troppo lunghi per la larghezza vengono accorciati in modo uniforme, fino ai soli numeri; ciò che ancora non ci
sta viene contato alla fine come `+3`. Il tooltip di un chip è il nome completo della sua finestra e il tasto che la
porta in primo piano.

Le sue parti per un foglio di stile: `WindowStrip::chip` e `WindowStrip::number`, ciascuna con `:selected` per la
finestra in cima.

## Eventi e tasti

Non prende alcun tasto. Un clic su un chip attiva quella finestra; la rotellina sopra la striscia porta in primo piano
il numero successivo o precedente, ricominciando dal primo dopo l'ultimo.

## Vedi anche

- [`WindowStrip` nel riferimento della libreria](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Finestre e menu](../10-windows-and-menus.md)
