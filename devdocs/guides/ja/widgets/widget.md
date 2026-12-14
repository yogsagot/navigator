<!-- source: c7cb46934b2d -->
# Widget

navkit の基底クラスで、画面上のものはすべてこれです。親の中の矩形で、子を持ち、スタイルシートからのスタイルを持ち、自身を描画する `render` を持ちます。独自のウィジェットはサブクラスで、状態を `reactive` フィールドとして宣言し、それを描画します。そのどれかを変更すると再描画されます。

![独自のウィジェットが描く 3 つのレベルメーター: CPU、Memory、Disk](../../en/widgets/shots/widget.svg)

## マークアップで

ルートに基底のないドキュメント (`Name:`) は `Widget` から派生します。マークアップはウィジェットを他のウィジェットから組み立てます。自分で描画するウィジェットは、手書きの半分の `render` で描画します。

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python で

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

素の `Widget` のサブクラスは基底クラスのキーワード (ジオメトリ、`parent`、`inline_style`) しか受け取りません。独自のリアクティブなフィールドは作成後に代入します。マークアップのコンポーネントと [Control](control.md) は、自身のものもキーワードとして受け取ります。素の `Widget` は、辺がバインドされていない限り子を自身のサイズに合わせて配置します。`pin_rect` は 4 つすべてをバインドします。

スタイルシートは新しいクラスをその名前で、パーツを `::` の後に書いてスタイル付けします:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

テキストは 1 セルずつではなく、`draw_text` または `draw_runs` で描画します。そうすればヘブライ語やアラビア語が正しい順序で表示されます。

## サブクラスが使うもの

| 名前 | 説明 |
|---|---|
| `x`, `y`, `width`, `height` | 親の中での位置。保つにはバインドします (`bind(lambda w: ...)`、`pin_rect`、`pin_edges`、`fill_parent`)。 |
| `visible` | 自身とその子が描画され、入力が届くかどうか。 |
| `can_focus` | キーボードを受け取るかどうか。`focus()` でキーボードを与えます。 |
| `tooltip` | マウスが上に止まったときに表示するもの。いくつものものを描画するウィジェットでは `tooltip_at(x, y)`。 |
| `inline_style`, `merge_style()` | スタイルシートより優先される自身の宣言。`style` は両方から算出されます。 |
| `parts`, `part_style(name, **states)` | 独自の見た目で描画する部分と、それぞれが各状態でどう見えるか。 |
| `default_height` | 高さが与えられないときの高さ。 |
| `render(surface)` | 自身の座標で自身を描画します。 |
| `mounted()`, `unmounting()` | 実行中のツリーに加わるときと離れるとき。エフェクトとタイマーはここで開始・停止します。 |
| `on_key`, `on_mouse_click`, `on_<event>` | ハンドラ。すべて `async` で、`True` は処理済みを意味します。 |
| `keys` | キーテーブル (`{"ctrl+s": Save}`)。 |
| `add(child)`, `remove(child)` | 子。 |
| `emit(event)` | 自身とその祖先にイベントを送出します。 |

## 関連項目

- [ライブラリリファレンスの `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md): ダイアログでフォーカスできるすべてのものの基底
- [Python から扱うウィジェット](../11-widgets-from-python.md) と [スタイルシート](../06-stylesheets.md)
