<!-- source: 42c4982f6bf9 -->
# Field

Бичвэр ба түүний нэрлэсэн мөр зэрэгцээ, өмнө бичсэн мөрүүдийг унжуулдаг `▐↓▌` товч сонголтоор: [Label](label.md), [InputLine](input-line.md) ба [History](history-list.md) товч нэг эгнээнд. Ихэнх харилцах цонх нэг мөр текстийг ингэж асуудаг.

![Харилцах цонх доторх хоёр талбар, эхнийх нь түүхийн товчтой](../../en/widgets/shots/field.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Талбар нэг мөр өндөртэй; `height: 1` гэж бүү бичээрэй. Нэг `history_id`-тай талбаруудад бичсэн мөрүүдийг тэд бүгд санал болгоно; OK мөрийг бүртгэнэ, Cancel бүртгэхгүй.

## Python-д

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` нь доторх мөрд (`field.entry.value`) хоёр чиглэлд хүрдэг; түүнийг `accept()`-ээс уншина.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `value` | `""` | Мөр доторх текст (`entry.value`-ийн өөр нэр). |
| `label_text` | `""` | Нэг `~A~` хэсэгтэй бичвэр. |
| `label_width` | `12` | Мөр эхлэхээс өмнө бичвэрийн эзлэх баганууд. |
| `history_id` | `""` | Мөрийн санах түүх; нэр өгвөл гурван багана эзэлдэг `▐↓▌` товч харагдана. |
| `choices` | `[]` | Товчны түүхийн оронд унжуулах тогтмол жагсаалт. |
| `key` | `""` | Талбарын засдаг зүйл, нэрээр нь; талбаруудаа анхны утгаар дүүргэж, цуглуулдаг хуудсанд зориулсан. |

Түүний хэсгүүд id-тай: `caption` (`Label`), `entry` (`InputLine`) ба `history` (товч).

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Alt+үсэг | Гарыг мөрөнд шилжүүлнэ; үсэг нь бичвэрийн тэмдэглэсэн үсэг |
| Down | Түүх эсвэл сонголтуудыг унжуулна |

Бусад бүх товч [InputLine](input-line.md)-ийнх.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
