<!-- source: c05477d6bb32 -->
# Button

Một ô có thể nhấn, với chú thích ở giữa và bóng đổ nửa khối: `TButton` của Turbo Vision như DOS Navigator vẽ nó.
`►` và `◄` đánh dấu nút mà Enter sẽ nhấn. Khi được nhấn, nó yêu cầu thực hiện `command` của mình, hoặc phát ra một
cú nhấp.

![Một hộp thoại với nút Browse bên cạnh một trường, phía trên OK và Cancel](../../en/widgets/shots/button.svg)

## Trong markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Một nút cao hai hàng (mặt nút và bóng đổ của nó) và rộng hơn mặt nút một cột. `on_click:` là một trình xử lý một
dòng; khi không có dòng đó, cú nhấp trên một widget con có `id` đến nửa Python dưới dạng `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Trong Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Một nút chạy lệnh thay vì phát ra cú nhấp nhận lệnh đó qua `command=`: một lớp lệnh hoặc một thể hiện, được yêu cầu
thực hiện giống như một phím hay một mục menu yêu cầu.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `text` | `""` | Chú thích, với một đoạn `~A~` đánh dấu chữ cái nhấn nút. |
| `default` | `False` | Enter có nhấn nút này từ bất kỳ đâu trong hộp thoại hay không. Mỗi hộp thoại một nút. |
| `command` | `None` | Lớp lệnh hoặc thể hiện lệnh được yêu cầu khi nhấn; `None` thì phát ra cú nhấp. |
| `flat` | `False` | Vẽ không có bóng đổ, mặt nút lấp đầy hình chữ nhật: một nút nhỏ một hàng bên cạnh một dòng. |
| `down` | `False` | Có vẽ ở trạng thái đang nhấn hay không: khi chuột hoặc Space đang giữ nó. |

## Sự kiện và phím

| Sự kiện | Khi nào |
|---|---|
| `ClickEvent` (`on_click`) | Được nhấn bằng Enter, Space, Alt+chữ cái của nó hoặc một cú nhấp, và nó không có `command` |

| Phím | Tác dụng |
|---|---|
| Enter, Space | Nhấn nút; với Space, cú nhấp xảy ra khi nhả phím |
| Alt+chữ cái | Lấy bàn phím và nhấn, từ bất kỳ đâu trong hộp thoại |
| Left, Up, Right, Down | Chuyển bàn phím sang nút bên cạnh trong hàng |

Cú nhấp xảy ra khi nhả nút chuột trên nó. Chú giải của nút nêu các phím nhấn nó.

## Xem thêm

- [`Button` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md), [Sự kiện, lệnh và phím](../05-events-commands-keys.md)
