<!-- source: b45439e2b546 -->
# Spinner

Ажил үргэлжилж байх хооронд эргэдэг нэг нүд: хэзээ дуусахыг хэлж чадахгүй ажилд зориулсан бөгөөд *Reading file* гэсэн
хайрцаг гацсан програм мэт харагдахгүй байлгана. Дэлгэц дээр байх хугацаандаа `interval` миллисекунд тутамд өөрөө
урагшилна.

![Файл уншиж буй хайрцаг, мессежийн хажууд эргэлдэгч эргэж байна](../../en/widgets/shots/spinner.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python-д

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Залгагдахад эргэж эхэлж, хасагдахад зогсоно: гараар эхлүүлэх, зогсоох зүйл байхгүй. Зогсоохын тулд `interval`-ийг
`0` болгох, эсвэл ажил дуусмагц түүнийг нуух (`visible`).

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `interval` | `100` | Кадруудын хоорондох миллисекунд; `0` буюу түүнээс бага бол зогсоно. |
| `frame` | `0` | Аль кадр харагдаж байгаа; үүрд нэмэгдэх бөгөөд нүд үүнийг тэмдэгтийн олонлогийн уртад хуваасан үлдэгдлээр харуулна. |

| Загварын шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `frames` | `auto` | Эргэхдээ дамждаг тэмдэгтүүд: `auto` ба `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) эсвэл `ascii`. |

Түүний өөрийн утгуудыг түлхүүр үгээр дамжуулалгүй, байгуулсны дараа онооно (`spinner.interval = 0`).

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- Урт нь мэдэгдэж буй ажилд [ProgressBar](progress-bar.md)
- Ижил цаг дээр ажилладаг [Timer](timer.md)
