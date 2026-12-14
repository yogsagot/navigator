<!-- source: 5cc31465d886 -->
# ChoiceField

キャプション、[ChoiceLine](choice-line.md)、その選択肢をドロップダウンする `▐↓▌` ボタンを 1 行に並べたものです。値が固定リストのいずれかにしかならない [Field](field.md) です。マークアップだけで書かれた、3 つの部品の `HorizontalLayout` です。

![ダイアログ内の 2 つの選択フィールド。所有者は "root"、グループは "staff"](../../en/widgets/shots/choice-field.svg)

## マークアップで

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python で

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` と `choices` は行とボタンのものへのエイリアスなので、呼び出し側が内部に手を伸ばす必要はありません: `dialog.owner.value`。エイリアスがターゲットに届くのはフィールドが子を作った後なので、これらはコンストラクタのキーワード引数ではなく、作成後に設定します。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `label_text` | `""` | キャプション。行にフォーカスを移す文字を `~A~` で 1 つ示します。 |
| `label_width` | `12` | 行の前にキャプションが占める桁数。 |
| `value` | `""` | 行のテキスト。`choices` のいずれか、または初期値として与えられたもの。 |
| `choices` | `[]` | ボタンがドロップダウンするもの。 |
| `key` | `""` | 編集する対象の名前。フィールドに値を与えて回収するページのためのものです。 |

高さは 1 行です。その下に `height: 1` を書かないでください。子は `caption`、`entry`、`history` です。

## キー

[ChoiceLine](choice-line.md) と同じです: Tab、Shift+Tab、Esc、Up、Down、Alt+文字以外のすべてのキーでリストがドロップダウンし、印字可能なキーはリストを検索します。Alt とキャプションの文字で、キーボードが行に移ります。

## 関連項目

- [ライブラリリファレンスの `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)、[Field](field.md)、[DropDown](drop-down.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
