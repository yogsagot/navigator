<!-- source: c05477d6bb32 -->
# Button

押すことのできる箱で、中央にキャプションがあり、半ブロックの影が付きます。DOS Navigator が描く Turbo Vision の `TButton` です。`►` と `◄` は Enter で押されるボタンを示します。押されると、自分の `command` を要求するか、クリックを発行します。

![フィールドの横にある Browse ボタンと、その下の OK と Cancel があるダイアログ](../../en/widgets/shots/button.svg)

## マークアップで

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

ボタンの高さは 2 行 (表面と影) で、幅は表面より 1 桁広くなります。`on_click:` は 1 行のハンドラです。その行がない場合、`id` を持つ子のクリックは Python の半分に `on_<id>_click` として届きます。

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python で

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

クリックを発行する代わりにコマンドを実行するボタンは、それを `command=` として受け取ります。コマンドのクラスまたはインスタンスで、キーやメニュー項目が要求するのと同じように要求されます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `text` | `""` | キャプション。押すための文字を `~A~` の 1 か所で示します。 |
| `default` | `False` | ダイアログのどこからでも Enter でこのボタンが押されるかどうか。ダイアログに 1 つだけです。 |
| `command` | `None` | 押されたときに要求するコマンドのクラスまたはインスタンス。`None` の場合は代わりにクリックを発行します。 |
| `flat` | `False` | 影なしで描かれ、表面が矩形全体を埋めます。行の横に置く 1 行の小さなボタンに使います。 |
| `down` | `False` | 押された状態で描かれるかどうか。マウスや Space で押さえられている間です。 |

## イベントとキー

| イベント | いつ |
|---|---|
| `ClickEvent` (`on_click`) | Enter、Space、自身の Alt+文字、またはクリックで押され、`command` を持たないとき |

| キー | 動作 |
|---|---|
| Enter, Space | 押します。Space は離したときにクリックします |
| Alt+文字 | ダイアログのどこからでもキーボードを受け取り、押します |
| Left, Up, Right, Down | 行内の隣のボタンにキーボードを移します |

クリックは、マウスボタンがその上で離されたときに起こります。ツールチップには、それを押すキーが表示されます。

## 関連項目

- [ライブラリリファレンスの `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)、[Dialog](dialog.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)、[イベント、コマンド、キー](../05-events-commands-keys.md)
