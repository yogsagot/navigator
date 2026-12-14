<!-- source: bb334b16b18d -->
# Control

ダイアログがキーボードを渡せるものすべての基底で、Turbo Vision のフォーカスを受け取れるビューにあたります。`Control` は [Widget](widget.md) であり、無効でない限りフォーカスを受け取り、自分の `~X~` の文字に応え、宣言したプロパティをコンストラクタのキーワード引数として受け取ります。ライブラリにないコントロールが必要なときは、これをサブクラス化します。

![Control を基にした数量のステッパーと OK ボタンのあるダイアログ](../../en/widgets/shots/control.svg)

## マークアップで

コントロールのマークアップの半分は、それが保持するものを宣言します。どう描画し、キーで何をするかは手書きの半分 (`stepper.nml` の隣の `stepper.py`) の役目です。

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

ダイアログに置けば、ほかのコントロールと変わりません。`text: "~Q~uantity"` と `value: 3` を付けた `Stepper:` は、ダイアログの Tab 順、その文字、`disabled` がすぐに働きます。

## Python で

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`Stepper(value=3)` が使えるのは `take_declared` のおかげです。クラスが宣言するリアクティブな値はすべてキーワード引数になります。ダイアログの最初のコントロールがキーボードを受け取るので、画像ではステッパーにフォーカスがあります。

スタイルシートは、クラス名、パーツ、状態によってこれにスタイルを付けます (テーマ自身の変数を使えば、ダイアログの見た目に揃います)。

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget に加えるもの

| 名前 | 説明 |
|---|---|
| `accepts_focus` | クラス属性。有効なときにキーボードを受け取るかどうか。[Label](label.md) では `False`。 |
| `disabled` | Tab 順から外し、灰色にする。これかその祖先が無効な間は `inert` が真になる。 |
| `can_focus` | `accepts_focus and not inert` にバインドされている。読むだけで、代入はしない。 |
| `key` | これが編集するものの名前。この名前でコントロールに値を入れ、また集めるページのためのもの。 |
| `shortcut` | 算出値。`text` の `~letter~` を小文字にしたもの、または `""`。 |
| `shortcut_match(letter)` | その文字が今これに届くかどうか。 |
| `activate(letter)` | その文字で何をするか。サブクラスが何かを加えない限りフォーカスを移す (ボタンなら押される)。 |
| `on_mouse_click` | 左ボタンを押すとフォーカスを移し、イベントは何も消費しない。オーバーライドからは最初にこれを呼ぶ。 |

`parse_shortcut("~O~K")` は `("OK", 0, "o")` を返します。`shortcut_runs` と `draw_caption` は、文字を強調表示したキャプションを 1 回の呼び出しで描画します。

## 関連項目

- [ライブラリリファレンスの `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)、チェックボックスとラジオボタンの基になるコントロール
- [Widget](widget.md)、[ダイアログとコントロール](../09-dialogs-and-controls.md)
