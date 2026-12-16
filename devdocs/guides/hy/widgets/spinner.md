<!-- source: b45439e2b546 -->
# Spinner

Մեկ վանդակ, որը պտտվում է, քանի դեռ աշխատանքն ընթանում է. այն աշխատանքի համար, որի ավարտը հնարավոր չէ ասել, որպեսզի *Reading file* ասող տուփը կախված ծրագրի տեսք չունենա։ Այն ինքնըստինքյան առաջ է շարժվում ամեն `interval` միլիվայրկյանը մեկ, քանի դեռ էկրանին է։

![Ֆայլ կարդացող տուփ, պտտվող ցուցիչը (spinner) իր հաղորդագրության կողքին](../../en/widgets/shots/spinner.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python-ում

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Այն սկսում է պտտվել, երբ մոնտաժվում է, և կանգ է առնում, երբ հեռացվում է. ձեռքով սկսելու կամ կանգնեցնելու ոչինչ չկա։ Սահմանեք `interval`-ի արժեքը `0`, որպեսզի այն անշարժ կանգնի, կամ թաքցրեք այն (`visible`), երբ աշխատանքն ավարտված է։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `interval` | `100` | Միլիվայրկյաններ կադրերի միջև. `0` կամ պակասը կանգնեցնում է այն։ |
| `frame` | `0` | Որ կադրն է ցույց տրված. այն հաշվում է վեր անվերջ, վանդակը ցույց է տալիս դրա մնացորդը՝ բաժանած հավաքածուի երկարության վրա։ |

| Ոճի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `frames` | `auto` | Նիշերը, որոնցով այն պտտվում է. `auto` և `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) կամ `ascii`։ |

Նրա սեփական արժեքները վերագրվում են կառուցելուց հետո (`spinner.interval = 0`), ոչ թե փոխանցվում որպես անվանված արգումենտներ։

## Տե՛ս նաև

- [`Spinner` գրադարանի տեղեկատուում](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md)՝ այն աշխատանքի համար, որի երկարությունը հայտնի է
- [Timer](timer.md), որն աշխատում է նույն ժամացույցով
