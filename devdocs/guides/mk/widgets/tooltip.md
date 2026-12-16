<!-- source: 9c2100ae9b4a -->
# Tooltip

Кутијата во која се прикажува `tooltip` на виџетот: navkit поставува една покрај покажувачот кога глушецот ќе застане
на виџет што има совет (tooltip), и ја тргнува при следниот внес. Shift+F11 го прикажува советот на местото каде што е
тастатурата, за терминал што не известува за покажувач што мирува и за оној што не посегнува по глушецот. Вие го
давате текстот; апликацијата ја прави кутијата.

![Дијалог со фокусирано второ поле за избор и неговиот совет прикажан под него](../../en/widgets/shots/tooltip.svg)

## Во јазикот за означување

`tooltip` е својство на секој виџет, па тоа е еден ред каде и да е деклариран виџетот:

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

Кластерот зема по еден совет за секоја ставка (`tooltips`); ставка без свој совет го прикажува сопствениот `tooltip`
на кластерот. Виџет без совет го прикажува она што го кажува најблискиот предок што има совет.

## Во Python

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

Сликата е Shift+F11 притиснат на второто поле за избор: `app.show_focus_tooltip()` го прави истото од кодот. Виџет што
исцртува повеќе работи одговара според местото, препокривајќи го `tooltip_at(x, y)`, и со `tooltip_anchor()` кажува
каде е тастатурата меѓу нив:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Тастери во совет

Обична низа се прикажува таква каква што е, заедно со тилдите, па патеката никогаш не треба да се избегнува
(escape). За да издвоите тастер во бојата `key` на советот, изградете го текстот со `with_keys`, што го прави
`Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Својства

| На кој било виџет | Што е |
|---|---|
| `tooltip` | Што покажува глушецот што мирува на него; `""` за ништо. |
| `tooltip_passes` | Дали, без свој совет, им дозволува на предците да одговорат. `False` на лентата за лизгање на листа. |
| `tooltip_at(x, y)` | Советот во точка во неговите сопствени координати: `tooltip`, освен ако е препокриен. |
| `tooltip_anchor()` | Каде е тастатурата во него, за Shift+F11: курсорот за текст, инаку аголот. |

| На апликацијата | Што е |
|---|---|
| `tooltip_delay` | Милисекунди што покажувачот мирува пред да се појави кутијата. |
| `show_focus_tooltip()` | Веднаш го прикажува советот на тастатурата; `False` таму каде што го нема. |

Самиот виџет `Tooltip` има `text` (по еден ред на `\n`) и `anchor`, ќелијата на покажувачот. Се поставува една ќелија
под и десно од сидрото, или лево или над него таму каде што би го преминал работ, и ги прекршува редовите пошироки од
екранот. Неговиот дел `::key` ги бои тастерите именувани во `Markup`.

## Видете исто така

- [`Tooltip` во референцата за библиотеката](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), кутија што си оди сама
- [Widget](widget.md), каде што е деклариран `tooltip`
