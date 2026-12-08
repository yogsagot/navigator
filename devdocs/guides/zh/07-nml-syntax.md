<!-- source: a4f4642c6a46 -->
# `.nml` 语言

一个 `.nml` 文档声明一个控件（widget）类：它的属性、它的子控件及其位置，以及对事件的单行响应。构建会把它变成 Python（参见[组件](08-components.md)）。语法基于缩进，与 Kivy 的相似；模型则是 QML 的：一棵控件树，其属性值是始终保持最新的表达式。

## 一个完整的文档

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

从上到下依次是：Python 导入、一条 `#:` 文档注释、给出类名及其基类的根块、一个声明的属性、三行设置基类所声明属性的语句，然后是三个子控件，各自成块。

## 词法规则

- 块由缩进构成，使用空格。制表符是错误。
- 以 `:` 结尾且后面没有任何内容的行开启一个块。
- 与 Python 一样，只有在括号未闭合时，逻辑行才会延续。
- `#` 只有在其后跟着空格、行尾或 `:` 时才开始注释，所以 `style:` 块中的 `#1e1e2e` 是一种颜色。
- 紧挨在声明、属性行或子控件上方的 `#:` 行是它的文档。生成器会把它们复制到所写的 Python 代码中。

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

## 导入和根块

文档用普通的 Python `from ... import ...` 行来指明它的类型，这些行会原样复制到生成的模块中。`import *` 和 `from __future__` 会被拒绝。

