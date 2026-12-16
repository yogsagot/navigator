<!-- source: 9a294b3f4fbf -->
# DateField

Бичвэр, огноо агуулсан мөр, мөн огноо сонгох хуанли унжуулдаг `▐↓▌` товч: энэ нь [Field](field.md) бөгөөд түүхийн товч нь [DateButton](date-button.md) юм. Мөр нь `date_format`-ын заасан байрлалуудад цифртэй [MaskedLine](masked-line.md) юм.

![Харилцах цонх доторх 15-03-2026 огноотой огнооны талбар](../../en/widgets/shots/date-field.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md)-ээс ялгаатай нь `DateField` өөрийн өндөргүй: `height: 1` гэж бичнэ үү. `value` бол `date_format`-ын бичлэгээрх мөрийн текст. Түүнийг Python-оос анхны утгаар өгч (`dialog.due.value = "15-03-2026"`), мөн адилаар буцааж уншина; `datetime.datetime.strptime(value, format)` түүнийг огноо болгоно.

## Python-д

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `label_text` | `""` | Нэг `~A~` хэсэгтэй бичвэр. |
| `label_width` | `12` | Мөр эхлэхээс өмнө бичвэрийн эзлэх баганын тоо. |
| `date_format` | `"%d-%m-%Y"` | Мөр огноог хэрхэн бичих, `strftime`-ын заалтуудаар. |
| `value` | `""` | Мөр доторх текст (түүний `MaskedLine`-ийн `value`-ийн өөр нэр). |

Түүний хүүхдүүд id-тай: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ба `picker` ([DateButton](date-button.md)).

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| цифрүүд | Форматын заасан байрлалуудын дээгүүр бичигдэнэ |
| Up, Down | Огноог курсорын доорх байрлалаар алхуулна: нэг эсвэл арван өдөр, нэг эсвэл арван сар, нэгээс мянга хүртэл жил |
| Alt+Down | Хуанлийг унжуулна |
| Alt+үсэг | Бичвэрийн тэмдэглэсэн үсэг мөрөнд фокус өгнө |

Алхуулахад хуанлийн адил дараагийн нэгж рүү шилжинэ: `31-10-2026` дээр нэг өдөр нэмбэл `01-11-2026` болно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
