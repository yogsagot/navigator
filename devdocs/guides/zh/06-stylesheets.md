<!-- source: 315cf2589486 -->
# 样式表

颜色从不写在代码里。控件（widget）用 `self.style` 或 `self.part_style(...)` 绘制，由 `.nss` 样式表说明它们是什么。这门语言的形态就是 CSS：选择器、花括号、按优先级层叠。

## 一张样式表

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

声明是 [`Style`](../../reference/navkit/style.md#style) 的字段——`fg`、`bg`、`bold`、`dim`、`italic`、`underline`、`reverse`、`strike`——或者是控件声明的属性（见下文）。值都是字面量：

| 种类 | 写法 |
|---|---|
| 命名颜色 | `black` ... `light_gray`、`dark_gray` ... `white`（十六个 VGA 颜色名） |
| 调色板索引 | `0` 到 `255` |
| 真彩色 | `#0088ff`、`rgb(0, 136, 255)` |
| 终端自己的颜色 | `default`（用于 `fg` 和 `bg`） |
| 标志 | `true`、`false` |
| 变量 | `$name` |

未知的属性、无法读取的值或未定义的变量都是错误，并会指出所在行。

## 选择器

| 选择器 | 匹配 |
|---|---|
| `Panel` | 类名或某个基类名为 `Panel` 的控件 |
| `.default` | `classes` 中含有该类的控件 |
| `:focused` | 同名特性为真的控件（`focused`、`focus_within`、`hovered`、`inert`，或你自己的任何响应式特性） |
| `:not(.hidden)` | 对一个复合选择器取反 |
| `#clock` | `name` 为 `clock` 的控件 |
| `Panel::row` | 控件绘制的一个*部件*，而不是控件 |
| `Dialog Button`、`Dialog > Button` | 后代、子元素 |

优先级（specificity）与 CSS 相同：先是名称，然后是类和状态，最后是类型。优先级相同时，后加载的规则胜出。没有 `!important`。

`#name` 匹配的是响应式的 [`Widget.name`](../../reference/navkit/widget.md#widgetname)，而不是标记中的 `id`。规则所指名的控件需要在其标记中写 `name: "clock"`。

## 层叠

控件的 [`style`](../../reference/navkit/widget.md#widgetstyle) 是计算值，按以下顺序得出：

1. 父控件的样式（每个 `Style` 字段都会继承），
2. 匹配的规则，
3. 控件自己的 [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)。

样式表没有提到的控件看起来和它的容器一样。`style` 不能赋值；要单独改变一个控件的样式，可以通过它的内联样式，或者给它加上一个类：

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

只有响应式特性才会引起重新应用样式：读取普通特性的 `:state` 只匹配一次，之后再也不会变。

## 部件

控件绘制的、本身不是独立控件的东西——列表的行、边框的标题——就是部件。控件声明它的部件，并在绘制时传入它们的状态。

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` 接受部件的类和状态；只有为真的状态才算数。
- 部件从控件自己的样式继承；控件自己的状态或类可以缩小部件的范围：`Panel:active::row`、`EditWindow.modified::title`。
- 控件未在 `parts` 中列出的部件名会在第一次绘制时抛出异常。
- 每行或每帧解析一次部件，而不是每个单元格解析一次。

## 样式属性

不是颜色的设置——边框、一组字符——是在读取它的控件上声明的 [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)。默认值决定类型；`values` 把关键字限制在一个词汇表内。这些属性不会继承。

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

读取样式属性得到的是层叠的结果；给它赋值会抛出异常。样式表若指名一个没有任何已导入控件声明的属性，就会被拒绝，所以**样式表要在它所装饰的控件导入之后再解析**。`Widget.border`（`single`、`double`……）和 `Widget.caret`（光标的形状）在每个控件上都有声明。

## 在标记中

组件的 `style:` 块就是它的内联样式，使用样式表自己的值语法，包括变量：

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## 加载样式表和主题

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) 读取一张样式表；[`read(*paths)`](../../reference/navkit/stylesheet.md#read) 和 [`load(pairs)`](../../reference/navkit/stylesheet.md#load) 按顺序合并多张。所有样式表中的变量先合并，后面的优先，因此主题就是一张在规则之后加载的变量定义表。

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

控件可以在 [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) 中带上自己的样式表，此后由它而不是应用程序的样式表来管理该控件及其子树。

Navigator 的规则在 `navigator/styles/navigator.nss`（以及 `attributes.nss`）中；`navigator/styles/themes/` 中的每个主题定义这些变量。`navigator/lib/appearance/scheme.py` 中的 `load_scheme(theme)` 导入控件，并按顺序读取它们：

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` 在启动时选择一个主题，`--list-themes` 列出它们的名称；用户在 *选项 > 颜色* 中的调色板和存储的主题位于 `navigator.ini` 旁边。
