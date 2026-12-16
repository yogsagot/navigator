<!-- source: 4c2eabd8dc21 -->
# Toast

Түр мэдэгдэл (toast): ямар нэг зүйл болсныг, тухайлбал ард хийгдэж байсан хуулалт дууссаныг хэлдэг жижиг хүрээтэй хайрцаг бөгөөд хэдэн секундын дараа эсвэл дарахад өөрөө алга болно. Хэзээ ч гарыг авдаггүй, ямар ч хариу хүлээдэггүй; тийм зүйлд [Dialog](dialog.md) ашиглана уу.

![Дэлгэцийн баруун доод буланд Copy гарчигтай, 12 files copied гэсэн түр мэдэгдэл](../../en/widgets/shots/toast.svg)

## Тэмдэглэгээнд

Түр мэдэгдэл ямар нэг зүйл болох үед үүсдэг тул зарлагдахын оронд боловсруулагчаас гаргагдана. Гэхдээ цонх түүнд өөрийн гэсэн байр өгч болно:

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

`seconds: 0.0` зарласан түр мэдэгдлийг үүрд үлдээнэ. Өөрөө алга болсон мэдэгдэл модноос хасагдах бөгөөд дараагийн удаа тэмдэглэгээнд харуулах юу ч үлдэхгүй.

## Python-д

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

Үүнийг дээр нь харагдах виджетэд, ихэвчлэн үндсэн виджетэд (root) нэмнэ: `app.root.add(toast)`. Түүний өндөр ба өргөн утга оноогдохгүй, холбогдоно, эс бөгөөс үндсэн виджетийн байрлал түүнийг дэлгэцийн хэмжээтэй болгоно; хэмжээ өөрчлөгдөхөд буланд нь үлдээхийн тулд `x` ба `y`-г ч холбоно. Залгагдсан (mount) мөчөөс эхлэн `seconds`-оо тоолж, тэр хугацаа өнгөрөх эсвэл түүн дээр дарахад өөрийгөө хасна; энэ тухай мэдэхийн тулд, жишээ нь хэд хэдэн мэдэгдлийн овоог нягтруулахын тулд `gone`-д дуудагдах функц өгнө:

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

`dismiss()` нэгийг нь даруй авч хаяна.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `text` | `""` | Хэлэх зүйл, нэг мөрөнд. |
| `title` | `""` | Цонхны гарчгийн адил дээд ирмэг дээр. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Хэр удаан харагдах; `0.0` эсвэл түүнээс бага бол дарах хүртэл. Float: `seconds=0`-ийг хүлээж авахгүй. |
| `natural_width` | тооцоолсон | Хүсэх өргөн: хоёр талдаа хоосон зай ба хүрээтэй текст, эсвэл гарчгийн эзлэх зай. |
| `gone` | `None` | Түр мэдэгдэл алга болсны дараа түүнийг дамжуулан дуудагдана. |

Өндөр нь 3 мөр. Түүн дээр хулганы зүүн товчоор дарахад алга болно. Өнгө нь загварын хүснэгт дэх `Toast` дүрмийнх, Navigator-ийн сэдвүүдэд зөвлөмжийнх.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), өөрөө гарч ирээд алга болдог нөгөө хайрцаг
- Хариу хүлээдэг мэдэгдэлд [Dialog](dialog.md)
