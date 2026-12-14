<!-- source: 36b89890519f -->
# MaskedField

キャプションと [MaskedLine](masked-line.md) を横に並べたものです。決まった位置に数字だけを入力します。[Field](field.md) と同じ形で、履歴ボタンはありません。

![ダイアログ内のマスク付きフィールド。時刻が入っている](../../en/widgets/shots/masked-field.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python で

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` はどちら向きにも中の行 (`field.entry.value`) に届きます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `value` | `""` | 行のテキスト (`entry.value` のエイリアス)。 |
| `label_text` | `""` | キャプション。`~A~` の部分を 1 つ含む。 |
| `label_width` | `12` | 行が始まる前にキャプションが占める列数。 |
| `mask` | `""` | 形: `9` は数字の位置、それ以外はそのままの文字。 |
| `base` | `10` | 位置が受け付ける数字。`0` から `base - 1` まで。 |
| `page_keys` | `True` | PgUp と PgDn で行を 10 ずつ増減するか、外側へ渡すか。 |
| `key` | `""` | フィールドが編集するものの名前。フィールドに値を設定し、集めるページのためのもの。 |

パーツには id があります: `caption` (`Label`) と `entry` (`MaskedLine`)。

## キー

Alt+文字でキーボードが行に移ります。ほかのキーはすべて [MaskedLine](masked-line.md) のものです。

## 関連項目

- [ライブラリリファレンスの `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
