<!-- source: 2693d2f09389 -->
# Timer

`interval` ミリ秒ごとに `TimerEvent` を発生させる目に見えないウィジェットで、それを含むものが `on_timer` として処理します。何も描画せず、場所も取りません: ツリーに置けば、マウントされている間は時を刻みます。

![10 秒後に閉じると表示するダイアログ。そのテキストはタイマーで更新されています](../../en/widgets/shots/timer.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

タイマーがプロパティを変更し、それにバインドされたテキストが追従します。マークアップの `on_timer:` の行は、刻みごとに実行される文です。代わりにメソッドを指定するには、タイマーに `id` を与え、手書きの半分に `on_<id>_timer` を書きます。

## Python で

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` は、発行されたほかのイベントと同じくタイマーから外側へ進むので、`on_timer` を持ついちばん近いウィジェットが受け取ります。処理したことを示すには `True` を返します。刻みはイベントキューを通して届くので、ハンドラはキーのハンドラと同じくバッチの中で実行され、変更したものは次のフレームで描画されます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `interval` | `1000` | イベント間のミリ秒。`0` 以下で停止します。変更するとカウントが最初からやり直されます。 |

| イベント | ハンドラ | 持つもの |
|---|---|---|
| `TimerEvent` | `on_timer` | なし。 |

カウントするのはマウントされている間だけです: 動作中のツリーに加わったとき、またはそれ以前にマウントされたツリーではアプリケーションが開始したときから、削除されるまでです。元に戻すと新しくカウントが始まります。時計はアプリケーションの `call_every` です。ウィジェットを必要としない繰り返しには、それを直接使います。

## 関連項目

- [ライブラリリファレンスの `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- 同じ時計で回る [Spinner](spinner.md)
- 発行されたイベントがどう伝わるかは [イベント、コマンド、キー](../05-events-commands-keys.md)
