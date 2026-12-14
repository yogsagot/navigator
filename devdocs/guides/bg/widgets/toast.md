<!-- source: 4c2eabd8dc21 -->
# Toast

Мимолетна дума: малка кутия с рамка, която казва, че нещо се е случило (копиране във фонов режим е приключило) и
изчезва сама след няколко секунди или при щракване. Никога не взема клавиатурата и не чака отговор; за това използвайте
[Dialog](dialog.md).

![Изскачащо известие със заглавие Copy, което казва 12 files copied, в долния десен ъгъл на екрана](../../en/widgets/shots/toast.svg)

## В маркирането

Изскачащото известие се създава, когато нещо се случи, затова се показва от обработчик, а не се декларира. Прозорецът
все пак може да му даде собствено място:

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

`seconds: 0.0` задържа декларираното известие завинаги. Известие, което изчезне само, би било премахнато от дървото и
маркирането не би имало какво да покаже следващия път.

## В Python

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

Добавете го към уиджета, над който се показва, обикновено корена: `app.root.add(toast)`. Височината и ширината му се
обвързват, а не се присвояват, иначе подредбата на корена го прави голямо колкото екрана; обвържете и `x` и `y`, за да
остане в ъгъла при преоразмеряване. То отброява своите `seconds` от момента на монтирането си и се премахва, когато те
изтекат или когато се щракне върху него; дайте на `gone` извикваем обект, за да научите за това, например за да
сгъстите купчина от тях:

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

`dismiss()` премахва едно известие веднага.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `text` | `""` | Какво казва, на един ред. |
| `title` | `""` | На горния ръб, както заглавието на прозорец. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Колко дълго остава; `0.0` или по-малко означава до щракване. Число с плаваща запетая: `seconds=0` се отказва. |
| `natural_width` | изчислява се | Колко широко би искало да бъде: текстът с интервал и рамката от двете страни или мястото за заглавието. |
| `gone` | `None` | Извиква се с известието, след като то е изчезнало. |

Височината му е 3 реда. Щракване с левия бутон върху него го премахва. Цветовете му са тези на правилото `Toast` в
стиловия лист, в темите на Navigator — тези на подсказката.

## Вижте също

- [`Toast` в справочника на библиотеката](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), другата кутия, която идва и си отива сама
- [Dialog](dialog.md) за съобщение, което чака отговор
