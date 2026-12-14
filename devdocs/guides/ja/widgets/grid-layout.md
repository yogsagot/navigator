<!-- source: 579f523063ca -->
# GridLayout

子を等しい大きさのセルに入れ、決まった列数で 1 行ずつ埋めていきます。自身は何も描画せず子を配置するだけなので、ここではダイアログの中でボタンのキーパッドを保持する形で示します。

![3 × 3 のグリッドに 9 つのボタンを並べたダイアログ](../../en/widgets/shots/grid-layout.svg)

## マークアップで

子は `x`、`y`、サイズを取りません。レイアウトがそれぞれにセルを与えます。レイアウト自体は、ダイアログのほかの子と同じように配置します。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python で

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

後から加えた子 (`keys.add(...)`) や隠した子 (`button.visible = False`) があると、残りが並べ直されます。隠した子にはセルが割り当てられません。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `columns` | `1` | 1 行あたりのセル数。行数は見えている子が必要とするだけになる。 |
| `spacing` | `0` | 列と列、行と行の間の空きセル数。 |

どの列も同じ幅、どの行も同じ高さです。割り切れずに余ったセルは最後のほうの列と行に回ります。スパンも列ごとのサイズもなく、子の `basis` と `grow` のヒントは無視されます。

## 関連項目

- [ライブラリリファレンスの `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md#レイアウト)
