<!-- source: 4c2eabd8dc21 -->
# Toast

Мимобіжне повідомлення: невелике вікно в рамці, яке каже, що щось сталося — скажімо, копіювання у фоні завершилося, — і зникає саме за кілька секунд або після клацання. Воно ніколи не бере клавіатуру й не чекає відповіді; для цього використовуйте [Dialog](dialog.md).

![Спливне повідомлення із заголовком Copy і текстом 12 files copied у правому нижньому куті екрана](../../en/widgets/shots/toast.svg)

## У розмітці

Спливне повідомлення створюється, коли щось стається, тому його показують з обробника, а не оголошують. Проте вікно може відвести йому власне місце:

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

`seconds: 0.0` залишає оголошене спливне повідомлення назавжди. Те, що зникло б саме, було б вилучене з дерева, і розмітці наступного разу не було б чого показати.

## У Python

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

Додайте його до віджета, над яким воно показується, зазвичай до кореня: `app.root.add(toast)`. Його висота й ширина прив'язані, а не присвоєні, інакше компонування кореня зробить його завбільшки з екран; прив'яжіть також `x` і `y`, щоб воно лишалося в куті після зміни розміру. Воно відлічує свої `seconds` від монтування і вилучає себе, коли вони минуть або коли по ньому клацнуть; передайте в `gone` викликуваний об'єкт, щоб дізнатися про це, — наприклад, щоб зсунути стос таких повідомлень:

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

`dismiss()` прибирає його негайно.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `text` | `""` | Що воно каже, в один рядок. |
| `title` | `""` | На верхньому краї, як заголовок вікна. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Скільки воно показується; `0.0` або менше — до клацання. Число з рухомою комою: `seconds=0` відхиляється. |
| `natural_width` | обчислювана | Якої ширини воно хотіло б бути: текст із пропуском і рамкою з обох боків або місце для заголовка. |
| `gone` | `None` | Викликається зі спливним повідомленням, коли воно зникло. |

Його висота — 3 рядки. Клацання лівою кнопкою по ньому закриває його. Його кольори — кольори правила `Toast` у таблиці стилів, у темах Navigator — кольори підказки.

## Див. також

- [`Toast` у довіднику бібліотеки](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md) — інше вікно, яке з'являється і зникає саме
- [Dialog](dialog.md) — для повідомлення, що чекає відповіді
