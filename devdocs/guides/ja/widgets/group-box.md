<!-- source: 9e5d10a7bc22 -->
# GroupBox

関連するコントロールを囲む、タイトル付きの一重の枠です。DOS Navigator の *システム情報* が描いていた枠のようなもので、Turbo Vision の、上端の線にラベルを持つ枠付きビューにあたります。キーボードを受け取ることはなく、受け取るのは内側のコントロールです。

![Options というタイトルの付いたグループボックスが 2 つのチェックボックスを囲んでいる](../../en/widgets/shots/group-box.svg)

## マークアップで

子はボックス自身の座標で配置されます。枠が各辺の外側の行と列を占めるので、最初の空きセルは `x: 1`、`y: 1` です。

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python で

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `title` | `""` | 上端に、端から 2 セル内側に、両側に空白を付けて描かれるキャプション。`~A~` の部分はショートカットの色で描かれます。空ならキャプションはありません。 |

| スタイルプロパティ | 既定値 | 説明 |
|---|---|---|
| `border` | `single` | 枠の文字。罫線文字セット (`single`、`double`...) のいずれかです。 |

パーツは `title` と `shortcut` で、スタイルシートがキャプションとその強調文字に色を付けるためのものです。

## 関連項目

- [ライブラリリファレンスの `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [スタイルシート](../06-stylesheets.md)
