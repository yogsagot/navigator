<!-- source: 312ba75240ee -->
# Cluster

Điểm chung của một cột [hộp kiểm](check-boxes.md) và một cột [nút chọn](radio-buttons.md), `TCluster` của Turbo
Vision: một [Control](control.md) tự vẽ các mục của mình, mỗi mục là một chú thích có dấu phía trước, di chuyển giữa
chúng bằng các phím mũi tên và đáp lại chữ cái của mọi mục. Hãy tạo lớp con của nó cho một lựa chọn có quy tắc riêng;
dấu của một mục hiển thị gì và Space làm gì với nó là toàn bộ khác biệt của lớp con.

![Một hộp thoại cho phép chọn hai trong năm loại nhân bánh; khi đã chọn hai, các mục còn lại bị làm mờ](../../en/widgets/shots/cluster.svg)

## Trong markup

Một lớp con viết bằng Python được đặt vào markup giống như các cluster của thư viện, `items` được dịch như của chúng:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Hãy import lớp của riêng bạn vào chỗ đó (`from myapp.picks import Picks`) khi nó đã nằm trong một module riêng.

## Trong Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

Lớp cơ sở lo phần còn lại: các phím mũi tên bỏ qua mục bị làm mờ, cú nhấp hay chữ cái không chọn được mục đó, và các
dấu lấy từ giao diện của ứng dụng (`[X]`, `(•)`, hoặc ô vuông). Một cluster thấp hơn số mục của nó sẽ tràn sang cột
thứ hai.

Bộ chọn (selector) theo kiểu khớp theo tên lớp trên toàn bộ cây kế thừa, nên `Cluster::item:disabled` đã làm mờ các mục
nó không nhận; màu sắc của nó là do nó tự đặt, ở đây bằng màu cluster của hộp thoại:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Hãy tạo lớp con của `CheckBoxes` thay thế, và bạn thừa hưởng cả giao diện của nó.

## Những gì lớp con ghi đè

| Phương thức | Câu trả lời của lớp cơ sở | Điều nó quyết định |
|---|---|---|
| `chosen(index)` | `False` | Mục có đang bật hay không. |
| `toggle(index)` | không làm gì | Space, cú nhấp hoặc chữ cái của mục làm gì. |
| `mark_index(index)` | `1` nếu được chọn, ngược lại `0` | Hiển thị dấu nào trong năm dấu: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Các trạng thái dùng để định kiểu phần `::mark`. |
| `item_enabled(index)` | bit của nó trong `enable_mask` | Mục có thể được chọn hay không. |

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Các chú thích, mỗi cái có thể có một `~chữ cái~`. |
| `value` | `0` | Những gì được chọn; ý nghĩa của nó do lớp con quyết định (mỗi mục một bit, một chỉ số). |
| `sel` | `0` | Mục mà bàn phím đang ở. Di chuyển nó không phải là chọn. |
| `enable_mask` | `-1` | Mỗi mục một bit: bit bị xóa thì mục bị làm mờ. |
| `tooltips` | `[]` | Mỗi mục một cái, song song với `items`; `""` thì dùng `tooltip` của cluster. |
| `look` (style) | `auto` | Các dấu: `auto` theo ứng dụng, hoặc một bộ theo tên. |

Các phần: `::item`, `::mark` và `::shortcut`, với `:selected` (mục của bàn phím khi có tiêu điểm) và `:disabled`.
Phím: Up/Down di chuyển, Left/Right chuyển một cột, Home/End, Space bật/tắt.

## Xem thêm

- [`Cluster` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) và [RadioButtons](radio-buttons.md), hai cluster của thư viện
- [Control](control.md), lớp cơ sở của nó
