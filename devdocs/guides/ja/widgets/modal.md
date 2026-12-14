<!-- source: a743ccc0260b -->
# Modal

固定され、中央に置かれ、枠の付いたボックスで、閉じるまですべての入力を受け取ります。すべての [Dialog](dialog.md) が持つ枠、タイトル、閉じるアイコンを持ちますが、ボタンと応答はありません。何かを表示してコードで取り下げるボックス (「お待ちください」など) に使います。何かを尋ねるものには `Dialog` を使います。

![ディレクトリを読み込み中であることを示すモーダルボックス](../../en/widgets/shots/modal.svg)

## マークアップで

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

サイズは `modal_width` と `modal_height` にバインドされ、ボックスは中央に置かれます。これらを設定し、`width` と `height` は決して設定しないでください。設定すると、表示したときにボックスが画面全体に引き伸ばされます。

## Python で

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

モーダルには `execute()` はありません: アプリケーションの `overlay()` で表示し、`close()` で取り下げます。表示中は、その外側のキーやクリックはどこにも届かず、閉じるとフォーカスは元の場所に戻ります。

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `title` | `""` | 上辺の中央に、両側に空白を 1 つずつ置いて表示されます。 |
| `modal_width`, `modal_height` | `50`, `10` | 求めるサイズ。中央に置かれます。 |
| `closable` | `True` | `[■]` の角が描かれ、そのクリックでボックスが閉じるかどうか。 |
| `first_focus` | `None` | キーボードが最初に移るコントロール。なければタブ順の最初のもの。 |
| `help_topic` | `""` | キーボードがこの中にある間に F1 が表示するもの。 |

スタイルプロパティ: `border` (既定は `double`) と、パーツ `::title` と `::icon`。モーダルは影を落とします。

## キー

| キー | 動作 |
|---|---|
| Alt+文字 | キャプションでその文字を `~` で示しているコントロールを起動します |

Tab と Esc は [Dialog](dialog.md) のものです。素のモーダルはそれらをコントロールに任せます。

## 関連項目

- [ライブラリリファレンスの `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)、[Window](window.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
