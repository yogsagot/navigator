<!-- source: 6b5688c2e2ed -->
# 對話方塊與控制項

對話方塊是一個 [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)：一個有框線、置中顯示的強制回應方塊，帶有一列按鈕，並給出一個答覆。本頁建立一個對話方塊、執行它，並讀取它的答覆。

## 用標記撰寫對話方塊

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` 決定方塊的大小；基底類別負責把它置中。
- 沒有 `buttons:` 這一行時，對話方塊會在底部顯示 *確定* 和 *取消*。
- Tab 依樹狀結構中的順序走過各個控制項，對話方塊自己的按鈕排在最後。Alt+字母會跳到標題中用 `~` 標出該字母的控制項。

## 控制項

| 控制項 | 內容 |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`，設定 `wrap: True` 時自動換行；永遠不會取得焦點 |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | 一個標題，其中的 `~X~` 字母會把焦點交給它的 `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | 一行文字，`value`；`password: True` 時顯示為 `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 排成一列的 `Label`、`InputLine` 和選用的歷程記錄按鈕；`value`、`label_text`、`label_width`、`history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`；`value` 是一個位元集合，第 *i* 個位元對應第 *i* 個項目 |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`；`value` 是所選項目的索引 |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`、`default`、`command`；發出 `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` 和一個 `cursor` |

單列控制項（`Label`、`InputLine`、`Field`、`StaticText`）預設高度為一列；不要在它們底下寫 `height: 1`。

### 歷程記錄

`Field` 上的 `history_id` 會加上一個 `▐↓▌` 按鈕，它會下拉列出先前在同一 id 的欄位中輸入過的各行。*確定* 會記錄這一行，*取消* 則不會。id 是一般字串，在各個對話方塊之間共用：

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

要用固定清單取代歷程記錄：從 Python 設定欄位的 `choices`（`self.target.choices = ["/", "/tmp"]`）。

## 按鈕

`buttons:` 選擇對話方塊顯示哪一列按鈕：

| `buttons` | 按鈕列 | 答覆 |
|---|---|---|
| `"ok"` | 確定 | `accept()` |
| `"ok-cancel"`（預設） | 確定、取消 | `accept()`、`None` |
| `"ok-cancel-help"` | 確定、取消、說明 | 同上 |
| `"yes-no"` | 是、否 | `True`、`False`；Esc 為 `None` |
| `"yes-no-cancel"` | 是、否、取消 | `True`、`False`、`None` |
| `"none"` | 無 | 由對話方塊自己的按鈕決定 |

其他按鈕：寫上 `buttons: "none"`，把自己的按鈕放進一個 [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)，並在 `buttons_row` 中列出它們，讓它們排在 Tab 順序的最後。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` 的按鈕，是不論焦點在哪裡，Enter 都會按下的那一個。
- `command:` 讓按鈕像它的按鍵那樣請求一個命令，而不是發出點選事件。
- `prompt` 是按鈕上方的訊息；只有在它不是空的時候才會顯示。

## 執行對話方塊

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) 會顯示對話方塊，並在它關閉時傳回它的答覆。**處理常式啟動它之後就傳回；絕不 await 它**，因為處理常式佔住了本該繪製對話方塊的迴圈。如果你這樣做，`execute()` 會引發例外。

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

訊息方塊不需要自己的標記文件：

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## 用 Python 建立、以無畫面方式執行的對話方塊

完全不用標記也一樣可行。對話方塊的子控制項會保持所給定的幾何位置：

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## 驗證

在 *確定* 關閉對話方塊之前，會先詢問 [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid)。傳回 False 會讓對話方塊保持開啟，並保留使用者輸入的內容；原因要由你自己說明。

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

在關閉之前先詢問（Esc、關閉圖示、在外面點一下）由 [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) 和 [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) 負責，與視窗所用的是同一對方法（請參閱[視窗與選單](10-windows-and-menus.md#關閉前先詢問)）。

在 Python 中，[`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) 會以該答覆關閉對話方塊。

## 四條規則

- **處理常式啟動對話方塊，而不等待它。** 先 `self.spawn(self.work())`，再在 `work` 裡 `await dialog.execute()`。
- **對話方塊的幾何位置是繫結的。** 設定 `modal_width`/`modal_height`，絕不設定 `width`/`height`：字面上的尺寸會在對話方塊顯示時被改寫成全螢幕，而對基底類別的繫結賦值會引發例外。
- **衍生對話方塊的控制項，在樹狀結構中位於基底類別的按鈕之後。** `Dialog` 會把自己的按鈕移到 Tab 順序的末尾；有自己按鈕的對話方塊要在 `buttons_row` 中列出它們。
- **副作用 (effect) 放在 `mounted()` 中，而不是 `__init__`**，因為對話方塊關閉時會被移除，而這會清除它們。

## 版面配置

版面配置負責放置它的子控制項；子控制項不帶 `x`/`y`/`anchors`。每個子控制項用樣式提示要求空間：`basis`（儲存格數）、`grow`（分得剩餘空間的比例，預設為 1）。

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`、`VerticalLayout`、`GridLayout`、`DockLayout` 和 `StackLayout` 位於 `navml/widgets/layout/`。
