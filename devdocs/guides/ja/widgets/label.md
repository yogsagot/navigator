<!-- source: b17231b80132 -->
# Label

隣のコントロールに属するキャプションです。Turbo Vision の `TLabel` です。示された文字を押すか、ラベルをクリックすると、`link` が指定するコントロールにキーボードが移ります。そのコントロールがキーボードを持っている間、ラベルは強調表示されます。

![ダイアログ内の 2 つの入力行と、その横の 2 つのラベル](../../en/widgets/shots/label.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` は同じドキュメントの `id` を受け取ります。キャプションと行を横に並べるのはよくあることなので、そのための独自のウィジェットがあります: [Field](field.md)。

## Python で

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `text` | `""` | キャプション。そこへ移るための文字を `~A~` の 1 か所で示します。 |
| `align` | `"left"` | `left`、`center`、または `right`。 |
| `link` | `None` | このキャプションが属するコントロール。マークアップでは同じドキュメントの `id` です。 |

## キー

| キー | 動作 |
|---|---|
| Alt+文字 | リンクされたコントロールにキーボードを移します。文字は `~` で示されたものです |

ラベルをクリックしても同じです。ラベル自身がキーボードを受け取ることはありません。

## 関連項目

- [ライブラリリファレンスの `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)、[StaticText](static-text.md)、[InputLine](input-line.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
