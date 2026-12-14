<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

数字の位置が決まっている行です。日付、時刻、ファイルモードなどに使います。区切り文字は行の一部で、上書き入力はできません。入るのは数字だけで、数字用の位置にしか入りません。内部は [InputLine](input-line.md) なので、InputLine を置く場所にそのまま置けます。

![ダイアログ内の 2 つのマスク付き行: 日付と 8 進数のファイルモード](../../en/widgets/shots/masked-line.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` は形です。`9` は数字の位置、`A` は 12 時間制の時刻の `am`/`pm` の `a` か `p` の位置で、それ以外はそのまま描画され、カーソルは飛ばして進みます。同じモジュールの `mask_for("%d-%m-%Y")` は `strftime` の書式からマスクを導き出します。

## Python で

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` は区切り文字を含むテキスト全体です。空の行は数字が入るまで空のままです。その後は空いた位置は空白になるので、日付として読む前に `value` を確認してください。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `mask` | `""` | 形。`9` は数字の位置、`A` は `am`/`pm` の位置、それ以外はリテラルです。 |
| `base` | `10` | 位置が受け付ける数字で、`0` から `base - 1` まで。ファイルモードなら 8 です。 |
| `page_keys` | `True` | PgUp と PgDn で位置の値を 10 ずつ増減するかどうか。オフなら外側に渡されます。 |
| `value` | `""` | テキスト。[InputLine](input-line.md) と同じです。 |

## キー

| キー | 動作 |
|---|---|
| 数字 | キャレットの下の位置を上書きし、キャレットは次の位置に進みます |
| `a`, `p` | キャレットの位置にかかわらず、`am`/`pm` の位置を設定します |
| Left, Right, Home, End | 位置の間を移動します |
| Up, Down | キャレットの下の数値を、その位置の値だけ増減します。繰り上がりと循環があります |
| PgUp, PgDn | その 10 倍だけ増減します |
| Delete, Backspace | キャレットの下の位置を空にします。Backspace はその後 1 つ戻ります |
| Alt+Down | [DateField](date-field.md) や [TimeField](time-field.md) の中では、ボタンのピッカーを開きます |

ダイアログ自身のキーを除き、それ以外のキーは文字も貼り付けもすべて拒否されます。

## 関連項目

- [ライブラリリファレンスの `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
