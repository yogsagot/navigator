<!-- source: 315cf2589486 -->
# 樣式表

顏色從不寫在程式碼裡。控制項用 `self.style` 或 `self.part_style(...)` 繪製，而 `.nss` 樣式表決定它們是什麼。這個語言的形式就是 CSS：選擇器、大括號、依優先權（specificity）的層疊。

## 一張樣式表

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

宣告是 [`Style`](../../reference/navkit/style.md#style) 的欄位——`fg`、`bg`、`bold`、`dim`、`italic`、`underline`、`reverse`、`strike`——或是控制項宣告的屬性（見下文）。值都是常值：

| 種類 | 寫法 |
|---|---|
| 具名顏色 | `black` ... `light_gray`、`dark_gray` ... `white`（十六個 VGA 名稱） |
| 調色盤索引 | `0` 到 `255` |
| 全彩 | `#0088ff`、`rgb(0, 136, 255)` |
| 終端機自己的顏色 | `default`（用於 `fg` 和 `bg`） |
| 旗標 | `true`、`false` |
| 變數 | `$name` |

未知的屬性、無法讀取的值或未定義的變數都是錯誤，並會指出所在的行。

## 選擇器

| 選擇器 | 符合 |
|---|---|
| `Panel` | 類別或某個基底類別名為 `Panel` 的控制項 |
| `.default` | `classes` 中含有該類別名稱的控制項 |
| `:focused` | 同名特性為真的控制項（`focused`、`focus_within`、`hovered`、`inert`，或您自己的任何反應式特性） |
| `:not(.hidden)` | 複合選擇器的否定 |
| `#clock` | `name` 為 `clock` 的控制項 |
| `Panel::row` | 控制項繪製的*部件*，而不是控制項 |
| `Dialog Button`、`Dialog > Button` | 後代、子項 |

優先權與 CSS 相同：先是名稱，再是類別和狀態，最後是型別。同分時以較晚載入的規則為準。沒有 `!important`。

`#name` 符合的是反應式的 [`Widget.name`](../../reference/navkit/widget.md#widgetname)，而不是標記中的 `id`。規則指名的控制項需要在其標記中寫 `name: "clock"`。

## 層疊

控制項的 [`style`](../../reference/navkit/widget.md#widgetstyle) 是計算值，依下列順序得出：

1. 父項的樣式（每個 `Style` 欄位都會繼承），
2. 符合的規則，
3. 控制項自己的 [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)。

樣式表沒有提到的控制項，看起來就和它的容器一樣。`style` 不能被賦值；要改變單一控制項的樣式，請透過它的內嵌樣式，或為它加上一個類別：

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

只有反應式特性會觸發重新套用樣式：讀取普通特性的 `:state` 只會符合一次，之後不再變化。

## 部件

控制項繪製的、本身不是控制項的東西——清單的列、邊框的標題——就是部件。控制項宣告自己的部件，並在繪製時傳入它們的狀態。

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

- `part_style(part, *, classes=(), **states)` 接收部件的類別和狀態；只有為真的狀態才算數。
- 部件從控制項自己的樣式繼承；控制項自己的狀態或類別可以限定部件：`Panel:active::row`、`EditWindow.modified::title`。
- 使用控制項沒有在 `parts` 中列出的部件名稱，會在第一次繪製時引發例外。
- 每列或每個畫格解析一次部件，不要每個儲存格解析一次。

## 樣式屬性

不是顏色的設定——邊框、一組字元——是宣告在讀取它的控制項上的 [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)。預設值決定型別；`values` 把關鍵字限制在一組詞彙內。這些屬性不會繼承。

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

讀取樣式屬性得到的是層疊的結果；對它賦值會引發例外。樣式表若指名了任何已匯入控制項都沒有宣告的屬性，就會被拒絕，所以**樣式表要在它所設定樣式的控制項匯入之後才剖析**。`Widget.border`（`single`、`double`、...）和 `Widget.caret`（游標的形狀）宣告在每個控制項上。

## 在標記中

元件的 `style:` 區塊就是它的內嵌樣式，使用樣式表本身的值語法，包括變數：

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## 載入樣式表和主題

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) 讀取一張樣式表；[`read(*paths)`](../../reference/navkit/stylesheet.md#read) 和 [`load(pairs)`](../../reference/navkit/stylesheet.md#load) 依序合併多張。所有樣式表的變數會先合併，後面的優先，所以主題就是一張在規則之後載入、只含變數定義的樣式表。

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

控制項可以在 [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) 中帶入自己的樣式表，此後由它而不是應用程式的樣式表來管理該控制項及其子樹。

Navigator 的規則是 `navigator/styles/navigator.nss`（加上 `attributes.nss`）；`navigator/styles/themes/` 中的每個主題定義變數。`navigator/lib/appearance/scheme.py` 中的 `load_scheme(theme)` 會匯入控制項，再依序讀取它們：

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` 在啟動時選擇一個主題，`--list-themes` 列出它們的名稱；使用者在 *選項 > 顏色* 中的調色盤和儲存的主題放在 `navigator.ini` 旁邊。
