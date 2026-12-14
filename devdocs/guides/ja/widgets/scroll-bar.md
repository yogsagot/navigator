<!-- source: ced21dbcbf18 -->
# ScrollBar

両端に矢印があり、ビューが自分より長いものの中のどこにあるかをつまみで示すバーです。Turbo Vision の `TScrollBar` にあたります。マウスのためのもので、キーボードは決して受け取りません。キーは横にあるビューが持ちます。[ListViewer](list-viewer.md) はすでに 1 つ持っています。このページは自分で作るビューのためのものです。

![ダイアログ内の縦と横のスクロールバー](../../en/widgets/shots/scroll-bar.svg)

## マークアップで

**スクロールバーは自分では動かず、イベントを発行します。** クリック、ドラッグ、ホイールは、求められた値を持つ `ScrollEvent` を発生させます。決めるのは所有者で、`value` を設定してバー (とそのビュー) を動かします。

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

ふつうの形は `value` をバインドする (`value: parent.top`) ことです。その場合、ハンドラはバインド先のほうを動かします。

## Python で

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` はコードから同じことを求めます。イベントを発行し、何も動かしません。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` または `horizontal`。 |
| `value` | `0` | ビューが始まる位置。0 から `maximum` まで。 |
| `maximum` | `0` | `value` の最大値。0 ならスクロールするものがなく、トラック全体が表示され、つまみはない。 |
| `page` | `1` | トラックのクリックで動く量と、描画されるつまみの長さ。 |
| `step` | `1` | 矢印のクリックで動く量。 |

| スタイルプロパティ | 既定値 | 説明 |
|---|---|---|
| `chars` | 端末に合わせたもの | 矢印、トラック、つまみを描く文字。 |

パーツは `arrow` と `thumb` で、スタイルシートがトラックとは別の色を付けるためのものです。

## イベントとマウス

| イベント | 持つもの | いつ |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ユーザーが移動を求めた位置 | クリック、つまみのドラッグ、ホイール |

- 矢印を押すと `step` ずつ、トラックを押すと `page` ずつ動き、押した部分の上で押し続けている間は繰り返します。
- つまみを押すとドラッグになります。離すまでバーがマウスを捕らえます。
- ホイールは 1 ノッチで 3 ステップ動きます。

## 関連項目

- [ライブラリリファレンスの `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [イベント、コマンド、キー](../05-events-commands-keys.md)
