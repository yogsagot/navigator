<!-- source: 5cc31465d886 -->
# ChoiceField

Một chú thích, một [ChoiceLine](choice-line.md) và nút `▐↓▌` thả xuống các lựa chọn của nó, trên một hàng: một
[Field](field.md) mà giá trị chỉ có thể là một trong một danh sách cố định. Chỉ là markup, một `HorizontalLayout`
gồm ba widget.

![Hai trường lựa chọn trong một hộp thoại, chủ sở hữu "root" và nhóm "staff"](../../en/widgets/shots/choice-field.svg)

## Trong markup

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

## Trong Python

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

`value` và `choices` là bí danh (alias) của các thuộc tính của dòng và của nút, nên nơi gọi không bao giờ phải với
vào bên trong: `dialog.owner.value`. Một bí danh chỉ đến được đích của nó khi trường đã dựng xong các widget con,
nên hãy đặt chúng sau khi khởi tạo, không phải như đối số từ khóa của hàm khởi tạo.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `label_text` | `""` | Chú thích, với một chữ cái `~A~` đưa tiêu điểm vào dòng. |
| `label_width` | `12` | Số cột chú thích chiếm trước dòng. |
| `value` | `""` | Văn bản trong dòng: một trong `choices`, hoặc giá trị được gán ban đầu. |
| `choices` | `[]` | Những gì nút thả xuống. |
| `key` | `""` | Thứ nó chỉnh sửa, theo tên, cho một trang gán giá trị ban đầu và thu thập các trường của nó. |

Nó cao một hàng; đừng viết `height: 1` dưới nó. Các widget con là `caption`, `entry` và `history`.

## Phím

Như của [ChoiceLine](choice-line.md): mọi phím trừ Tab, Shift+Tab, Esc, Up, Down và Alt+chữ cái đều thả danh sách
xuống, và một phím in được thì tìm trong đó. Alt cùng chữ cái của chú thích đưa bàn phím vào dòng.

## Xem thêm

- [`ChoiceField` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
