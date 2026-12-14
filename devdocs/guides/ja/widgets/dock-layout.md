<!-- source: c47ab470ac06 -->
# DockLayout

子を端に寄せて配置 (ドック) し、真ん中に残った部分を埋めます。各子は、どこに置くかを `dock` スタイルヒントで、どれだけの厚さにするかを `basis` で指定します。それ自身は何も描画しません。ここでは、ダイアログの中で 2 つのリストと 2 行のテキストを保持しています。

![上端に 1 行、下端に 1 行、左にリストがあり、残りを別のリストが埋めているダイアログ](../../en/widgets/shots/dock-layout.svg)

## マークアップで

ヒントは子の `style:` ブロックに書きます。端に置く子は、並んだ順に残りから自分の帯を切り取るので、最初の `top` がいちばん上になり、その後の `left` はその下から始まります。

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python で

同じヒントは `merge_style` で、マッピングまたは宣言の文字列として与えます。

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## 各子から読み取るヒント

| ヒント | 既定値 | 説明 |
|---|---|---|
| `dock` | `fill` | `top`、`bottom`、`left`、`right`、`fill` または `none`。 |
| `basis` | `0` | 端に対する子の厚さ: `top` と `bottom` では行数、`left` と `right` では列数。 |

- `fill` の子はどれも**同じ**残りの矩形を受け取るので、複数あると層になり、後のものが前のものの上に描画されます。子の中でどこにあっても、すべての端の子の後に配置されます。
- `none` は子のジオメトリに手を付けません。ほかのものの上に浮かぶもののためです。
- 非表示の子は帯を受け取らず、ほかの子がその場所を使います。

レイアウト自身のプロパティはありません。

## 関連項目

- [ライブラリリファレンスの `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md#レイアウト)
