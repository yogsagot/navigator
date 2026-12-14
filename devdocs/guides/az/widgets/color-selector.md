<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-nin on altı rəngindən ibarət, birinin seçildiyi dördə dörd tor: Turbo Vision-un `TColorSelector`-u. Onun tərəfdaşı `ColorDisplay` seçilən rənglərdə mətn nümunəsi göstərir. Navigator-da *Seçimlər > Rənglər* bunlardan qurulub.

![Ön plan və fon rəngi seçiciləri və seçilmiş cütdə mətn nümunəsi](../../en/widgets/shots/color-selector.svg)

## Nişanlamada

`color` — `COLORS`-dakı indeksdir; `COLORS` atribut baytının sırasında on altı addır. İki seçiciyə bağlanmış `ColorDisplay` onlar dəyişdikcə onları izləyir:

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

## Python-da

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

Seçici on iki sütun (üç sütunluq dörd xana) və dörd sətirdir. `choose(index)` düymənin və ya klikin etdiyidir; çağıranın əlindəki rəng on altıdan heç biri olmadıqda `color` `-1` olur və onda heç bir xana işarələnmir.

## Xassələr

| Vidcet | Xassə | Standart | Nədir |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Seçilmiş rəngin `COLORS`-dakı indeksi, heç biri olmadıqda `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Nümunənin çəkildiyi üslub. |
| `ColorDisplay` | `text` | `" Text "` | Göstərilən, görünüş boyunca təkrarlanan mətn (tərcümə olunur). |

Rənglər adla çəkilir, ona görə `blue` terminalın və ya sabitlənmiş palitranın göy üçün çəkdiyi rəngdir. `ColorDisplay` heç vaxt klaviaturanı götürmür.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Left, Right | Əvvəlki və ya növbəti rəng, sonda başa qayıdır |
| Up, Down | Bir sətir yuxarı və ya aşağı; kənardan növbəti sütuna keçir, ona görə basılı saxlanan düymə bütün rəngləri gəzir |

Klik göstəricinin altındakı xananı seçir; birinin üzərində dayanmaq rəngin adını göstərir.

## Həmçinin baxın

- [`ColorSelector` kitabxana arayışında](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Üslub cədvəlləri](../06-stylesheets.md)
