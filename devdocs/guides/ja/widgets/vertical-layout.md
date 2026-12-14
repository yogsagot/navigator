<!-- source: 61af99a2ba22 -->
# VerticalLayout

子を上から下へ縦に並べ、それぞれをレイアウトと同じ幅にします。各子の高さはレイアウトが決めるので、子には `y`、`height`、`anchors` を与えません。それぞれがスタイルのヒント `basis` と `grow` で領域を求めます。レイアウト自体は何も描画しません。

![ラベル付きの入力行の列と、その下端のボタンの行](../../en/widgets/shots/vertical-layout.svg)

## マークアップで

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

空のラベルを除くすべての子は固定の basis と `grow: 0` を持ち、空のラベルが残りを占めます。ダイアログを高くしても、ボタンは下端に留まります。レイアウトの中にレイアウトを入れることで、行と列からボックスを組み立てます。

## Python で

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `spacing` | `0` | 表示されている 2 つの子の間の空き行数。 |
| `justify` | `"start"` | `start`、`center`、`end` のいずれか。どの子も伸びず、子が列を埋めないときに子を置く位置です。 |

各子は、レイアウトが読む 2 つのスタイルヒントを持ちます:

| ヒント | 既定値 | 説明 |
|---|---|---|
| `basis` | `0` | 子が求める行数。最初に、順番に割り当てられます。 |
| `grow` | `1` | すべての basis を割り当てた後の残りに対する重み。`0` なら basis のままです。 |

非表示の子には領域も間隔も割り当てられないので、子を非表示にすると隙間が詰まります。行が残っていない子は、前の子を押し縮めるのではなく、0 行に切り詰められます。

## 関連項目

- [ライブラリリファレンスの `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md#レイアウト)
