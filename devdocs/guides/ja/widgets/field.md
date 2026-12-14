<!-- source: 42c4982f6bf9 -->
# Field

キャプションとそれが名前を示す行を横に並べ、以前に入力した行をドロップする `▐↓▌` ボタンを付けることもできるものです。[Label](label.md)、[InputLine](input-line.md)、[History](history-list.md) ボタンを 1 行に並べたものです。多くのダイアログは、これで 1 行のテキストを尋ねます。

![ダイアログ内の 2 つのフィールド。1 つ目には履歴ボタンがある](../../en/widgets/shots/field.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

フィールドの高さは 1 行です。`height: 1` は書きません。同じ `history_id` を持つフィールドに入力された行は、そのすべてのフィールドで候補になります。OK は行を記録し、Cancel は記録しません。

## Python で

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` はどちら向きにも中の行 (`field.entry.value`) に届きます。`accept()` で読み取ってください。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `value` | `""` | 行のテキスト (`entry.value` のエイリアス)。 |
| `label_text` | `""` | キャプション。`~A~` の部分を 1 つ含む。 |
| `label_width` | `12` | 行が始まる前にキャプションが占める列数。 |
| `history_id` | `""` | 行を記録する履歴。名前を付けると `▐↓▌` ボタンが表示され、3 列を占める。 |
| `choices` | `[]` | 履歴の代わりにボタンがドロップする固定のリスト。 |
| `key` | `""` | フィールドが編集するものの名前。フィールドに値を設定し、集めるページのためのもの。 |

パーツには id があります: `caption` (`Label`)、`entry` (`InputLine`)、`history` (ボタン)。

## キー

| キー | 動作 |
|---|---|
| Alt+文字 | キーボードを行に移す。文字はキャプションが示すもの |
| Down | 履歴または選択肢をドロップする |

ほかのキーはすべて [InputLine](input-line.md) のものです。

## 関連項目

- [ライブラリリファレンスの `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
