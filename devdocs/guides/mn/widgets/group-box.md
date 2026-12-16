<!-- source: 9e5d10a7bc22 -->
# GroupBox

Хоорондоо холбоотой удирдлагын элементүүдийг тойрсон, гарчигтай нэг шугаман хүрээ, DOS Navigator-ийн *Системийн мэдээлэл* өөрийн хайрцгуудыг зурсантай адил: дээд шугам дээрээ шошготой Turbo Vision-ий хүрээтэй харагдац. Хэзээ ч гарыг авдаггүй; доторх удирдлагын элементүүд нь авна.

![Хоёр сонгох нүдийг тойрсон Options гарчигтай бүлгийн хайрцаг](../../en/widgets/shots/group-box.svg)

## Тэмдэглэгээнд

Хүүхдүүд хайрцгийн өөрийн координатад байрлана; хүрээ тал бүрээс гаднах мөр ба баганыг эзэлдэг тул эхний чөлөөт нүд `x: 1`, `y: 1` байна.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python-д

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `title` | `""` | Дээд ирмэг дээрх бичвэр, хоёр нүдний зайтай, хоёр талдаа хоосон зайтай; `~A~` хэсэг товчлолын өнгөөр зурагдана. Хоосон бол: бичвэргүй. |

| Загварын шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `border` | `single` | Хүрээний тэмдэгтүүд: хайрцгийн тэмдэгтийн багцуудын нэг (`single`, `double`...). |

Түүний хэсгүүд нь `title` ба `shortcut` бөгөөд загварын хүснэгт бичвэр болон тэмдэглэсэн үсгийг будахад зориулагдсан.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Загварын хүснэгт](../06-stylesheets.md)
