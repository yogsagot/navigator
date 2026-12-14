<!-- source: 4c2eabd8dc21 -->
# Toast

Пролазна реч: мали уоквирени оквир који каже да се нешто догодило, да је копирање у позадини завршено, и нестаје сам
после неколико секунди или на клик. Никада не прима тастатуру и не чека одговор; за то користите
[Dialog](dialog.md).

![Искачуће обавештење насловљено Copy са текстом 12 files copied, доле десно на екрану](../../en/widgets/shots/toast.svg)

## У означавању

Искачуће обавештење се прави када се нешто догоди, па га поставља руковалац уместо да се декларише. Прозор ипак може
да му да сопствено место:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` трајно задржава декларисано обавештење. Оно које би нестало само уклонило би се из стабла, и
означавању не би остало ништа да прикаже следећи пут.

## У Python-у

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Додајте га виџету изнад кога се приказује, обично корену: `app.root.add(toast)`. Висина и ширина су му везане, не
додељене, иначе би га распоред корена направио великим као екран; вежите и `x` и `y` да би остао у углу и при
промени величине. Своје `seconds` броји од тренутка монтирања и уклања се сам када прођу или када се на њега кликне;
дајте `gone` позивљиви објекат да бисте то сазнали, на пример да сабијете гомилу обавештења:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` га уклања одмах.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `text` | `""` | Шта каже, у једном реду. |
| `title` | `""` | На горњој ивици, као наслов прозора. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Колико дуго остаје; `0.0` или мање значи док се не кликне. Број у покретном зарезу: `seconds=0` се одбија. |
| `natural_width` | израчунато | Колико би желео да буде широк: текст са размаком и оквиром са обе стране, или простор наслова. |
| `gone` | `None` | Позива се са обавештењем када оно нестане. |

Висина му је 3 реда. Леви клик на њега га уклања. Боје су му боје правила `Toast` у табели стилова, у темама
програма Navigator боје савета.

## Видети такође

- [`Toast` у референтном приручнику библиотеке](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), други оквир који сам долази и одлази
- [Dialog](dialog.md) за поруку која чека одговор
