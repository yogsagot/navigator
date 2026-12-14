<!-- source: 0c7682ce2495 -->
# OptionStrip

Một hàng các tùy chọn của cửa sổ, mỗi tùy chọn là một nhãn ngắn trong ngoặc vuông, sáng lên khi đang bật và được bật
tắt bằng một cú nhấp, như các tùy chọn của trình soạn thảo và trình xem trên khung dưới của chúng: `═[↩]═[¶]═`. Mỗi
mục là một lệnh: mục có sáng hay không là câu trả lời `checks` của lệnh, có bị làm mờ hay không là `enables` của
nó, nên dải tùy chọn và các menu không bao giờ có thể mâu thuẫn nhau.

![Một cửa sổ có dải tùy chọn trên khung dưới, Wrap sáng còn Hidden thì không](../../en/widgets/shots/option-strip.svg)

## Trong markup

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Các mục là những `OptionItem`, có nhãn là các hàm gọi được (callable), nên chúng được đưa từ nửa viết tay, sau hàm
khởi tạo: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Trong Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

Dải chỉ vẽ các mục của nó, không vẽ gì giữa chúng, nên trên một khung thì đường kẻ của chính khung lộ ra. Nó lấy màu
của thứ chứa nó; bảng định kiểu của thư viện không có quy tắc nào phân biệt mục đang sáng với phần còn lại, nên hãy
cho nó một quy tắc ở nơi nó nằm:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (phím của cửa sổ) và một cú nhấp vào `[Wrap]` chạy cùng một lệnh, và dải sáng lên theo cùng một câu trả lời;
không cần báo gì cho nó.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `()` | Các `OptionItem`, từ trái sang phải. Được thay thế, không bao giờ được sửa tại chỗ. |
| `target` | `None` | Các tùy chọn là của ai: widget mà lệnh của một cú nhấp bắt đầu từ đó, và là nơi `checks` và `enables` trả lời. |
| `room` | `0` | Số cột hiện có; các mục vượt quá sẽ bị bỏ ra, mục cuối trước tiên. |
| `used_width` | tính toán | Độ rộng các mục được hiển thị chiếm, để ràng buộc `width` vào. |

Một `OptionItem(command, label, lit=None, tooltip=None)`:

| Trường | Ý nghĩa |
|---|---|
| `command` | Lệnh mà một cú nhấp chạy, một lớp hoặc một thể hiện. |
| `label` | Một callable cho văn bản giữa hai ngoặc vuông; `""` tạm thời bỏ mục ra. |
| `lit` | Một callable ghi đè `checks` của lệnh: sáng theo một giá trị thay vì theo một công tắc. |
| `tooltip` | Một callable cho biết mục là gì; phím gán cho lệnh của nó được thêm vào sau. |

`option_label(word, (unicode, nerd), glyphs)` chọn một ký hiệu mà bậc glyph của terminal vẽ được, nếu không thì dùng
từ. Phần `::item` nhận các trạng thái `:checked` (bật) và `:disabled` (lệnh của nó không chạy được).

## Xem thêm

- [`OptionStrip` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), dải thường nằm trên khung của nó
- [Sự kiện, lệnh và phím](../05-events-commands-keys.md) về `checks` và `enables`
