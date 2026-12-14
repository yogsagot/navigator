<!-- source: 9c2100ae9b4a -->
# Tooltip

Оквир у коме се приказује `tooltip` виџета: navkit га поставља поред показивача када миш застане на виџету који га
има, и уклања га при следећем уносу. Shift+F11 приказује савет за место на коме је тастатура, за терминал који не
јавља мировање показивача и за свакога ко не посеже за мишем. Ви дајете текст; апликација прави оквир.

![Дијалог са фокусом на другом пољу за потврду, испод њега приказан његов савет](../../en/widgets/shots/tooltip.svg)

## У означавању

`tooltip` је својство сваког виџета, па је то један ред где год да је виџет декларисан:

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

Кластер прима по један савет за сваку ставку (`tooltips`); ставка без њега приказује сопствени `tooltip` кластера.
Виџет без савета приказује оно што каже најближи предак који га има.

## У Python-у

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

Слика приказује Shift+F11 притиснут на другом пољу за потврду: `app.show_focus_tooltip()` чини исто из кода. Виџет
који исцртава више ствари одговара по месту, преклапањем `tooltip_at(x, y)`, а помоћу `tooltip_anchor()` каже где је
међу њима тастатура:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Тастери у савету

Обичан стринг се приказује какав јесте, са свим тилдама, па путању никада не треба escape-овати. Да бисте тастер
издвојили бојом `key` савета, саставите текст помоћу `with_keys`, који га претвара у `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Својства

| На сваком виџету | Шта је |
|---|---|
| `tooltip` | Оно што приказује миш који мирује на њему; `""` ако нема ништа. |
| `tooltip_passes` | Да ли, када нема сопственог, пушта претке да одговоре. `False` на клизачу списка. |
| `tooltip_at(x, y)` | Савет у тачки, у сопственим координатама: `tooltip`, осим ако није преклопљено. |
| `tooltip_anchor()` | Где је тастатура у њему, за Shift+F11: текстуални курсор, иначе угао. |

| На апликацији | Шта је |
|---|---|
| `tooltip_delay` | Милисекунде које показивач мирује пре него што се оквир појави. |
| `show_focus_tooltip()` | Одмах приказује савет места на коме је тастатура; `False` тамо где га нема. |

Сам виџет `Tooltip` има `text` (ред по `\n`) и `anchor`, ћелију показивача. Поставља се једну ћелију испод и десно
од сидра, или лево од њега или изнад њега тамо где би прешао ивицу, и прелама редове шире од екрана. Његов део
`::key` боји тастере наведене у `Markup`.

## Видети такође

- [`Tooltip` у референтном приручнику библиотеке](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), оквир који сам нестаје
- [Widget](widget.md), где је `tooltip` декларисан
