<!-- source: 78e589ee2582 -->
# ProgressBar

Ажил хийгдэхийн хэрээр дүүрдэг зурвас: `total`-аас `value`, DOS Navigator-ийн хэмжүүрийн тэмдэгтүүдээр зурагдана, хийгдсэн хэсэгт `█`, үлдсэнд `▒`. Түүний уртыг түүнийг байрлуулж буй тал тогтооно; хажууд нь хувь эсвэл тоо бичих нь таны хэрэг.

![Файл хуулж буй харилцах цонх, зурвас нь тавны хоёроор дүүрч, доор нь 40%](../../en/widgets/shots/progress-bar.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` ба `total`-ыг ажлыг тоолж буй зүйлд холбоно; аль нэг нь өөрчлөгдөх бүрт зурвас дахин зурагдана.

## Python-д

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Урсгал (thread) дээр хийгдэх ажил энгийн талбаруудад мэдээлнэ; тэдгээрийг `value` руу давталт дээр (таймер эсвэл илгээсэн үйл явдлаар) хуулна, хэзээ ч урсгалаас өөрөөс нь биш.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `value` | `0` | Ажил хэр хол явсан. |
| `total` | `0` | Ажил хэр хол үргэлжлэх. `0` эсвэл түүнээс бага бол дотор нь юу ч байхгүй ажил бөгөөд дууссан гэж харагдана. |
| `fraction` | тооцоолсон | Хэр их хийгдсэн, 0-ээс 1 хүртэл. |
| `percent` | тооцоолсон | Бүхэл хувь, доош нь бүхэлчилсэн: зөвхөн дууссан үед 100. |

| Загварын шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `chars` | `dos` | Тэмдэгтүүд: `dos` (`█▒`) эсвэл `ascii` (`#.`). |
| `::done` хэсэг | виджетийн загвар | Хийгдсэн хэсэг, загварын хүснэгт үлдсэнээс нь тусад нь будахад. |

Өндөр нь анхдагчаар нэг мөр. Өөрийн `tooltip` байхгүй бол хулганыг дээр нь тогтооход хэр их хийгдсэн, хэдээс, хэд үлдсэнийг яг таг харуулна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Төгсгөлийг нь тодорхойлох боломжгүй ажилд [Spinner](spinner.md)
- Урсгалаас мэдээлэх тухай [Үйл явдлын давталт](../02-event-loop.md)
