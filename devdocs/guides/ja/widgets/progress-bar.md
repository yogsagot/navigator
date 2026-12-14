<!-- source: 78e589ee2582 -->
# ProgressBar

作業が進むにつれて埋まっていくバーです。`total` のうちの `value` を、DOS Navigator のゲージ文字で描きます。済んだ部分は `█`、残りは `▒` です。長さは配置する側が指定したとおりになり、横に添えるパーセンテージや件数は自分で書きます。

![ファイルをコピー中のダイアログ。バーは 5 分の 2 まで埋まり、その下に 40%](../../en/widgets/shots/progress-bar.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` と `total` を作業を数えているものにバインドします。どちらかが変わるたびにバーは再描画されます。

## Python で

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

スレッドで行う作業は普通のフィールドに進捗を報告します。それをループ上で (タイマーやポストしたイベントで) `value` にコピーしてください。スレッド自身からは決して行いません。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `value` | `0` | 作業がどこまで進んだか。 |
| `total` | `0` | 作業がどこまであるか。`0` 以下は中身のない作業で、完了として表示されます。 |
| `fraction` | 算出値 | 完了した割合。0 から 1 まで。 |
| `percent` | 算出値 | 切り捨てた整数のパーセント。100 になるのは完了したときだけです。 |

| スタイルプロパティ | 既定値 | 説明 |
|---|---|---|
| `chars` | `dos` | 使う文字。`dos` (`█▒`) または `ascii` (`#.`)。 |
| `::done` パーツ | ウィジェットのスタイル | 済んだ部分。スタイルシートが残りとは別に色を付けるためのものです。 |

高さの既定値は 1 行です。独自の `tooltip` がなければ、マウスを置くと、どれだけのうちどれだけが済み、何が残っているかが正確に表示されます。

## 関連項目

- [ライブラリリファレンスの `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- 終わりがわからない作業には [Spinner](spinner.md)
- スレッドからの報告については [イベントループ](../02-event-loop.md)
