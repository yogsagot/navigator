<!-- source: 4c2eabd8dc21 -->
# Toast

Một lời thoáng qua: một hộp nhỏ có khung nói rằng có điều gì đó đã xảy ra, một lần sao chép chạy nền đã xong, rồi tự
biến mất sau vài giây hoặc khi được nhấp. Nó không bao giờ nhận bàn phím và không chờ câu trả lời nào; để làm điều đó,
hãy dùng một [Dialog](dialog.md).

![Một thông báo toast có tiêu đề Copy nói 12 files copied, ở góc dưới bên phải màn hình](../../en/widgets/shots/toast.svg)

## Trong markup

Một toast được tạo ra khi có điều gì đó xảy ra, nên nó được hiện lên từ một trình xử lý thay vì được khai báo. Dù vậy
một cửa sổ vẫn có thể cho nó một chỗ riêng:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` giữ một toast được khai báo mãi mãi. Một toast tự biến mất sẽ bị gỡ khỏi cây, và markup sẽ không còn gì
để hiển thị lần sau.

## Trong Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Thêm nó vào widget mà nó hiển thị bên trên, thường là gốc: `app.root.add(toast)`. Chiều cao và chiều rộng của nó được
ràng buộc, không được gán, nếu không bố cục của gốc sẽ làm nó to bằng màn hình; hãy ràng buộc cả `x` và `y` để giữ nó
ở một góc qua các lần đổi kích thước. Nó đếm `seconds` từ lúc được gắn (mount), và tự gỡ mình khi hết thời gian hoặc
khi được nhấp; hãy cho `gone` một callable để được báo về điều đó, nhằm dồn lại một chồng toast:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` gỡ một toast ngay lập tức.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `text` | `""` | Điều nó nói, trên một dòng. |
| `title` | `""` | Trên cạnh trên, như tiêu đề của một cửa sổ. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Nó hiển thị bao lâu; `0.0` hoặc nhỏ hơn là cho đến khi được nhấp. Một số thực: `seconds=0` bị từ chối. |
| `natural_width` | được tính toán | Độ rộng nó muốn có: văn bản với một dấu cách và khung ở mỗi bên, hoặc chỗ cho tiêu đề. |
| `gone` | `None` | Được gọi với toast khi nó đã biến mất. |

Chiều cao của nó là 3 hàng. Nhấp chuột trái lên nó sẽ đóng nó. Màu của nó là của quy tắc `Toast` trong bảng định kiểu,
trong các chủ đề của Navigator là màu của chú giải.

## Xem thêm

- [`Toast` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), hộp còn lại tự đến rồi tự đi
- [Dialog](dialog.md) cho một thông báo chờ câu trả lời
