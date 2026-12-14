<!-- source: 54ae5f94b021 -->
# ColorSelector

PC'nin on altı renginden oluşan, biri seçili dörde dörtlük bir ızgara: Turbo Vision'ın `TColorSelector`'ı. Eşi `ColorDisplay`, seçilmekte olan renklerde bir metin örneği gösterir. Navigator'daki *Seçenekler > Renkler* bunlardan kurulmuştur.

![Bir ön plan ve bir arka plan renk seçicisi, seçili çiftte bir metin örneğiyle](../../en/widgets/shots/color-selector.svg)

## İşaretleme dilinde

`color`, `COLORS` içindeki bir indekstir: öznitelik baytının sırasındaki on altı ad. İki seçiciye bağlanmış bir `ColorDisplay` onlar değiştikçe onları izler:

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

## Python'da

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

Bir seçici on iki sütun (üçer sütunluk dört hücre) ve dört satırdır. `choose(index)` bir tuşun ya da tıklamanın yaptığı şeydir; çağıranın elindeki renk on altıdan hiçbiri değilse `color` `-1` olur ve o zaman hiçbir hücre işaretlenmez.

## Özellikler

| Widget | Özellik | Varsayılan | Nedir |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Seçili rengin `COLORS` içindeki indeksi, ya da hiçbiri için `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Örneğin çizildiği stil. |
| `ColorDisplay` | `text` | `" Text "` | Gösterilen, görünüm boyunca yinelenen metin (çevrilir). |

Renkler adlarıyla çizilir; bu yüzden `blue`, terminalin ya da sabitlenmiş bir paletin mavi için çizdiği renktir. Bir `ColorDisplay` klavyeyi hiçbir zaman almaz.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Left, Right | Önceki ya da sonraki renk, başa sararak |
| Up, Down | Bir satır yukarı ya da aşağı; kenardan taşınca bir sonraki sütuna geçer, böylece basılı tutulan bir tuş bütün renkleri dolaşır |

Bir tıklama işaretçinin altındaki hücreyi seçer; fareyle bir hücrenin üzerinde durmak rengin adını gösterir.

## Ayrıca bakınız

- [`ColorSelector`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stil sayfaları](../06-stylesheets.md)
