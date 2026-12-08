<!-- source: a4f4642c6a46 -->
# `.nml` 語言

一份 `.nml` 文件宣告一個控制項類別：它的屬性、它的子控制項及其擺放方式，以及對事件的單行反應。建置會把它轉成 Python（見 [元件](08-components.md)）。語法以縮排為基礎，和 Kivy 一樣；模型則來自 QML：一棵控制項樹，其屬性值是會持續保持最新的運算式。

## 一份完整的文件

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

由上而下依序是：Python 匯入、一個 `#:` 文件註解、指名類別及其基底的根區塊、一個宣告的屬性、三行設定基底所宣告屬性的程式碼，然後是三個子控制項，各自是一個區塊。

## 詞法規則

- 區塊以縮排構成，使用空格。Tab 字元是錯誤。
- 以 `:` 結尾、後面沒有其他內容的行會開啟一個區塊。
- 邏輯行只在括號尚未閉合時才會延續，與 Python 相同。
- `#` 只有在後面接著空格、行尾或 `:` 時才開始註解，所以 `style:` 區塊中的 `#1e1e2e` 是一個顏色。
- 緊接在宣告、屬性行或子控制項上方的 `#:` 行是它的說明文件。產生器會把它們複製到所寫出的 Python 中。

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## 匯入和根區塊

文件用普通的 Python `from ... import ...` 行指名它使用的型別，這些行會原樣複製到產生的模組中。`import *` 和 `from __future__` 會被拒絕。

