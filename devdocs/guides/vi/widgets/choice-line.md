<!-- source: ff1567019586 -->
# ChoiceLine

Một dòng để chọn vào, không bao giờ để gõ vào: văn bản của nó chỉ có thể đến từ một danh sách cố định, do nút `▐↓▌`
bên cạnh thả xuống. Nó trông và nhận tiêu điểm như một [InputLine](input-line.md), nên không thể gõ sai. Phần lớn các
hộp thoại dùng nó qua [ChoiceField](choice-field.md), vốn thêm chú thích và nút.

![Một ChoiceLine chứa "root", cùng nút thả xuống của nó](../../en/widgets/shots/choice-line.svg)

## Trong markup

Danh sách thuộc về nút, một `History` được cho `choices` và liên kết với dòng:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Trong Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` thả danh sách xuống từ mã; `owner.value` là lựa chọn.

## Thuộc tính

`ChoiceLine` không thêm thuộc tính nào vào các thuộc tính của [InputLine](input-line.md): `value` là văn bản, một trong
các `choices` của nút hoặc giá trị được đặt sẵn cho nó. Danh sách là `choices` của `History` được liên kết.

## Phím

| Phím | Tác dụng |
|---|---|
| Mọi phím trừ các phím dưới đây, kể cả Enter | Thả danh sách xuống; một phím in được còn bắt đầu tìm kiếm trong đó, nên `ro` dừng ở `root` |
| Tab, Shift+Tab, Esc, Alt+chữ cái | Để lại cho hộp thoại |
| Up, Down | Để lại cho hộp thoại |

Một lần nhấp cũng thả danh sách xuống; dán bị từ chối. Trong danh sách đã thả, Enter hoặc nhấp đúp chọn mục đó, còn
Esc để nguyên dòng như cũ.

## Xem thêm

- [`ChoiceLine` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
