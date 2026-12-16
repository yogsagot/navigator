<!-- source: 5f9aca1879be -->
# TimeButton

Цагийн мөрийн хажуудах `▐↓▌` ба түүний унжуулдаг `TimePicker`: цаг, минут, секундыг зэрэгцүүлж, тус бүрийн дээр ба
доор сумтай жижиг цагны нүүр. Товч мөрөө `time_format`-аар уншиж, тэр цаг (эсвэл одоо) дээр нээгдэж, сонгосон цагийг
ижил бичлэгээр буцааж бичнэ. [TimeField](time-field.md) нь бичвэр, мөр ба энэ товчийг нэг дор нэгтгэсэн зүйл.

![Цаг сонгогч нь 09:30:00 дээр унжсан цагийн мөр](../../en/widgets/shots/time-button.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` нь товчийн уншиж, дүүргэдэг мөрийг нэрлэнэ. Мөрөнд Alt+Down дарвал товч дээр хулганаар дарсантай адил цаг
сонгогч унжина.

## Python-д

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` нь цаг сонгогчийг кодоос унжуулна; `TimePicker`-ийг, эсвэл мөр цаг авч чадахгүй бол `None`-г буцаана.

## Цаг сонгогч (TimePicker)

| `TimePicker`-ийн шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `values` | `(0, 0, 0)` | Цаг, минут ба секунд, үргэлж 24 цагийн хэлбэрээр. |
| `column` | `0` | Товчнууд тэдгээрийн алийг алхуулах: 0, 1 эсвэл 2. |
| `seconds` | `True` | Секунд харагдаж, алхагдах эсэх. |
| `twelve` | `False` | Цагийг 1-ээс 12 хүртэл харуулж, сүүлд `am`/`pm` баганатай эсэх. |

Товч `seconds` ба `twelve`-ийг өөрийн форматаас тохируулна: `%S` секундыг, `%p` нь `am`/`pm` баганыг харуулна.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `link` | `None` | Товчийн уншиж, дүүргэдэг мөр. |
| `time_format` | `"%H:%M:%S"` | Мөр цагийг хэрхэн бичих, `strftime`-ийн заалтуудаар. |

## Товчнууд

Мөрөнд:

| Товч | Юу хийдэг |
|---|---|
| Alt+Down | Цаг сонгогчийг унжуулна |
| Up, Down | Курсорын доорх хэсгээр цагийг алхуулна |

Цаг сонгогчид:

| Товч | Юу хийдэг |
|---|---|
| Left, Right, Tab, Shift+Tab | Цаг, минут эсвэл секундыг сонгоно |
| Up, Down | Сонгосныг нэгээр алхуулна, төгсгөлөөс эхэнд эргэж |
| PgUp, PgDn | Аравтаар алхуулна |
| хоёр цифр | Түүнийг тохируулж, дараагийнх руу шилжинэ |
| N | Одоо |
| A, P | 12 цагийн нүүрэнд үдээс өмнө эсвэл үдээс хойш |
| Enter | Сонгоно: цаг мөрөнд орно |
| Esc | Хаана, мөрийг байсан хэвээр нь үлдээнэ |

Тоон дээр хулганаар дарвал түүнийг сонгоно, `▲` эсвэл `▼` дээр дарвал алхуулна, тоон дээр дугуйг эргүүлбэл тэр тоог
алхуулна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
