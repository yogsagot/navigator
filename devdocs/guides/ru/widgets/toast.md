<!-- source: 4c2eabd8dc21 -->
# Toast

Мимолётное сообщение: небольшое окошко в рамке, которое говорит, что что-то произошло — закончилось фоновое
копирование, — и исчезает само через несколько секунд или по щелчку. Оно никогда не получает клавиатуру и не ждёт
ответа; для этого используйте [Dialog](dialog.md).

![Уведомление с заголовком Copy и текстом «12 files copied» в правом нижнем углу экрана](../../en/widgets/shots/toast.svg)

## В разметке

Уведомление создаётся, когда что-то происходит, поэтому его выводит обработчик, а не объявление. Но окно может
отвести ему собственное место:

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

`seconds: 0.0` оставляет объявленное уведомление навсегда. Исчезнувшее само было бы удалено из дерева, и разметке
нечего было бы показать в следующий раз.

## На Python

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

Добавьте его к виджету, поверх которого оно показывается, обычно к корню: `app.root.add(toast)`. Его высота и ширина
привязаны, а не присвоены, иначе компоновка корня сделает его размером с экран; привяжите и `x` с `y`, чтобы оно
оставалось в углу при изменении размера. Оно отсчитывает свои `seconds` с момента монтирования и удаляет себя, когда
они истекут или по нему щёлкнут; передайте в `gone` вызываемый объект, чтобы узнать об этом, например чтобы сомкнуть
стопку уведомлений:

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

`dismiss()` убирает уведомление сразу.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `text` | `""` | Что оно говорит, в одну строку. |
| `title` | `""` | На верхней кромке, как заголовок окна. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Сколько оно остаётся на экране; `0.0` или меньше — до щелчка. Число с плавающей точкой: `seconds=0` отклоняется. |
| `natural_width` | вычисляемое | Какой ширины оно хотело бы быть: текст с пробелом и рамкой с каждой стороны или место для заголовка. |
| `gone` | `None` | Вызывается с уведомлением, когда оно исчезло. |

Его высота — 3 строки. Щелчок левой кнопкой по нему убирает его. Его цвета — из правила `Toast` в таблице стилей, в
темах Navigator — цвета подсказки.

## См. также

- [`Toast` в справочнике по библиотеке](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md) — другое окошко, которое появляется и исчезает само
- [Dialog](dialog.md) — для сообщения, которое ждёт ответа
