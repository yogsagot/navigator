<!-- source: a743ccc0260b -->
# Modal

Хаагдах хүртлээ бүх оролтыг барьдаг, тогтмол, төвд байрласан, хүрээтэй хайрцаг: [Dialog](dialog.md) бүрийн хүрээ,
гарчиг ба хаах тэмдэг, товчнууд ба хариугүйгээр. Ямар нэг зүйл харуулж, кодоор хаагддаг хайрцагт ашигла, жишээ нь
"түр хүлээнэ үү"; асуудаг бүх зүйлд `Dialog` ашигла.

![Хавтас уншиж байгааг мэдээлж буй модал хайрцаг](../../en/widgets/shots/modal.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Хэмжээ нь `modal_width` ба `modal_height`-д холбогдсон бөгөөд хайрцаг төвд байрлана: эдгээрийг оноо, `width` ба
`height`-г хэзээ ч бүү оноо; эс бөгөөс хайрцаг харуулагдахдаа бүх дэлгэцээр сунана.

## Python-д

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модал `execute()`-гүй: түүнийг програмын `overlay()`-гаар гаргаж, `close()`-оор хаана. Түүнийг нээлттэй байх хооронд
гаднах товч ба хулганы дарлт хаана ч хүрэхгүй бөгөөд хаагдахад фокус өмнө байсан газартаа буцна.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `title` | `""` | Дээд захын төвд, хоёр талдаа нэг хоосон зайтай. |
| `modal_width`, `modal_height` | `50`, `10` | Хүсдэг хэмжээ; төвд байрлана. |
| `closable` | `True` | `[■]` булан зурагдах эсэх, түүн дээр хулганаар дарахад хайрцаг хаагдах эсэх. |
| `first_focus` | `None` | Гар эхлээд очих удирдлагын элемент, эсвэл Tab-ын дарааллын эхнийх. |
| `help_topic` | `""` | Гар энд байх үед F1-ийн харуулах зүйл. |

Загварын шинж чанарууд: `border` (анхдагчаар `double`) ба `::title`, `::icon` хэсгүүд. Модал сүүдэр тусгана.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Alt+үсэг | Бичвэр нь тэр үсгийг `~`-ээр тэмдэглэсэн удирдлагын элементийг идэвхжүүлнэ |

Tab ба Esc нь [Dialog](dialog.md)-ийнх; энгийн модал тэдгээрийг удирдлагын элементүүддээ үлдээнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
