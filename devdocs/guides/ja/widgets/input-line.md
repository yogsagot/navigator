<!-- source: c5da391243bf -->
# InputLine

キャレットを持つ、編集できる 1 行のテキストです。Turbo Vision の `TInputLine` にあたります。ふつうはダイアログの中に置かれ、キャプションと履歴ボタンを加える [Field](field.md) の中にあることもよくあります。

![ダイアログ内の入力行。"readme.txt" が入っている](../../en/widgets/shots/input-line.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` は初期値を与えるもので、決してバインドしません。ウィジェットがキーを押すたびに代入するからです。最初のテキストは Python から (`dialog.new_name.value = "readme.txt"`)、またはコンストラクタのキーワード引数で与えます。

## Python で

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

テキストは `accept()` で、またはダイアログが答えた後に `name.value` で読み返します。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `value` | `""` | テキスト。初期値を与えるもので、決してバインドしない。 |
| `max_length` | `0` | 受け付ける最も長いテキスト。`0` で制限なし。 |
| `password` | `False` | すべての文字を `*` で表示し、何もコピーしない。 |

## キー

| キー | 動作 |
|---|---|
| Left, Right, Home, End | キャレットを動かす。Ctrl+Left/Right で単語ごと。Shift を押すと選択 |
| Backspace, Delete | 1 文字または選択範囲を削除する |
| Ctrl+Insert, Ctrl+C | 選択範囲をコピーする |
| Shift+Insert, Ctrl+V | 貼り付ける |
| Down | 行に履歴があるとき、それをドロップする |

押すとキャレットがポインタの下に置かれ、ドラッグで選択し、ダブルクリックで単語を選択します。

## 関連項目

- [ライブラリリファレンスの `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
