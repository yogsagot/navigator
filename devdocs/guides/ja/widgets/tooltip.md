<!-- source: 9c2100ae9b4a -->
# Tooltip

ウィジェットの `tooltip` を表示するボックスです。ツールチップを持つウィジェットの上でマウスが止まると、navkit はポインタの横にこのボックスを出し、次の入力で消します。Shift+F11 はキーボードのある場所のツールチップを表示します。止まったポインタを報告しない端末のためでもあり、マウスに手を伸ばさない人のためでもあります。テキストを与えるのはあなたで、ボックスを作るのはアプリケーションです。

![2 つ目のチェックボックスにフォーカスがあり、その下にツールチップが表示されたダイアログ](../../en/widgets/shots/tooltip.svg)

## マークアップで

`tooltip` はすべてのウィジェットのプロパティなので、ウィジェットを宣言する場所に 1 行書くだけです:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

クラスタは項目ごとに 1 つのツールチップを受け取ります (`tooltips`)。ツールチップのない項目では、クラスタ自身の `tooltip` が表示されます。ツールチップのないウィジェットでは、ツールチップを持つ最も近い祖先のものが表示されます。

## Python で

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

図は 2 つ目のチェックボックスで Shift+F11 を押したところです。コードからは `app.show_focus_tooltip()` が同じことをします。いくつものものを描画するウィジェットは、`tooltip_at(x, y)` をオーバーライドして場所に応じて答え、その中でキーボードがどこにあるかを `tooltip_anchor()` で示します:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## ツールチップ内のキー

普通の文字列はチルダも含めてそのまま表示されるので、パスをエスケープする必要はありません。キーをツールチップの `key` の色で目立たせるには、`with_keys` でテキストを組み立てます。これでテキストは `Markup` になります:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## プロパティ

| 任意のウィジェットで | 説明 |
|---|---|
| `tooltip` | マウスが上に止まったときに表示するもの。`""` なら表示しません。 |
| `tooltip_passes` | 自身のツールチップがないとき、祖先に答えさせるかどうか。リストのスクロールバーでは `False` です。 |
| `tooltip_at(x, y)` | 自身の座標のある点でのツールチップ。オーバーライドしなければ `tooltip` です。 |
| `tooltip_anchor()` | Shift+F11 のための、その中でのキーボードの位置。キャレット、なければ隅です。 |

| アプリケーションで | 説明 |
|---|---|
| `tooltip_delay` | ボックスが表示されるまでポインタが止まっている時間 (ミリ秒)。 |
| `show_focus_tooltip()` | キーボードのある場所のツールチップを今すぐ表示します。ない場合は `False` です。 |

`Tooltip` ウィジェット自体は `text` (1 行ごとに `\n`) と、ポインタのセルである `anchor` を持ちます。アンカーの 1 セル下かつ右に自分を置き、画面の端を越える場合は左や上に置きます。画面より広い行は折り返します。`::key` パーツは `Markup` で指定されたキーに色を付けます。

## 関連項目

- [ライブラリリファレンスの `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md): 自然に消えるボックス
- [Widget](widget.md): `tooltip` が宣言されている場所
