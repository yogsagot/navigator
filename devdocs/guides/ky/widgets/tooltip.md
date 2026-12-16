<!-- source: 9c2100ae9b4a -->
# Tooltip

Виджеттин `tooltip`'и көрсөтүлүүчү кутуча: чычкан кеңеши бар виджеттин үстүндө токтоп калганда navkit аны көрсөткүчтүн
жанына чыгарат жана кийинки киргизүүдө алып салат. Shift+F11 клавиатура турган жердин кеңешин көрсөтөт — токтоп турган
көрсөткүч жөнүндө кабарлабаган терминал үчүн жана чычканга кол сунбаган адам үчүн. Текстти сиз бересиз; кутучаны
тиркеме түзөт.

![Экинчи желекчеси фокуста турган диалог, анын кеңеши астында көрсөтүлгөн](../../en/widgets/shots/tooltip.svg)

## Белгилөөдө

`tooltip` — ар бир виджеттин касиети, ошондуктан виджет кайда жарыяланбасын, ал бир сап:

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

Кластер ар бир пунктка бир кеңеш алат (`tooltips`); кеңеши жок пункт кластердин өзүнүн `tooltip`'ин көрсөтөт. Кеңеши
жок виджет кеңеши бар эң жакын ата-тегинин айтканын көрсөтөт.

## Python'до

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

Сүрөттө экинчи желекчеде Shift+F11 басылган: `app.show_focus_tooltip()` коддон ошону эле кылат. Бир нече нерсе тарткан
виджет орун боюнча жооп берет, `tooltip_at(x, y)`'ти кайра аныктап, ал эми клавиатура алардын кайсынысында экенин
`tooltip_anchor()` менен айтат:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Кеңештеги баскычтар

Жөнөкөй сап тильдалары менен кошо кандай болсо ошондой көрсөтүлөт, ошондуктан жолду эч качан экрандоонун кереги жок.
Баскычты кеңештин `key` түсү менен бөлүп көрсөтүү үчүн текстти `with_keys` менен куруңуз, ал аны `Markup` кылат:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Касиеттер

| Каалаган виджетте | Эмне |
|---|---|
| `tooltip` | Чычкан анын үстүндө токтогондо көрсөтүлүүчү нерсе; жок болсо `""`. |
| `tooltip_passes` | Өзүнүкү жок болгондо, ата-тектерине жооп берүүгө уруксат береби. Тизменин жылдыруу тилкесинде `False`. |
| `tooltip_at(x, y)` | Өз координаттарындагы чекиттеги кеңеш: кайра аныкталбаса, `tooltip`. |
| `tooltip_anchor()` | Shift+F11 үчүн, клавиатура анын кайсы жеринде: каретка, болбосо бурч. |

| Тиркемеде | Эмне |
|---|---|
| `tooltip_delay` | Кутуча чыкканга чейин көрсөткүч токтоп турган миллисекунддар. |
| `show_focus_tooltip()` | Клавиатуранын кеңешин азыр көрсөтөт; кеңеш жок жерде `False`. |

`Tooltip` виджетинин өзүндө `text` (ар бир сапка бир `\n`) жана көрсөткүчтүн уячасы болгон `anchor` бар. Ал өзүн
анкердин бир уяча астына жана оңуна жайгаштырат, же чектен чыгып кете турган болсо анын солуна же үстүнө, ал эми
экрандан кенен саптарды ташымалдайт. Анын `::key` бөлүгү `Markup`'та аталган баскычтарды боёйт.

## Ошондой эле караңыз

- [`Tooltip` китепкананын маалымдамасында](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), өзү кетүүчү кутуча
- `tooltip` жарыяланган [Widget](widget.md)