根块的头部给出类名。`Name(Base):` 从一个导入的类派生；单独的 `Name:` 从 [`Widget`](../../reference/navkit/widget.md#widget) 派生。

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- 根块不接受 `id`：在每个表达式中它都是 `root`。
- 写单独的 `Banner:`，绝不要写 `Banner(Widget):`；具名的基类必须导入。
- 子控件的类型必须能不带参数构造：子控件块会编译成 `Type(parent=self)`。

## 子控件和 id

块内以大写字母开头的头部是一个子控件。`id` 使它成为根的特性，文档中的每个表达式和 Python 那一半都能访问它。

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

- id 在文档中是唯一的，并且不得遮蔽根的属性（`name` 是 `Widget.name`，所以会被拒绝）。
- 在 Python 中这个子控件是 `prompt.query`。

## 属性行

`name: expression` 设置一个属性。读取了任何响应式内容的表达式会成为**绑定**：只要它读取的内容发生变化，就会重新求值。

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

表达式中的名称按以下顺序解析：

| 名称 | 含义 |
|---|---|
| `self` | 该行所在的控件 |
| `parent` | 该控件的父控件 |
| `root` | 文档声明的组件 |
| 控件自身的属性（`width`、`text`） | 该属性 |
| 一个 `id` | 根的那个子控件 |
| 其他任何名称 | 全局名称：内置名称或导入的名称 |

单独的名称首先指控件自己的属性：在 `Label` 下，即使存在 `id: text`，`text` 也是标签的标题。要访问那个子控件，写 `root.text`。

不读取任何响应式内容的行是普通赋值（`width: 11`）。读取导入的模块或对象的行（`SETTINGS.interface.clock`）会被绑定，因为它可能变化。

## 只设置一次：`name = expression`

用 `=` 代替 `:` 时，表达式只在构建控件时求值一次，并把结果赋给属性。适用于控件自己以后会改变的属性（面板的路径、窗口的矩形），绑定会禁止这种改变。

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

在活动的绑定上赋值会抛出异常，所以控件在导航时自己改变的属性绝不能绑定。

## 声明

五种指令行在根的类上声明内容。它们都是根块中的行。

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

- `property` 的值是表达式；类型从默认值推断。
- `style_property` 的值是样式表的值，不是 Python：`auto | none`、`0`、`true`。
- `alias` 的目标是 `id.attribute`，只有一层。通过别名赋予的绑定，以设置别名的控件为上下文求值。
- `class` 必须指名基类已有的特性，它的值只能使用导入的名称。
- `event Submitted` 给类添加一个 `emits` 条目和一个处理函数名 `on_submitted`。Python 那一半发出的事件则在 Python 中声明，绝不在两处都声明。

## 处理函数

控件上的 `on_<event>: statement` 是单行处理函数。它唯一的参数是 `event`；它总是会消费掉事件。允许使用 `await`。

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

- 一行只能处理该控件的类所发出的事件（`Button` 发出 `ClickEvent`，所以是 `on_click`）。
- 超过一条语句的内容放到 Python 那一半的方法中，由这一行来调用。
- 要从处理函数中启动对话框，把它交给 `spawn`：`on_click: root.spawn(root.edit_link())`。绝不要在处理函数中等待对话框。

每个带有 `id` 的子控件还会为其类发出的每个事件得到一个 `on_<id>_<event>` 方法。生成的方法什么也不做；在 Python 那一半中重写它：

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

该子控件上显式的 `on_click:` 行会取代 `on_browse_click` 这条路径。

## 内联子控件形式

子控件的头部可以把它的属性写成关键字参数。每个参数都相当于它所代表的属性行，所以结果与块形式相同。后面仍然可以跟一个块体。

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

头部不允许写：`id=`、`on_*=`，以及各种块（`style`、`keys`、`anchors`、`when`）。根块没有内联形式。

## `style:`

任何控件上的 `style:` 块都是只作用于该控件的一组样式表声明。它在构建时检查；`$variables` 在程序运行时解析。参见[样式表](06-stylesheets.md)。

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

仅用于根：组件的按键表，从按键描述到命令。

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` 是组合序列（chord）：依次按下的两个键。参见[事件、命令和按键](05-events-commands-keys.md)。

## `commands:`

仅用于根：该组件处理的命令，每个一条语句。命令下面的 `enabled:` 和 `checked:` 行说明它何时可以执行，以及菜单是否给它打勾。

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

每一行都编译成命令被投递到的方法（`on_zoom_window`、`on_clear`）。需要多条语句或必须拒绝命令的处理函数留在 Python 中。

## `anchors:`

控件所在的位置，用边来表述。构建会把它们变成 `x`/`y`/`width`/`height` 绑定。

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

| 键 | 含义 |
|---|---|
| `left`、`top` | 距父控件起始边的内缩距离 |
| `right`、`bottom` | 距父控件结束边的内缩距离；单独使用时，控件保持自己的大小 |
| `after: id + gap`、`below: id + gap` | 超出某个兄弟控件结束边这么远 |
| `before: id + gap`、`above: id + gap` | 距某个兄弟控件起始边还差这么远 |
| 同一轴上的一个起始和一个结束 | 在两者之间拉伸 |
| `fill: N` | 四个内缩距离全部 |
| `center: horizontal`、`vertical`、`both` | 在父控件中居中 |

锚定的一边不能再写成属性行。布局的子控件由布局放置，不接受锚点。

## `when` 块

`when CONDITION:` 包含若干属性行（以及最多一个 `anchors:` 块），在条件成立期间取代控件自己的对应行。它取代的每一行也必须写在它的外面。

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

有多个 `when` 块时：第一个条件成立的块胜出。

## 保留名称

- `self`、`root`、`parent` 和 `event` 在每个表达式中都有特定含义；任何 id、属性或导入都不能使用这些名称。
- `when` 是关键字；任何属性或 id 都不能叫这个名字。
- 生成器为自己写的所有内容都以 `_` 开头，所以其他任何名称都可以自由使用。

## 标题会被翻译

传给 `text`、`title`、`label_text`、`items` 或 `prompt` 的字符串字面量会被自动翻译，并随语言切换而更新。其他属性的字符串（`key:`、`history_id:`）是名称，保持原样。参见[翻译与从右到左的文本](13-i18n.md)。