根區塊的開頭指名類別。`Name(Base):` 衍生自一個匯入的類別；單獨的 `Name:` 衍生自 [`Widget`](../../reference/navkit/widget.md#widget)。

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- 根區塊不接受 `id`：在每個運算式中它都是 `root`。
- 寫單獨的 `Banner:`，絕不寫 `Banner(Widget):`；指名的基底必須經過匯入。
- 子控制項的型別必須能不帶引數建構：子區塊會編譯成 `Type(parent=self)`。

## 子控制項和 id

區塊內以大寫字母開頭的標頭是子控制項。`id` 讓它成為根的特性，文件中的每個運算式和 Python 那一半都能存取它。

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id 在文件中必須唯一，且不得遮蔽根的屬性（`name` 是 `Widget.name`，所以會被拒絕）。
- 在 Python 中，這個子控制項是 `prompt.query`。

## 屬性行

`name: expression` 設定一個屬性。讀取了任何反應式內容的運算式會成為**繫結**：只要它讀取的內容改變，就會重新求值。

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

運算式中的名稱依下列順序解析：

| 名稱 | 意義 |
|---|---|
| `self` | 該行所在的控制項 |
| `parent` | 該控制項的父項 |
| `root` | 文件所宣告的元件 |
| 控制項本身的屬性（`width`、`text`） | 該屬性 |
| 一個 `id` | 根的那個子控制項 |
| 其他任何名稱 | 全域名稱：內建名稱或匯入 |

單獨的名稱優先指控制項自己的屬性：在 `Label` 底下，即使存在 `id: text`，`text` 仍是標籤的標題文字。要存取那個子控制項，請寫 `root.text`。

沒有讀取任何反應式內容的行是普通的賦值（`width: 11`）。讀取匯入的模組或物件的行（`SETTINGS.interface.clock`）會被繫結，因為那可能改變。

## 只設定一次：`name = expression`

用 `=` 代替 `:` 時，運算式只在建置控制項時求值一次，並把結果賦值給屬性。用於控制項本身之後會改變的屬性（面板的路徑、視窗的矩形），繫結會禁止這種改變。

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

對作用中的繫結賦值會引發例外，所以凡是會巡覽（navigate）某個屬性的東西，都不得繫結該屬性。

## 宣告

五種指示行在根的類別上宣告東西。它們都是根區塊中的行。

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` 的值是運算式；型別由預設值推斷。
- `style_property` 的值是樣式表的值，而不是 Python：`auto | none`、`0`、`true`。
- `alias` 的目標是 `id.attribute`，只有一層。透過別名賦值的繫結，會以設定別名的控制項為對象求值。
- `class` 必須指名基底已有的特性，其值只能使用匯入的名稱。
- `event Submitted` 為類別加上一個 `emits` 項目和一個處理常式名稱 `on_submitted`。由 Python 那一半發出的事件改在 Python 中宣告，絕不兩邊都宣告。

## 處理常式

控制項上的 `on_<event>: statement` 是單行處理常式。它唯一的參數是 `event`；它一律會消耗該事件。允許使用 `await`。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- 一行只能處理控制項類別所發出的事件（`Button` 發出 `ClickEvent`，所以是 `on_click`）。
- 超過一個陳述式的內容都是 Python 那一半中的方法，由該行呼叫。
- 要從處理常式開啟對話方塊，把它交給 `spawn`：`on_click: root.spawn(root.edit_link())`。絕不在處理常式中 await 對話方塊。

每個帶有 `id` 的子控制項，也會為其類別發出的每個事件得到一個 `on_<id>_<event>` 方法。產生的方法什麼也不做；請在 Python 那一半中覆寫它：

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

在該子控制項上明確寫出的 `on_click:` 行會取代 `on_browse_click` 這條路徑。

## 內嵌子控制項形式

子控制項的標頭可以用關鍵字引數的形式帶上它的屬性。每一個都會變成它所代表的屬性行，所以結果和區塊形式相同。後面仍可接著主體。

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

標頭上不允許：`id=`、`on_*=`，以及各種區塊（`style`、`keys`、`anchors`、`when`）。根區塊沒有內嵌形式。

## `style:`

任何控制項上的 `style:` 區塊，都是只套用於該控制項的一組樣式表宣告。它在建置時檢查；`$variables` 在程式執行時解析。見 [樣式表](06-stylesheets.md)。

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

只用於根區塊：元件的按鍵表，從按鍵規格對應到命令。

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` 是組合鍵序列（chord）：依序按下兩個按鍵。見 [事件、命令與按鍵](05-events-commands-keys.md)。

## `commands:`

只用於根區塊：這個元件處理的命令，每個一個陳述式。命令底下的 `enabled:` 和 `checked:` 行說明它何時可以執行，以及選單是否為它打勾。

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

每一行都會編譯成命令所送達的方法（`on_zoom_window`、`on_clear`）。需要多個陳述式、或必須拒絕該命令的處理常式，留在 Python 中。

## `anchors:`

控制項所在的位置，以邊緣來表示。建置會把它們轉成 `x`/`y`/`width`/`height` 繫結。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| 鍵 | 意義 |
|---|---|
| `left`、`top` | 與父項起始邊的內距 |
| `right`、`bottom` | 與父項結束邊的內距；單獨使用時，控制項保持自己的大小 |
| `after: id + gap`、`below: id + gap` | 超出某個同層控制項結束邊的距離 |
| `before: id + gap`、`above: id + gap` | 距離某個同層控制項起始邊之前的距離 |
| 同一軸上的起始邊和結束邊 | 在兩者之間延展 |
| `fill: N` | 四個內距全部設定 |
| `center: horizontal`、`vertical`、`both` | 在父項中置中 |

已錨定的一側不能再寫成屬性行。版面配置的子控制項由版面配置擺放，不接受錨點。

## `when` 區塊

`when CONDITION:` 包含屬性行（以及最多一個 `anchors:` 區塊），在條件成立期間取代控制項自己的對應行。它取代的每一行也都必須寫在區塊之外。

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

有多個 `when` 區塊時：第一個條件成立的區塊優先。

## 保留名稱

- `self`、`root`、`parent` 和 `event` 在每個運算式中都有特定意義；任何 id、屬性或匯入都不能使用它們。
- `when` 是關鍵字；任何屬性或 id 都不能取這個名稱。
- 產生器為自己寫的一切都以 `_` 開頭，所以其他名稱都可以自由使用。

## 標題文字會被翻譯

傳給 `text`、`title`、`label_text`、`items` 或 `prompt` 的字串常值會自動翻譯，並隨語言切換而更新。其他屬性的字串（`key:`、`history_id:`）是名稱，保持原樣。見 [翻譯與從右到左的文字](13-i18n.md)。
