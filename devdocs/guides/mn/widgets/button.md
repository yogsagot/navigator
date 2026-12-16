<!-- source: c05477d6bb32 -->
# Button

Голдоо бичвэртэй, хагас блокоор зурсан сүүдэртэй, дарж болох хайрцаг: DOS Navigator-ийн зурдаг Turbo Vision-ий
`TButton`. `►` ба `◄` нь Enter дарахад аль товч дарагдахыг тэмдэглэнэ. Дарагдахдаа өөрийн `command`-ыг хүснэ, эсвэл
дарах үйл явдал илгээнэ.

![Талбарын хажууд Browse товчтой, доор нь OK ба Cancel товчтой харилцах цонх](../../en/widgets/shots/button.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Товч хоёр мөр өндөр (нүүр ба сүүдэр), нүүрээсээ нэг багана өргөн. `on_click:` бол нэг мөрийн боловсруулагч; ийм мөр
байхгүй бол `id`-тэй хүүхэд дээр дарсан нь Python хагаст `on_<id>_click` болж хүрнэ:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-д

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Дарах үйл явдал илгээхийн оронд тушаал ажиллуулдаг товч түүнийг `command=` гэж авна: тушаалын класс эсвэл объект
бөгөөд товч эсвэл цэсийн зүйлийн хүсдэгтэй адилаар хүсэгдэнэ.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `text` | `""` | Бичвэр; түүнийг дардаг үсгийг тэмдэглэсэн нэг `~A~` хэсэгтэй. |
| `default` | `False` | Enter харилцах цонхны аль ч хэсгээс энэ товчийг дарах эсэх. Харилцах цонхонд нэг л байна. |
| `command` | `None` | Дарагдахад хүсэх тушаалын класс эсвэл объект; `None` бол оронд нь дарах үйл явдал илгээнэ. |
| `flat` | `False` | Сүүдэргүй зурагдаж, нүүр нь тэгш өнцөгтийг бүхэлд нь дүүргэнэ: мөрийн хажуудах нэг мөр өндөр жижиг товч. |
| `down` | `False` | Дарагдсан байдлаар зурагдах эсэх: хулганы эсвэл Space-ийн доор барьж байхад. |

## Үйл явдал ба товчнууд

| Үйл явдал | Хэзээ |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, өөрийн Alt+үсэг эсвэл хулганаар дарахад, `command` байхгүй үед |

| Товч | Юу хийдэг |
|---|---|
| Enter, Space | Дарна; Space-ийг суллах үед дарагдана |
| Alt+үсэг | Харилцах цонхны аль ч хэсгээс гарыг авч, дарна |
| Left, Up, Right, Down | Гарыг эгнээний хөрш товч руу шилжүүлнэ |

Хулганы товчийг түүн дээр суллах үед дарах үйл явдал ирнэ. Түүний зөвлөмж түүнийг дардаг товчнуудыг нэрлэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md), [Үйл явдал, тушаал ба товч](../05-events-commands-keys.md)
