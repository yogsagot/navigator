<!-- source: c5561b764015 -->
# HorizontalLayout

子を左から右へ横に並べ、それぞれをレイアウトと同じ高さにします。各子の幅はレイアウトが決めるので、子には `x`、`width`、`anchors` を与えません。それぞれがスタイルのヒント `basis` と `grow` で領域を求めます。レイアウト自体は何も描画しません。

![検索の行: ラベル、残りを占める入力行、ボタン](../../en/widgets/shots/horizontal-layout.svg)

## マークアップで

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

ダイアログを広げると、入力行だけが伸びます。何も指定しない子は `grow: 1` を持ち、残りを兄弟と均等に分け合います。スタイルシートのルールなら、クラス全体に一度に指定できます: `Dialog Button { basis: 10; grow: 0 }`。

どの子もレイアウトと同じ高さです。この行の高さは 1 なので、ボタンは `flat` にしてあります。ボタンの影には 2 行目が必要だからです。

## Python で

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

すでに作られたウィジェットでは、`merge_style({"basis": 10, "grow": 0})` が既存のスタイルにヒントを加えます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `spacing` | `0` | 表示されている 2 つの子の間の空きセル数。 |
| `justify` | `"start"` | `start`、`center`、`end` のいずれか。どの子も伸びず、子が行を埋めないときに子を置く位置です。 |

各子は、レイアウトが読む 2 つのスタイルヒントを持ちます:

| ヒント | 既定値 | 説明 |
|---|---|---|
| `basis` | `0` | 子が求めるセル数。最初に、順番に割り当てられます。 |
| `grow` | `1` | すべての basis を割り当てた後の残りに対する重み。`0` なら basis のままです。 |

非表示の子には領域も間隔も割り当てられません。子のスタイルを変えたり非表示にしたりすると、残りが配置し直されます。

## 関連項目

- [ライブラリリファレンスの `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md#レイアウト)
