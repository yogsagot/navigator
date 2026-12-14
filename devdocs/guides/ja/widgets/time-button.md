<!-- source: 5f9aca1879be -->
# TimeButton

時刻の行の横にある `▐↓▌` と、それがドロップダウンする `TimePicker` です。時、分、秒を横に並べ、それぞれの上下に矢印を置いた小さな時計の文字盤です。ボタンは `time_format` に従って行を読み、その時刻 (なければ現在時刻) で開き、選んだ時刻を同じ書式で行に書き戻します。[TimeField](time-field.md) は、キャプション、行、このボタンを 1 つにまとめたものです。

![ピッカーを 09:30:00 でドロップダウンした時刻の行](../../en/widgets/shots/time-button.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` は、ボタンが読み取って書き込む行を指定します。行の中で Alt+Down を押すと、ボタンをクリックしたときと同じくピッカーがドロップダウンします。

## Python で

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` はコードからピッカーをドロップダウンします。`TimePicker` を返し、行が時刻を受け付けられない場合は `None` を返します。

## TimePicker

| `TimePicker` のプロパティ | 既定値 | 内容 |
|---|---|---|
| `values` | `(0, 0, 0)` | 時、分、秒。常に 24 時間制です。 |
| `column` | `0` | キーで増減する対象: 0、1、2 のいずれか。 |
| `seconds` | `True` | 秒を表示して増減するかどうか。 |
| `twelve` | `False` | 時を 1 から 12 で表示し、最後に `am`/`pm` の列を置くかどうか。 |

ボタンは書式から `seconds` と `twelve` を設定します: `%S` で秒が、`%p` で `am`/`pm` の列が表示されます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `link` | `None` | ボタンが読み取って書き込む行。 |
| `time_format` | `"%H:%M:%S"` | 行での時刻の書き方。`strftime` の指定子で書きます。 |

## キー

行の中で:

| キー | 動作 |
|---|---|
| Alt+Down | ピッカーをドロップダウンします |
| Up, Down | キャレットの位置の単位で時刻を増減します |

ピッカーの中で:

| キー | 動作 |
|---|---|
| Left, Right, Tab, Shift+Tab | 時、分、秒を選びます |
| Up, Down | 選んだものを 1 ずつ増減します。端で折り返します |
| PgUp, PgDn | 10 ずつ増減します |
| 2 桁の数字 | それを設定し、次へ進みます |
| N | 現在時刻 |
| A, P | 12 時間制の文字盤で午前または午後 |
| Enter | 選択します: 時刻が行に入ります |
| Esc | 行をそのままにして閉じます |

数字をクリックするとそれが選ばれ、`▲` または `▼` のクリックで増減し、数字の上でホイールを回すとその値が増減します。

## 関連項目

- [ライブラリリファレンスの `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)、[DateButton](date-button.md)、[MaskedLine](masked-line.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
