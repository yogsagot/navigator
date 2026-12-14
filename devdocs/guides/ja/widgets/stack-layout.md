<!-- source: 420e7b47ef62 -->
# StackLayout

すべての子を領域全体に、重ねて置きます。子の順序が重なり方で、最初の子が最初に描画されます。それ自身は何も描画しません。一度に 1 つの層を表示するには、ほかの層の `visible` をバインドします。ここでは、ラジオボタンでスタックが表示するリストを選びます。

![リストの上に 2 つのラジオボタンがあるダイアログ。スタックは 1 つ目のボタンが選ぶリストを表示しています](../../en/widgets/shots/stack-layout.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Python で

`bind` は、`visible: view.value == 0` のようなマークアップの行がコンパイルされた結果です:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

非表示の層は描画からもタブ順からも外れるので、キーボードが届くのは表示されている層だけです。

## プロパティ

レイアウト自身のプロパティはなく、子の `basis` と `grow` のヒントは無視されます: 層には求める取り分がないからです。表示されている子はすべて、レイアウトの矩形全体を与えられます。

## 関連項目

- [ライブラリリファレンスの `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)。タブの後ろに一度に 1 ページを表示します
- [DockLayout](dock-layout.md)、[GridLayout](grid-layout.md)、[HorizontalLayout](horizontal-layout.md)
- [リアクティブな値](../04-reactive.md)
