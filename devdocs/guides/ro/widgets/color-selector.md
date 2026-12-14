<!-- source: 54ae5f94b021 -->
# ColorSelector

O grilă de patru pe patru cu cele șaisprezece culori ale PC-ului, dintre care una aleasă: `TColorSelector` din Turbo Vision. Partenerul său, `ColorDisplay`, arată un eșantion de text în culorile alese. *Opțiuni > Culori* din Navigator este construit din ele.

![Un selector de culoare pentru prim-plan și unul pentru fundal, cu un eșantion de text în perechea aleasă](../../en/widgets/shots/color-selector.svg)

## În marcaj

`color` este un index în `COLORS`, cele șaisprezece nume în ordinea octetului de atribute. Un `ColorDisplay` legat de doi selectori îi urmează pe măsură ce se schimbă:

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

## În Python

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

Un selector are douăsprezece coloane (patru celule de câte trei) pe patru rânduri. `choose(index)` este ce face o tastă sau un clic; `color` este `-1` când ce deține apelantul nu este niciuna dintre cele șaisprezece, și atunci nicio celulă nu este marcată.

## Proprietăți

| Widget | Proprietate | Implicit | Ce este |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indexul culorii alese în `COLORS`, sau `-1` pentru niciuna. |
| `ColorDisplay` | `sample` | `Style()` | Stilul în care este desenat eșantionul. |
| `ColorDisplay` | `text` | `" Text "` | Ce se arată, repetat de-a lungul vederii (tradus). |

Culorile sunt desenate după nume, așa că `blue` este orice desenează terminalul, sau o paletă fixată, pentru albastru. Un `ColorDisplay` nu primește niciodată tastatura.

## Taste

| Tastă | Ce face |
|---|---|
| Left, Right | Culoarea anterioară sau următoare, reluând de la capăt |
| Up, Down | Un rând mai sus sau mai jos; peste o margine, pe coloana următoare, așa că o tastă ținută apăsată trece prin toate culorile |

Un clic alege celula de sub cursorul mouse-ului; trecerea peste una arată numele culorii.

## Vedeți și

- [`ColorSelector` în referința bibliotecii](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Foi de stil](../06-stylesheets.md)
