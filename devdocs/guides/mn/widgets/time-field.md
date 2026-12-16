<!-- source: 2238d4e7a151 -->
# TimeField

Бичвэр, цаг агуулсан мөр ба цаг сонгох цагийн нүүрийг унжуулдаг `▐↓▌` товч: түүхийн товч нь
[TimeButton](time-button.md) байдаг [Field](field.md). Мөр нь `time_format`-ийн заасан байранд цифрүүдтэй
[MaskedLine](masked-line.md) юм.

![Харилцах цонхон дахь 09:30:00 агуулсан цагийн талбар](../../en/widgets/shots/time-field.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md)-ийн нэгэн адил `TimeField` өөрийн өндөргүй: `height: 1` бичнэ үү. `value` нь мөрийн текст,
`time_format`-ийн бичлэгээр; талбарыг бүтээсний дараа нэг удаа тохируулна.

12 цагийн форматыг (`%I:%M %p`) `am`/`pm`-тэй уншиж, бичнэ; `%S`-гүй формат цагийн нүүрнээс ч секундийг хасна.

## Python-д

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `label_text` | `""` | Нэг `~A~` хэсэгтэй бичвэр. |
| `label_width` | `12` | Мөр эхлэхээс өмнө бичвэр хэдэн багана эзлэх. |
| `time_format` | `"%H:%M:%S"` | Мөр цагийг хэрхэн бичих, `strftime`-ийн заалтуудаар. |
| `value` | `""` | Мөр дэх текст (түүний `MaskedLine`-ийн `value`-ийн өөр нэр). |

Түүний хүүхдүүд id-тай: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ба `picker`
([TimeButton](time-button.md)).

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| цифрүүд | Форматын заасан байрнуудад дарж бичнэ |
| Up, Down | Курсорын доорх байраар цагийг алхамлан өөрчилж, хоногийг тойрон эргэнэ |
| Alt+Down | Цагийн нүүрийг унжуулах |
| Alt+үсэг | Бичвэрийн тэмдэглэсэн үсэг мөрийг фокуслана |

Алхамлахад цаг шиг дараагийн орон руу шилжинэ: `23:59:30` дээр нэг минут нэмэхэд `00:00:30`.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
