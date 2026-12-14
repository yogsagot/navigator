<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-дің он алты түсінің төртке төрт торы, оның біреуі таңдалған: Turbo Vision-ның `TColorSelector`-ы. Оның серігі
`ColorDisplay` таңдалып жатқан түстердегі мәтін үлгісін көрсетеді. Navigator-дағы *Параметрлер > Түстер* осылардан
құрылған.

![Мәтін түсі мен фон түсін таңдайтын екі селектор және таңдалған жұптағы мәтін үлгісі](../../en/widgets/shots/color-selector.svg)

## Белгілеуде

`color` -- `COLORS` ішіндегі индекс, атрибут байтының ретімен берілген он алты атау. Екі селекторға байланған
`ColorDisplay` олар өзгерген сайын соларға ереді:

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

## Python-да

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

Селектор он екі баған (үш бағаннан төрт ұяшық) және төрт жол. `choose(index)` -- перне немесе шерту істейтін әрекет;
шақырушыдағы түс он алтының ешқайсысы болмаса, `color` мәні `-1` болады, сонда ешбір ұяшық белгіленбейді.

## Қасиеттер

| Виджет | Қасиет | Әдепкі | Бұл не |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Таңдалған түстің `COLORS` ішіндегі индексі, немесе ешқайсысы болмаса `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Үлгі салынатын стиль. |
| `ColorDisplay` | `text` | `" Text "` | Көрсетілетін мәтін, көрініс бойымен қайталанады (аударылады). |

Түстер атымен салынады, сондықтан `blue` -- терминал немесе бекітілген палитра көк ретінде нені салса, сол. `ColorDisplay`
пернетақтаны ешқашан алмайды.

## Пернелер

| Перне | Не істейді |
|---|---|
| Left, Right | Алдыңғы немесе келесі түс, шетінен басына айналып |
| Up, Down | Бір жол жоғары немесе төмен; шетінен келесі бағанға өтеді, сондықтан басып тұрған перне барлық түсті аралап шығады |

Шерту тінтуір меңзерінің астындағы ұяшықты таңдайды; ұяшықтың үстінде тұрғанда түстің атауы көрсетіледі.

## Сондай-ақ қараңыз

- [`ColorSelector` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Стильдер кестелері](../06-stylesheets.md)
