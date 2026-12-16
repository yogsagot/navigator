<!-- source: 9c2100ae9b4a -->
# Tooltip

Қуттие, ки `tooltip`-и виҷет дар он нишон дода мешавад: navkit онро дар паҳлӯи нишондиҳанда мегузорад, вақте ки муш
бар болои виҷете, ки маслиҳат дорад, қарор гирифт, ва бо вуруди навбатӣ онро мебарад. Shift+F11 маслиҳати ҷоеро
нишон медиҳад, ки клавиатура дар он аст, барои терминале, ки нишондиҳандаи қароргирифтаро хабар намедиҳад, ва барои
касе, ки ба муш даст дароз намекунад. Шумо матнро медиҳед; барнома қуттиро месозад.

![Равзанаи гуфтугӯ бо қуттии интихоби дуюми фокусдор ва маслиҳати он дар зераш](../../en/widgets/shots/tooltip.svg)

## Дар нишонагузорӣ

`tooltip` хосияти ҳар виҷет аст, бинобар ин дар ҳар ҷое, ки виҷет эълон шудааст, як сатр аст:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Кластер барои ҳар банд як маслиҳат мегирад (`tooltips`); банди бе маслиҳат `tooltip`-и худи кластерро нишон медиҳад.
Виҷети бе маслиҳат он чиро нишон медиҳад, ки наздиктарин аҷдоди маслиҳатдораш мегӯяд.

## Дар Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Акс ин пахши Shift+F11 дар қуттии интихоби дуюм аст: `app.show_focus_tooltip()` ҳаминро аз код мекунад. Виҷете, ки
якчанд чизро мекашад, аз рӯи ҷой ҷавоб медиҳад, `tooltip_at(x, y)`-ро аз нав муайян карда, ва бо `tooltip_anchor()`
мегӯяд, ки клавиатура дар байни онҳо дар куҷост:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Тугмаҳо дар маслиҳат

Сатри оддӣ ҳамон тавре ки ҳаст нишон дода мешавад, бо ҳамаи тилдаҳояш, бинобар ин роҳ ҳеҷ гоҳ ба эскейп (escaping)
ниёз надорад. Барои бо ранги `key`-и маслиҳат ҷудо кардани тугма матнро бо `with_keys` созед, ки онро `Markup`
мекунад:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Хосиятҳо

| Дар ҳар виҷет | Чист |
|---|---|
| `tooltip` | Он чи муши бар болояш қароргирифта нишон медиҳад; `""` барои ҳеҷ чиз. |
| `tooltip_passes` | Оё он, вақте ки маслиҳати худро надорад, ба аҷдодонаш имкон медиҳад ҷавоб диҳанд. Дар навори варақзании рӯйхат `False`. |
| `tooltip_at(x, y)` | Маслиҳат дар нуқтае дар координатаҳои худаш: `tooltip`, агар аз нав муайян нашуда бошад. |
| `tooltip_anchor()` | Клавиатура дар он дар куҷост, барои Shift+F11: курсори матн (caret), вагарна кунҷ. |

| Дар барнома | Чист |
|---|---|
| `tooltip_delay` | Миллисонияҳое, ки нишондиҳанда пеш аз пайдо шудани қуттӣ қарор мегирад. |
| `show_focus_tooltip()` | Маслиҳати клавиатураро ҳозир нишон медиҳад; дар ҷое, ки нест, `False`. |

Худи виҷети `Tooltip` `text` (барои ҳар сатр як `\n`) ва `anchor`, ҳуҷайраи нишондиҳанда, дорад. Он худро як ҳуҷайра
поён ва рости лангар ҷойгир мекунад, ё дар чап ё болои он, дар ҷое ки аз канор мегузашт, ва сатрҳои аз экран
васеътарро ба сатри нав мегузаронад. Қисми `::key`-и он тугмаҳои дар `Markup` номбаршударо ранг мекунад.

## Инчунин нигаред

- [`Tooltip` дар маълумотномаи китобхона](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), қуттие, ки худ аз худ меравад
- [Widget](widget.md), ки `tooltip` дар он эълон шудааст
