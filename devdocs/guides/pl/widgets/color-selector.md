<!-- source: 54ae5f94b021 -->
# ColorSelector

Siatka cztery na cztery z szesnastoma kolorami PC, z których jeden jest wybrany: `TColorSelector` z Turbo Vision. Jego
partner `ColorDisplay` pokazuje próbkę tekstu w wybieranych kolorach. Z nich zbudowane jest okno Opcje > Kolory
w Navigatorze.

![Selektor koloru pierwszego planu i tła z próbką tekstu w wybranej parze](../../en/widgets/shots/color-selector.svg)

## W znacznikach

`color` to indeks w `COLORS`, szesnastu nazwach w kolejności bajtu atrybutu. `ColorDisplay` powiązany z dwoma
selektorami podąża za nimi, gdy się zmieniają:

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

## W Pythonie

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

Selektor ma dwanaście kolumn (cztery komórki po trzy) na cztery wiersze. `choose(index)` to to, co robi klawisz lub
kliknięcie; `color` wynosi `-1`, gdy to, co ma wywołujący, nie jest żadnym z szesnastu kolorów, i wtedy żadna komórka
nie jest oznaczona.

## Właściwości

| Widżet | Właściwość | Domyślnie | Co to jest |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeks wybranego koloru w `COLORS` albo `-1`, gdy brak. |
| `ColorDisplay` | `sample` | `Style()` | Styl, w którym rysowana jest próbka. |
| `ColorDisplay` | `text` | `" Text "` | To, co jest pokazane, powtarzane w poprzek widoku (tłumaczone). |

Kolory są malowane po nazwie, więc `blue` to to, co terminal albo przypięta paleta rysuje jako niebieski.
`ColorDisplay` nigdy nie przejmuje klawiatury.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Left, Right | Poprzedni lub następny kolor, z zawijaniem |
| Up, Down | Wiersz w górę lub w dół; poza krawędzią na następną kolumnę, więc przytrzymany klawisz przechodzi przez wszystkie kolory |

Kliknięcie wybiera komórkę pod wskaźnikiem; najechanie na nią pokazuje nazwę koloru.

## Zobacz też

- [`ColorSelector` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Arkusze stylów](../06-stylesheets.md)
