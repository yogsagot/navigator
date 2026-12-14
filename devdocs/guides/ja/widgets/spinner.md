<!-- source: b45439e2b546 -->
# Spinner

処理が続いている間回り続ける 1 つのセルです。終わりのわからない処理のためのもので、*Reading file* と表示するボックスがハングしたプログラムに見えないようにします。画面上にある間、`interval` ミリ秒ごとに自分で進みます。

![ファイルを読み込み中のボックス。メッセージの横でスピナーが回っている](../../en/widgets/shots/spinner.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python で

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

マウントされると回り始め、取り除かれると止まります。手で開始や停止をする必要はありません。止めておくには `interval` を `0` にし、処理が終わったら隠します (`visible`)。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `interval` | `100` | フレーム間のミリ秒。`0` 以下なら止まったままになる。 |
| `frame` | `0` | 表示中のフレーム。いつまでも増え続け、セルにはそれをセットの長さで割った余りのフレームが表示される。 |

| スタイルプロパティ | 既定値 | 説明 |
|---|---|---|
| `frames` | `auto` | 回すのに使う文字: `auto` と `dos` (`▌▀▐▄`)、`braille` (`⠋⠙⠹…`)、または `ascii`。 |

独自の値は、キーワード引数として渡すのではなく、構築後に代入します (`spinner.interval = 0`)。

## 関連項目

- [ライブラリリファレンスの `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md)、長さのわかる処理向け
- [Timer](timer.md)、同じクロックで動く
