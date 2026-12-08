<!-- source: 315cf2589486 -->
# スタイルシート

色をコードに書くことはありません。ウィジェットは `self.style` や `self.part_style(...)` で描画し、それが何であるかは `.nss` スタイルシートが決めます。言語の形は CSS と同じで、セレクタ、波括弧、詳細度によるカスケードがあります。

## シート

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

宣言は [`Style`](../../reference/navkit/style.md#style) のフィールド (`fg`、`bg`、`bold`、`dim`、`italic`、`underline`、`reverse`、`strike`) か、ウィジェットが宣言するプロパティ (後述) です。値はリテラルです。

| 種類 | 書き方 |
|---|---|
| 名前付きの色 | `black` ... `light_gray`、`dark_gray` ... `white` (VGA の 16 色の名前) |
| パレット番号 | `0` から `255` |
| トゥルーカラー | `#0088ff`、`rgb(0, 136, 255)` |
| 端末自身の色 | `default` (`fg` と `bg` で) |
| フラグ | `true`、`false` |
| 変数 | `$name` |

未知のプロパティ、読み取れない値、未定義の変数は、その行を示すエラーになります。

## セレクタ

| セレクタ | 一致するもの |
|---|---|
| `Panel` | クラスまたは基底クラスの名前が `Panel` であるウィジェット |
| `.default` | `classes` にそのクラスを持つウィジェット |
| `:focused` | その名前の属性が真であるウィジェット (`focused`、`focus_within`、`hovered`、`inert`、または独自のリアクティブな属性) |
| `:not(.hidden)` | 複合セレクタの否定 |
| `#clock` | `name` が `clock` であるウィジェット |
| `Panel::row` | ウィジェットではなく、ウィジェットが描画する*パーツ* |
| `Dialog Button`、`Dialog > Button` | 子孫、子 |

詳細度は CSS と同じで、名前、次にクラスと状態、次に型の順です。同点の場合は後から読み込んだルールが勝ちます。`!important` はありません。

`#name` が一致するのはリアクティブな [`Widget.name`](../../reference/navkit/widget.md#widgetname) で、マークアップの `id` ではありません。ルールが名前で指すウィジェットには、マークアップに `name: "clock"` が必要です。

## カスケード

ウィジェットの [`style`](../../reference/navkit/widget.md#widgetstyle) は算出値 (computed) で、次の順に求められます。

1. 親のスタイル (`Style` のフィールドはすべて継承されます)
2. 一致するルール
3. ウィジェット自身の [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)

シートが何も言っていないウィジェットは、そのコンテナと同じ見た目になります。`style` には代入できません。1 つのウィジェットだけスタイルを変えるには、インラインスタイルを使うか、クラスを付けます。

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

スタイルを変えるのはリアクティブな属性だけです。普通の属性を読む `:state` は一度一致したきり、二度と変わりません。

## パーツ

ウィジェットが描画するもののうち、それ自体はウィジェットでないもの (リストの行、枠のタイトル) がパーツです。ウィジェットは自分のパーツを宣言し、描画するときにその状態を渡します。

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

- `part_style(part, *, classes=(), **states)` はパーツのクラスと状態を受け取ります。数えられるのは真の状態だけです。
- パーツはウィジェット自身のスタイルを継承します。ウィジェット自身の状態やクラスでパーツを絞り込めます: `Panel:active::row`、`EditWindow.modified::title`。
- ウィジェットが `parts` に挙げていないパーツ名は、最初の描画で例外を送出します。
- パーツの解決はセルごとではなく、行ごとまたはフレームごとに 1 回にしてください。

## スタイルプロパティ

色ではない設定 (枠線、文字の組) は、それを読むウィジェットで宣言する [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) です。既定値が型を決め、`values` はキーワードを語彙に限定します。これらは継承されません。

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

スタイルプロパティを読むとカスケードの答えが得られ、代入すると例外を送出します。インポート済みのどのウィジェットも宣言していないプロパティを指定したシートは拒否されるので、**シートはスタイルを付けるウィジェットをインポートした後に解析します**。`Widget.border` (`single`、`double`、...) と `Widget.caret` (カーソルの形) はすべてのウィジェットで宣言されています。

## マークアップでは

コンポーネントの `style:` ブロックはそのインラインスタイルで、変数も含めてシートと同じ値の文法で書きます。

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## シートとテーマの読み込み

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) は 1 つのシートを読みます。[`read(*paths)`](../../reference/navkit/stylesheet.md#read) と [`load(pairs)`](../../reference/navkit/stylesheet.md#load) は複数のシートを順にマージします。すべてのシートの変数がまずマージされ、後のものが勝つので、テーマとはルールの後に読み込まれる変数定義のシートのことです。

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

ウィジェットは [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) に自分のシートを持たせることができ、そのシートがアプリケーションのシートに代わって、そのウィジェットとサブツリーを支配します。

Navigator のルールは `navigator/styles/navigator.nss` (と `attributes.nss`) で、`navigator/styles/themes/` の各テーマが変数を定義します。`navigator/lib/appearance/scheme.py` の `load_scheme(theme)` はウィジェットをインポートしてから、それらを順に読み込みます。

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` は起動時にテーマを選び、`--list-themes` はその名前を一覧します。ユーザの *設定 > 色* のパレットと保存したテーマは `navigator.ini` の隣に置かれます。
