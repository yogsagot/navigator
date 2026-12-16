<!-- source: 4c2eabd8dc21 -->
# Toast

Мімалётнае паведамленне: невялікая скрынка ў рамцы, якая кажа, што нешта адбылося — скончылася капіраванне ў фоне, — і знікае сама праз некалькі секунд або па пстрычцы. Яно ніколі не бярэ клавіятуру і не чакае адказу; для гэтага карыстайцеся [Dialog](dialog.md).

![Усплывальнае паведамленне з загалоўкам Copy і тэкстам 12 files copied у правым ніжнім куце экрана](../../en/widgets/shots/toast.svg)

## У разметцы

Усплывальнае паведамленне ствараецца, калі нешта адбываецца, таму яго паказваюць з апрацоўшчыка, а не абвяшчаюць. Але акно можа даць яму ўласнае месца:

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

`seconds: 0.0` пакідае абвешчанае ўсплывальнае паведамленне назаўсёды. Тое, што знікла само, было б выдалена з дрэва, і разметцы не было б чаго паказаць у наступны раз.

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

Дадайце яго да віджэта, па-над якім яно паказваецца, звычайна да кораня: `app.root.add(toast)`. Яго вышыня і шырыня прывязаныя, а не прысвоеныя, інакш кампаноўка кораня зробіць яго памерам з экран; прывяжыце і `x` з `y`, каб яно заставалася ў куце пры змене памеру. Яно адлічвае свае `seconds` ад моманту мантавання і выдаляе сябе, калі яны мінуць або па ім пстрыкнуць; дайце `gone` функцыю, каб даведацца пра гэта, — напрыклад, каб ушчыльніць стос такіх паведамленняў:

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

`dismiss()` прыбірае яго адразу.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `text` | `""` | Што яно кажа, у адзін радок. |
| `title` | `""` | На верхнім краі, як загаловак акна. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Як доўга яно паказваецца; `0.0` або менш — да пстрычкі. Лік з плаваючай коскай: `seconds=0` адхіляецца. |
| `natural_width` | вылічальнае | Якой шырыні яно хацела б быць: тэкст з прабелам і рамкай з кожнага боку або месца для загалоўка. |
| `gone` | `None` | Выклікаецца з усплывальным паведамленнем, калі яно знікла. |

Яго вышыня — 3 радкі. Пстрычка левай кнопкай па ім закрывае яго. Яго колеры — з правіла `Toast` у табліцы стыляў, у тэмах Navigator — колеры падказкі.

## Глядзіце таксама

- [`Toast` у даведніку па бібліятэцы](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md) — іншая скрынка, якая з'яўляецца і знікае сама
- [Dialog](dialog.md) — для паведамлення, якое чакае адказу
