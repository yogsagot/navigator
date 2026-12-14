<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-ის თექვსმეტი ფერის ოთხ-ოთხზე ბადე, რომელშიც ერთი არჩეულია: Turbo Vision-ის `TColorSelector`. მისი პარტნიორი `ColorDisplay` აჩვენებს ტექსტის ნიმუშს არჩევის პროცესში მყოფი ფერებით. Navigator-ში *ოფციები > ფერები* მათგან არის აგებული.

![წინა პლანისა და ფონის ფერის სელექტორები და ტექსტის ნიმუში არჩეული წყვილით](../../en/widgets/shots/color-selector.svg)

## მარკირებაში

`color` არის ინდექსი `COLORS`-ში — თექვსმეტი სახელი ატრიბუტის ბაიტის რიგით. `ColorDisplay`, რომელიც ორ სელექტორზეა მიბმული, მათ ცვლილებებს მიჰყვება:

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

## Python-ში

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

სელექტორი თორმეტი სვეტის (სამ-სამი სვეტის ოთხი უჯრა) და ოთხი სტრიქონის ზომისაა. `choose(index)` არის ის, რასაც ღილაკი ან დაწკაპუნება აკეთებს; `color` არის `-1`, როცა ის, რაც გამომძახებელს აქვს, თექვსმეტიდან არცერთია, და მაშინ არცერთი უჯრა არ არის მონიშნული.

## თვისებები

| ვიჯეტი | თვისება | ნაგულისხმევი | რა არის |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | არჩეული ფერის ინდექსი `COLORS`-ში, ან `-1`, თუ არცერთი. |
| `ColorDisplay` | `sample` | `Style()` | სტილი, რომლითაც ნიმუში იხატება. |
| `ColorDisplay` | `text` | `" Text "` | რა ჩანს, ხედის მთელ სიგანეზე გამეორებული (ნათარგმნი). |

ფერები სახელით იხატება, ასე რომ, `blue` არის ის, რასაც ტერმინალი ან მიმაგრებული პალიტრა ლურჯად ხატავს. `ColorDisplay` კლავიატურას არასოდეს იღებს.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Left, Right | წინა ან შემდეგი ფერი, წრიულად |
| Up, Down | სტრიქონით ზემოთ ან ქვემოთ; კიდიდან გასვლისას შემდეგ სვეტზე, ასე რომ, დაჭერილი ღილაკი ყველა ფერს ჩამოივლის |

დაწკაპუნება მაჩვენებლის ქვეშ მყოფ უჯრას ირჩევს; უჯრაზე მაუსის მიტანა ფერის სახელს აჩვენებს.

## იხილეთ აგრეთვე

- [`ColorSelector` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [სტილების ცხრილები](../06-stylesheets.md)
