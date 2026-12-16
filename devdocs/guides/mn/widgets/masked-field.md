<!-- source: 36b89890519f -->
# MaskedField

Бичвэр ба [MaskedLine](masked-line.md) зэрэгцээ: тогтмол байрлал дахь цифрүүд, өөр юу ч биш. [Field](field.md)-ийн хэлбэр, түүхийн товчгүй.

![Харилцах цонх доторх цаг агуулсан маскласан талбар](../../en/widgets/shots/masked-field.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python-д

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` нь доторх мөрд (`field.entry.value`) хоёр чиглэлд хүрдэг.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `value` | `""` | Мөр доторх текст (`entry.value`-ийн өөр нэр). |
| `label_text` | `""` | Нэг `~A~` хэсэгтэй бичвэр. |
| `label_width` | `12` | Мөр эхлэхээс өмнө бичвэрийн эзлэх баганууд. |
| `mask` | `""` | Хэлбэр: `9` бол цифрийн байрлал, бусад бүх тэмдэгт шууд утгаараа (literal). |
| `base` | `10` | Байрлал аль цифрүүдийг авах, `0`-ээс `base - 1` хүртэл. |
| `page_keys` | `True` | PgUp ба PgDn мөрийг арваар алхуулах уу, эсвэл гадагш дамжуулах уу. |
| `key` | `""` | Талбарын засдаг зүйл, нэрээр нь; талбаруудаа анхны утгаар дүүргэж, цуглуулдаг хуудсанд зориулсан. |

Түүний хэсгүүд id-тай: `caption` (`Label`) ба `entry` (`MaskedLine`).

## Товчнууд

Alt+үсэг гарыг мөрөнд шилжүүлнэ; бусад бүх товч [MaskedLine](masked-line.md)-ийнх.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
