<!-- source: 9a294b3f4fbf -->
# DateField

キャプション、日付を入れる行、そして日付を選ぶカレンダーをドロップする `▐↓▌` ボタンからなります。[Field](field.md) の履歴ボタンを [DateButton](date-button.md) にしたものです。行は、`date_format` が決める位置に数字を入れる [MaskedLine](masked-line.md) です。

![ダイアログ内の日付フィールド。15-03-2026 が入っている](../../en/widgets/shots/date-field.svg)

## マークアップで

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md) と違い、`DateField` には自分の高さがありません。`height: 1` と書いてください。`value` は行のテキストで、`date_format` の書き方に従います。Python から値を設定し (`dialog.due.value = "15-03-2026"`)、同じように読み返します。`datetime.datetime.strptime(value, format)` で日付に変換できます。

## Python で

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `label_text` | `""` | キャプション。`~A~` の部分を 1 つ含む。 |
| `label_width` | `12` | 行が始まる前にキャプションが占める列数。 |
| `date_format` | `"%d-%m-%Y"` | 行が日付をどう書くか。`strftime` の指示子で表す。 |
| `value` | `""` | 行のテキスト (その `MaskedLine` の `value` のエイリアス)。 |

子には id があります: `caption` ([Label](label.md))、`entry` ([MaskedLine](masked-line.md))、`picker` ([DateButton](date-button.md))。

## キー

| キー | 動作 |
|---|---|
| 数字 | 書式が決める位置に上書きで入力される |
| Up, Down | キャレット下の位置に応じて日付を増減する: 1 日または 10 日、1 か月または 10 か月、1 年から 1000 年まで |
| Alt+Down | カレンダーをドロップする |
| Alt+文字 | キャプションで示された文字で行にフォーカスを移す |

増減はカレンダーと同じように繰り上がります: `31-10-2026` に 1 日を足すと `01-11-2026` です。

## 関連項目

- [ライブラリリファレンスの `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
