<!-- source: 2693d2f09389 -->
# Timer

`interval` миллисекунд тутамд `TimerEvent` үүсгэдэг үл харагдах виджет; түүнийг агуулж буй виджет `on_timer`-ээр
боловсруулна. Юу ч зурахгүй, зай эзлэхгүй: модонд оруулбал залгаатай байх хугацаандаа цохилно.

![10 секундын дараа хаагдана гэж мэдээлэх харилцах цонх, текстийг нь таймер шинэчилж байна](../../en/widgets/shots/timer.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Таймер шинж чанарыг өөрчилж, түүнд холбогдсон текст дагана. Тэмдэглэгээн дэх `on_timer:` мөр бол цохилт бүрт
ажилладаг илэрхийлэл (statement); оронд нь метод нэрлэхийн тулд таймерт `id` өгч, гараар бичсэн хагаст
`on_<id>_timer` гэж бич.

## Python-д

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` илгээсэн бусад үйл явдлын адил таймераас гадагш явдаг тул `on_timer`-тэй хамгийн ойрын виджет түүнийг
хүлээн авна; боловсруулсан гэдгээ хэлэхийн тулд `True` буцаа. Цохилт үйл явдлын дараалалаар хүргэгддэг тул
боловсруулагч товчныхтой адил багцад ажиллаж, өөрчилсөн зүйл нь дараагийн кадрт зурагдана.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `interval` | `1000` | Үйл явдлуудын хоорондох миллисекунд. `0` буюу түүнээс бага бол зогсоно; өөрчлөлт тоолуурыг дахин эхлүүлнэ. |

| Үйл явдал | Боловсруулагч | Юу дамжуулдаг |
|---|---|---|
| `TimerEvent` | `on_timer` | Юу ч үгүй. |

Зөвхөн залгаатай үедээ тоолно: амьд модонд нэгдсэн үеэс, эсвэл өмнө залгагдсан модны хувьд програм эхлэх үеэс эхлэн
хасагдах хүртэл. Буцааж оруулбал шинээр тоолж эхэлнэ. Түүний цаг бол програмын `call_every`; виджет шаардлагагүй
давталтад түүнийг шууд ашигла.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ижил цагаар эргэдэг
- Илгээсэн үйл явдал хэрхэн явдгийг [Үйл явдал, тушаал ба товч](../05-events-commands-keys.md)-оос үзнэ үү
