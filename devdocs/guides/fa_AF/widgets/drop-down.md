<!-- source: ea6e78e6edaf -->
# DropDown

کادری که یک دکمه روی خط یک کادر گفتگو باز می‌کند: قاب‌دار، با سایه، به‌صورت مودال روی کادر گفتگو گذاشته می‌شود و با Esc، با یک انتخاب یا با کلیکی بیرون از آن دوباره بسته می‌شود. این ویجتی نیست که خودتان جایش بدهید، بلکه پایه‌ای است که سه فهرست کشویی کتابخانه در آن شریک‌اند -- [HistoryList](history-list.md) (یک فهرست)، `Calendar` از [DateButton](date-button.md) (یک ماه) و `TimePicker` از [TimeButton](time-button.md) (صفحهٔ یک ساعت) -- و پایهٔ فهرست کشویی خود شما.

![یک فیلد انتخاب که فهرست کاربرانش روی کادر گفتگو باز شده است](../../en/widgets/shots/drop-down.svg)

## در نشانه‌گذاری

یک فهرست کشویی هرگز اعلام نمی‌شود: دکمه‌ای که آن را باز می‌کند اعلام می‌شود. این‌جا `▐↓▌` یک [ChoiceField](choice-field.md) یک `HistoryList` از `choices` خود را باز می‌کند:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## در Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` آن را از کد باز می‌کند، همان‌گونه که یک کلید یا کلیکی روی خط می‌کند.

## یک فهرست کشویی از خودتان

`DropDown` را پس از نمایی که هست به‌صورت میکسین بیاورید، با `pin_rect` در مختصات صفحه جایش بدهید و آن را به `overlay` برنامه بسپارید. `close()` آن را می‌بندد:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `close_on_outside_click` | `True` | این‌که کلیکی بیرون از آن، مانند Esc، آن را می‌بندد یا نه. |
| `shadow` | `True` | سایهٔ یک پنجره را می‌اندازد (یک صفت کلاس). |

از آغاز مودال است: صفحه‌کلید تا بسته شدنش در آن می‌ماند.

## کلیدها

| کلید | کار آن |
|---|---|
| Esc | بستن آن بی آن‌که چیزی انتخاب شود |
| Enter، دوبار کلیک | انتخاب (`choose()` خود نما) |

کلیدهای خود نما نخست می‌آیند: یک `HistoryList` با کلیدهای جهت حرکت می‌کند و هنگام تایپ جست‌وجو می‌کند.

## همچنین ببینید

- [`DropDown` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md)، [ChoiceField](choice-field.md)، [DateButton](date-button.md)، [TimeButton](time-button.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
