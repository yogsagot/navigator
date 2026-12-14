<!-- source: 150e2eb92d86 -->
# Spacer

空きスペースです。自分の領域を背景で埋めるだけで、ほかには何もしないウィジェットです。レイアウトの中では残りのスペースを取り、隣のものを押し離します。ここでは、ボタンの行で *Help* を左に、*OK* と *Cancel* を右に保っています。

![ボタンが離れて並ぶダイアログ: Help が左に、OK と Cancel が右にある](../../en/widgets/shots/spacer.svg)

## マークアップで

ボタンは自分の幅 (`basis`) を求め、残りの取り分は求めません (`grow: 0`)。スペーサーは何も指定しないので、伸びます。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python で

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## プロパティ

独自のプロパティはありません。解決されたスタイルの背景色で描画されるので、スタイルシートの規則や `inline_style` で色を付けられます。レイアウトの中では、どの子も受け取る `basis` と `grow` のヒントを受け取ります (`grow` は指定がなければ 1)。

`Spacer` は Python だけで書かれています。`render` を持つふつうの `Widget` サブクラスで、マークアップの半分はありません。Python だけのコンポーネントの最も小さな例です。

## 関連項目

- [ライブラリリファレンスの `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [コンポーネント](../08-components.md)
