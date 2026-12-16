<!-- source: 2d50aa797923 -->
# DateButton

Огнооны мөрийн хажуудах `▐↓▌` ба түүний унжуулдаг `Calendar`: сонгодог заагчтай Turbo Vision-ий `TCalendarView`.
Товч мөрөө `date_format`-аар уншиж, тэр өдөр (эсвэл өнөөдөр) дээр нээгдэж, сонгосон өдрийг ижил бичлэгээр буцааж
бичнэ. [DateField](date-field.md) нь бичвэр, мөр ба энэ товчийг нэг дор нэгтгэсэн зүйл.

![Хуанли нь унжсан огнооны мөр, 2026 оны 3-р сар](../../en/widgets/shots/date-button.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` нь товчийн уншиж, дүүргэдэг мөрийг нэрлэнэ. Мөрөнд Alt+Down дарвал товч дээр хулганаар дарсантай адил хуанли
унжина.

## Python-д

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` нь хуанлийг кодоос унжуулна; `Calendar`-ыг, эсвэл мөр огноо авч чадахгүй бол `None`-г буцаана.

## Хуанли (Calendar)

Хуанли нэг сарыг харуулна: дээд мөрөнд хоёр сумны хооронд сар ба он, гарагийн нэрс, зургаан долоо хоног, тэдгээрийн
доор заагчийн доорх өдрийг `date_format`-аар бичсэнээр -- сонгоход ийм зүйл бичигдэнэ. Долоо хоног даваа гарагаас
эхэлнэ (`first_weekday`, эсвэл бүх хуанлид `CalendarView.default_first_weekday`). Сар эсвэл он дээр хулганаар дарвал
тэдгээрийн жагсаалт унжина. `CalendarView` бол хүрээгүй ижил сүлжээ, өөрийн цонхонд зориулсан.

| `CalendarView`-ийн шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `day` | `2000-01-01` | Заагчийн доорх өдөр; харагдах сар нь түүний сар. |
| `first_weekday` | `0` | Эхний баганын гараг: 0 нь даваа, 6 нь ням. |
| `date_format` | `""` | Долоо хоногуудын доорх мөр өдрийг хэрхэн бичих; хоосон бол ийм мөр байхгүй. |
| `system` | `"gregorian"` | Сүлжээний хуанлийн систем, `navml.calendars.SYSTEMS`-ийн түлхүүр. |
| `label` | `""` | Долоо хоногуудын доорх мөр өдрийг аль хуанлиар бичих. |
| `compact` | `False` | Зөвхөн тухайн сард байгаа долоо хоногууд, бичсэн мөр шууд тэдгээрийн доор. |

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `link` | `None` | Товчийн уншиж, дүүргэдэг мөр. |
| `date_format` | `"%d-%m-%Y"` | Мөр огноог хэрхэн бичих, `strftime`-ийн заалтуудаар. |

## Товчнууд

Мөрөнд:

| Товч | Юу хийдэг |
|---|---|
| Alt+Down | Хуанлийг унжуулна |
| Up, Down | Курсорын доорх хэсгээр огноог алхуулна |

Хуанлид:

| Товч | Юу хийдэг |
|---|---|
| Left, Right, Up, Down | Нэг өдөр, нэг долоо хоног |
| PgUp, PgDn | Нэг сар |
| Ctrl+PgUp, Ctrl+PgDn | Нэг жил |
| Home, End | Сарын эхний ба сүүлийн өдөр |
| T | Өнөөдөр |
| M, Y | Сар эсвэл жилийн жагсаалтыг унжуулна |
| Tab, Shift+Tab | Өдрүүд, сар ба оны хооронд |
| Enter, Space | Өдрийг сонгоно: мөрөнд орно |
| Esc | Хаана, мөрийг байсан хэвээр нь үлдээнэ |

Өдөр дээр хулганаар дарвал түүнийг сонгоно; сум дээр дарах эсвэл дугуйг эргүүлэхэд сар солигдоно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
