<!-- source: 5cc31465d886 -->
# ChoiceField

Нэг мөрөнд бичвэр, [ChoiceLine](choice-line.md) ба түүний сонголтуудыг унжуулдаг `▐↓▌` товч: утга нь зөвхөн тогтмол
жагсаалтын нэг байж болох [Field](field.md). Зөвхөн тэмдэглэгээгээр бичигдсэн, гурван хүүхэдтэй `HorizontalLayout`.

![Харилцах цонх дахь хоёр сонголтын талбар, эзэмшигч "root", бүлэг "staff"](../../en/widgets/shots/choice-field.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python-д

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` ба `choices` нь мөрийн ба товчийнх нь өөр нэр (alias) тул дуудагч дотор нь гар хүргэх шаардлагагүй:
`dialog.owner.value`. Өөр нэр зөвхөн талбар хүүхдүүдээ бүтээсний дараа зорилтдоо хүрдэг тул тэдгээрийг байгуулагчийн
түлхүүр үгээр биш, байгуулсны дараа оноо.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `label_text` | `""` | Бичвэр; мөрт фокус өгдөг нэг `~A~` үсэгтэй. |
| `label_width` | `12` | Мөрийн өмнө бичвэрийн эзлэх баганын тоо. |
| `value` | `""` | Мөр дэх текст: `choices`-ийн нэг, эсвэл анх өгсөн утга. |
| `choices` | `[]` | Товчийн унжуулдаг зүйлс. |
| `key` | `""` | Талбаруудаа анхны утгаар дүүргэж, цуглуулдаг хуудсанд зориулсан, юуг засдагийн нэр. |

Энэ нь нэг мөр өндөр; доор нь `height: 1` бүү бич. Хүүхдүүд нь `caption`, `entry` ба `history`.

## Товчнууд

[ChoiceLine](choice-line.md)-ийнх шиг: Tab, Shift+Tab, Esc, Up, Down ба Alt+үсгээс бусад товч бүр жагсаалтыг
унжуулна, хэвлэгдэх тэмдэгт түүн дотор хайна. Alt ба бичвэрийн үсэг гарыг мөрөнд шилжүүлнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
