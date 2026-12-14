<!-- source: 2238d4e7a151 -->
# TimeField

キャプション、時刻を保持する行、そこから選ぶための時計の文字盤を開く `▐↓▌` ボタンからなります。[Field](field.md) の一種で、その履歴ボタンが [TimeButton](time-button.md) になったものです。行は、`time_format` が定める位置に数字を持つ [MaskedLine](masked-line.md) です。

![ダイアログ内の 09:30:00 を保持する時刻フィールド](../../en/widgets/shots/time-field.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md) と同じく、`TimeField` には自身の高さがありません。`height: 1` と書きます。`value` は行のテキストで、`time_format` の書式で書かれます。フィールドが構築されてから設定します。

12 時間制の書式 (`%I:%M %p`) は `am`/`pm` で読み書きされます。`%S` のない書式では、文字盤からも秒が省かれます。

## Python で

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `label_text` | `""` | キャプション。`~A~` を 1 つ含む。 |
| `label_width` | `12` | 行が始まる前にキャプションが占める列数。 |
| `time_format` | `"%H:%M:%S"` | 行が時刻を書く書式。`strftime` の指示子で書く。 |
| `value` | `""` | 行のテキスト (その `MaskedLine` の `value` のエイリアス)。 |

子は id を持ちます。`caption` ([Label](label.md))、`entry` ([MaskedLine](masked-line.md))、`picker` ([TimeButton](time-button.md)) です。

## キー

| キー | 動作 |
|---|---|
| 数字 | 書式が数字に与えた位置に上書きで入力される |
| Up, Down | キャレット位置の桁の単位で時刻を進める。1 日の端で折り返す |
| Alt+Down | 時計の文字盤を開く |
| Alt+文字 | キャプションで示された文字で行にフォーカスを移す |

進めると時計と同じように繰り上がります。`23:59:30` に 1 分足すと `00:00:30` です。

## 関連項目

- [ライブラリリファレンスの `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
