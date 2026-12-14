<!-- source: 54ae5f94b021 -->
# ColorSelector

Una griglia quattro per quattro dei sedici colori del PC, uno dei quali scelto: il `TColorSelector` di Turbo Vision. Il
suo compagno `ColorDisplay` mostra un campione di testo nei colori che si stanno scegliendo. *Opzioni > Colori* in
Navigator è costruito con questi due.

![Un selettore del colore di primo piano e uno dello sfondo, con un campione di testo nella coppia scelta](../../en/widgets/shots/color-selector.svg)

## Nel markup

`color` è un indice in `COLORS`, i sedici nomi nell'ordine del byte di attributo. Un `ColorDisplay` collegato a due
selettori li segue mentre cambiano:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## In Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Un selettore è largo dodici colonne (quattro celle da tre) e alto quattro righe. `choose(index)` è ciò che fanno un
tasto o un clic; `color` vale `-1` quando ciò che tiene il chiamante non è nessuno dei sedici, e allora nessuna cella è
segnata.

## Proprietà

| Widget | Proprietà | Predefinito | Che cos'è |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | L'indice del colore scelto in `COLORS`, oppure `-1` per nessuno. |
| `ColorDisplay` | `sample` | `Style()` | Lo stile in cui è disegnato il campione. |
| `ColorDisplay` | `text` | `" Text "` | Ciò che viene mostrato, ripetuto lungo la vista (tradotto). |

I colori sono disegnati per nome, quindi `blue` è ciò che il terminale, o una tavolozza fissata, disegna per il blu. Un
`ColorDisplay` non prende mai la tastiera.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Left, Right | Il colore precedente o successivo, ricominciando dall'altro capo |
| Up, Down | Una riga su o giù; oltre un bordo sulla colonna successiva, così un tasto tenuto premuto percorre tutti i colori |

Un clic sceglie la cella sotto il puntatore; passarci sopra mostra il nome del colore.

## Vedi anche

- [`ColorSelector` nel riferimento della libreria](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Fogli di stile](../06-stylesheets.md)
