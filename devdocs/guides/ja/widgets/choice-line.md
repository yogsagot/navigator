<!-- source: ff1567019586 -->
# ChoiceLine

入力するのではなく選択する行です。テキストは固定のリストからしか来ず、そのリストは横にある `▐↓▌` ボタンがドロップダウンで開きます。見た目もフォーカスの受け方も [InputLine](input-line.md) と同じなので、入力ミスは起こりえません。ほとんどのダイアログは、キャプションとボタンを加えた [ChoiceField](choice-field.md) を通して使います。

![「root」を保持し、ドロップボタンが付いた選択行](../../en/widgets/shots/choice-line.svg)

## マークアップで

リストはボタンのもので、`choices` を与えられ行にリンクされた `History` です:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python で

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` はコードからリストを開きます。`owner.value` が選択された値です。

## プロパティ

`ChoiceLine` は [InputLine](input-line.md) のプロパティに何も追加しません。`value` がテキストで、ボタンの `choices` のどれか、または初期値として与えられたものです。リストはリンクされた `History` の `choices` です。

## キー

| キー | 動作 |
|---|---|
| 以下に挙げるもの以外のすべてのキー (Enter を含む) | リストを開きます。印字可能なキーはリストの検索も始めるので、`ro` で `root` に移ります |
| Tab, Shift+Tab, Esc, Alt+文字 | ダイアログに任せます |
| Up, Down | ダイアログに任せます |

クリックでもリストが開きます。貼り付けは拒否されます。開いたリストでは、Enter またはダブルクリックで項目を選び、Esc で行を元のままにします。

## 関連項目

- [ライブラリリファレンスの `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
