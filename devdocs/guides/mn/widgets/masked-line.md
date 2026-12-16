<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Цифрүүд нь тогтмол байртай мөр: огноо, цаг, файлын горим. Тусгаарлагчид мөрийн нэг хэсэг бөгөөд тэдгээрийн дээгүүр бичих боломжгүй; зөвхөн цифр, түүнд зориулсан байранд л орно. Доор нь [InputLine](input-line.md) байдаг тул түүний байх ёстой газарт байрлана.

![Харилцах цонх дахь хоёр масктай мөр: огноо ба наймтын файлын горим](../../en/widgets/shots/masked-line.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` бол хэлбэр: `9` нь цифрийн байр, `A` нь 12 цагийн форматын `am`/`pm`-ийн `a` эсвэл `p`-ийн байр, бусад бүх зүйл өөрөөрөө зурагдаж, алгасагдана. `mask_for("%d-%m-%Y")` (мөн энэ модульд) `strftime` форматаас маскыг гаргаж авна.

## Python-д

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` бол тусгаарлагчидтайгаа бүхэл текст. Хоосон мөр цифр орох хүртэл хоосон хэвээр байна; түүний дараа хоосон байр нь хоосон зай болно, тиймээс огноо болгон уншихаасаа өмнө `value`-г шалгана уу.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `mask` | `""` | Хэлбэр: `9` цифрийн байр, `A` нь `am`/`pm`-ийн байр, бусад бүх зүйл шууд тэмдэгт. |
| `base` | `10` | Байр ямар цифр авах: `0`-ээс `base - 1` хүртэл; файлын горимд найм. |
| `page_keys` | `True` | PgUp ба PgDn байрыг аравтаар алхуулах эсэх; унтраалттай бол тэд гадагш дамжина. |
| `value` | `""` | Текст, [InputLine](input-line.md)-ийнх шиг. |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Цифр | Курсорын доорх байрыг дарж бичнэ; курсор дараагийнх руу шилжинэ |
| `a`, `p` | Курсор хаана ч байсан `am`/`pm` байрыг тохируулна |
| Left, Right, Home, End | Байруудын хооронд шилжинэ |
| Up, Down | Курсорын доорх тоог байрын утгаар алхуулна, шилжүүлэг ба эргэлттэйгээр |
| PgUp, PgDn | Түүнээс арав дахин их алхамаар |
| Delete, Backspace | Курсорын доорх байрыг хоосолно; Backspace дараа нь буцаж алхана |
| Alt+Down | [DateField](date-field.md) эсвэл [TimeField](time-field.md) дотор товчныхоо сонгогчийг унжуулна |

Харилцах цонхны өөрийнхөөс бусад бүх товчийг, үсэг болон буулгалтыг оруулаад, хүлээж авахгүй.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
