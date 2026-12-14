<!-- source: ae6b7e0dd26f -->
# ButtonRow

ダイアログ自身のボタンの行です。どのボタンも同じ幅で、2 セル離れて、中央に並びます。ダイアログが本来なら手で配置するボタンを配置する [HorizontalLayout](horizontal-layout.md) です。

![自身のボタンの行に Replace、Skip、Cancel の 3 つのボタンを持つダイアログ](../../en/widgets/shots/button-row.svg)

## マークアップで

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` はダイアログ自身の OK と Cancel をなくします。`buttons_row` が代わりにこれらを並べるので、ダイアログ自身のボタンと同じようにタブ順の最後になります。

## Python で

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `button_width` | `11` | 各ボタンが受け取るセル数 (表面と印に 9、影に 1、余白に 1)。`0` ならキャプションに合わせて各ボタンの大きさを決める。 |
| `spacing` | `2` | 2 つのボタンの間のセル数。 |
| `justify` | `"center"` | 行の位置。どれも伸びないので、ボタンは中央に並んだままになる。 |

行の高さは、指定がなければ 2 行です。子の `style:` にある `basis` (と `grow`) は `button_width` より優先され、非表示のボタンは自分の枠を譲るので、残りのボタンは中央に並んだままになります。

## 関連項目

- [ライブラリリファレンスの `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
