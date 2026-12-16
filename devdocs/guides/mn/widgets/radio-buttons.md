<!-- source: 6d035ea79436 -->
# RadioButtons

Яг нэг нь сонгогддог сонголтуудын багана: Turbo Vision-ийн `TRadioButtons`. Түүний `value` нь сонгогдсоны индекс.
[CheckBoxes](check-boxes.md)-ийн нэгэн адил [Cluster](cluster.md) юм.

![Харилцах цонхон дахь гурван радио товч, хоёр дахь нь сонгогдсон](../../en/widgets/shots/radio-buttons.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python-д

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Хариуг индекс эсвэл түүний бичвэрээр уншина уу:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Бичвэрүүд, тус бүр заавал биш `~A~` үсэгтэй. |
| `value` | `0` | Сонгосон зүйлийн индекс. |
| `sel` | `0` | Гар дээр нь байгаа зүйл; энд түүнийг шилжүүлэх нь зүйлийг мөн сонгоно. |
| `enable_mask` | `-1` | Сонгож болох зүйлс, тус бүрд нэг бит; цэвэрлэсэн бит зүйлийг саарал болгоно. |
| `tooltips` | `[]` | Зүйл бүрийн зөвлөмж, `items`-тэй ижил дарааллаар. |
| `choice` | | Сонгосон бичвэр, `~` тэмдэггүйгээр (зөвхөн унших). |

`height`-д багтахаас олон мөр нь өөр баганад үргэлжилнэ.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down, Home, End | Шилжиж, очсон зүйлээ сонгох |
| Left, Right | Хэд хэдэн багана байвал дараагийн багана |
| Space | Зүйлийг сонгох |
| Alt+үсэг, үсэг | Бичвэр нь тэр үсгийг тэмдэглэсэн зүйлийг сонгох |

Хулганаар дарахад хулганы заагчийн доорх зүйл сонгогдоно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
