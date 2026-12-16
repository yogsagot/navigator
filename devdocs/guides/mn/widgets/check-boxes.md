<!-- source: ab11515117ab -->
# CheckBoxes

Бие биенээсээ хамааралгүй асаах/унтраах нүднүүдийн багана: Turbo Vision-ий `TCheckBoxes`. Түүний `value` нь нэг тоо бөгөөд элемент бүрт нэг бит ногдоно, тиймээс эхний ба сүүлийнх нь чагтлагдсан гурван нүд `0b101` гэж уншигдана. Энэ нь [Cluster](cluster.md) бөгөөд [RadioButtons](radio-buttons.md) ч мөн адил.

![Харилцах цонх дахь гурван сонгох нүд: эхний ба сүүлийнх нь чагтлагдсан, дунд нь холимог төлөвтэй](../../en/widgets/shots/check-boxes.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Чагтуудыг Python-оос тоогоор урьдчилан тавина: `dialog.options.value = 0b101`.

## Python-д

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Битээр эсвэл бичвэрээр нь буцааж уншина:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` нь нүдийг асаалттай ч, унтраалттай ч биш `[?]` гэж харуулна: хоорондоо зөрөх хэд хэдэн зүйлийг нэг харилцах цонхоор засах үед. Ийм бит `value`-д унтраалттай байна. Дарахад асаалттай болно; `tristate`-д буй бит дахин `[?]` руу буцаж болно.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Бичвэрүүд, тус бүр сонголтоор `~A~` үсэгтэй. |
| `value` | `0` | Чагтлагдсан нүднүүд, *i* дүгээр элементэд *i* дүгээр бит. |
| `mixed` | `0` | `[?]` гэж харагдах нүднүүд. |
| `tristate` | `0` | Дарахад `[?]` руу буцаж болох нүднүүд. |
| `sel` | `0` | Гар дээр байгаа элемент; түүнийг хөдөлгөхөд юу ч чагтлагдахгүй. |
| `enable_mask` | `-1` | Өөрчилж болох элементүүд, тус бүрд нэг бит; цэвэрлэсэн бит элементийг саарал болгоно. |
| `tooltips` | `[]` | Элемент бүрийн зөвлөмж, `items`-тэй дарааллаараа таарна. |
| `checked` | | Чагтлагдсан бичвэрүүд, `~` тэмдэггүйгээр (зөвхөн унших). |

`height`-д багтахаас олон мөр дараагийн баганад үргэлжилнэ. Тэмдгүүд нь програмын `--marks` (`[X]`, `[■]`...) эсвэл `look` загварын шинж чанарыг дагана.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down, Home, End | Элементүүдийн хооронд шилжинэ |
| Left, Right | Хэд хэдэн багана байвал дараагийн багана |
| Space | Элементийг чагтлах эсвэл чагтыг авах |
| Alt+үсэг, үсэг | Бичвэр нь тухайн үсгээр тэмдэглэгдсэн элементийг чагтлах эсвэл чагтыг авах |

Хулганы заагчийн доорх элемент дээр дарахад түүнийг чагтлана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
