<!-- source: 2c764be8188a -->
# TabStrip

Một hàng thẻ, mỗi thẻ một tài liệu, mỗi thẻ có dấu đóng riêng: thứ mà một cửa sổ trình soạn thảo hiển thị phía trên
văn bản. Khác với [TabView](tab-view.md), nó không sở hữu trang nào. Nó giữ các chú thích và báo những gì chuột yêu
cầu dưới dạng sự kiện; cửa sổ chứa nó chuyển, đóng và sắp xếp lại các tài liệu.

![Một cửa sổ có một hàng ba thẻ, thẻ thứ hai được đánh dấu chưa lưu](../../en/widgets/shots/tab-strip.svg)

## Trong markup

`items` là một tuple gồm các `TabItem`, được đặt từ Python; markup đặt vị trí dải thẻ và xử lý các sự kiện của nó.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Trong Python

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `()` | Các thẻ, từ trái sang phải, dưới dạng `TabItem`. Hãy thay cả tuple để thay đổi nó. |
| `current` | `-1` | Chỉ số của thẻ hiện tại; `-1` là không có thẻ nào. |
| `first` | `0` | Thẻ đầu tiên trong tầm nhìn, cho một hàng dài hơn độ rộng của nó. |

Một `TabItem` gồm `caption`, `marked` (chưa lưu: một `☼` trước tên) và `tooltip`.

Các phần: `::tab` (`:selected` trên thẻ hiện tại), `::close`, `::mark`, `::arrow`.

| Phương thức | Tác dụng |
|---|---|
| `reveal(index)` | Cuộn để thẻ *index* nằm trong tầm nhìn |
| `scroll(delta)` | Dịch hàng thẻ đi *delta* thẻ |
| `tab_at(x)` | Thẻ dưới cột *x* |

## Sự kiện

| Sự kiện | Khi nào | Trình xử lý |
|---|---|---|
| `TabSelected(index)` | Một thẻ được nhấn | `on_tab_selected` |
| `TabClosing(index)` | Dấu `×` của nó được nhấp | `on_tab_closing` |
| `TabMoved(old, new)` | Một thẻ đang giữ được kéo qua nửa thẻ bên cạnh | `on_tab_moved` |

Nhấp chuột phải mở một menu gồm *Đóng*, *Đóng tất cả* và *Đóng các thẻ khác*, các mục này yêu cầu các lệnh `CloseTab`,
`CloseAllTabs` và `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) từ dải thẻ đi ra ngoài: cửa sổ xử lý chúng.
Con lăn chuột và các mũi tên cuộn một hàng dài hơn độ rộng.

## Xem thêm

- [`TabStrip` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Sự kiện, lệnh và phím](../05-events-commands-keys.md)
