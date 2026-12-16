<!-- source: 4c2eabd8dc21 -->
# Toast

Минлив збор: мала врамена кутија што кажува дека нешто се случило, дека завршило копирање во позадина, и што
исчезнува сама по неколку секунди или на клик. Никогаш не ја зема тастатурата и не чека одговор; за тоа користете
[Dialog](dialog.md).

![Известување насловено Copy што вели 12 files copied, долу десно на екранот](../../en/widgets/shots/toast.svg)

## Во јазикот за означување

Известувањето се прави кога нешто ќе се случи, па се прикажува од ракувач наместо да се декларира. Прозорецот сепак
може да му даде сопствено место:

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

`seconds: 0.0` го задржува декларираното известување засекогаш. Она што би исчезнало само би било отстрането од
дрвото, и јазикот за означување не би имал што да прикаже следниот пат.

## Во Python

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

Додајте го на виџетот над кој се прикажува, обично коренот: `app.root.add(toast)`. Неговите висина и ширина се
врзани, а не доделени, инаку распоредот на коренот го прави големо колку екранот; врзете ги и `x` и `y` за да остане
во аголот и по промена на големината. Ги брои своите `seconds` од моментот кога е монтирано и се отстранува само кога
ќе поминат или кога ќе се кликне на него; дајте му на `gone` повикувачки објект (callable) за да дознаете за тоа, за да
збиете куп известувања:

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

`dismiss()` го тргнува веднаш.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `text` | `""` | Што кажува, во еден ред. |
| `title` | `""` | На горниот раб, како насловот на прозорец. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Колку долго останува; `0.0` или помалку за додека не се кликне. Број со подвижна запирка: `seconds=0` се одбива. |
| `natural_width` | пресметано | Колку широко би сакало да биде: текстот со празно место и рамката од двете страни, или просторот за насловот. |
| `gone` | `None` | Се повикува со известувањето откако ќе исчезне. |

Неговата висина е 3 реда. Лев клик на него го отфрла. Неговите бои се оние на правилото `Toast` во листот со стилови,
во темите на Navigator оние на советот.

## Видете исто така

- [`Toast` во референцата за библиотеката](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), другата кутија што доаѓа и си оди сама
- [Dialog](dialog.md) за порака што чека одговор
