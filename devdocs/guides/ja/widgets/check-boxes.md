<!-- source: ab11515117ab -->
# CheckBoxes

互いに独立したオン/オフのボックスの列で、Turbo Vision の `TCheckBoxes` にあたります。`value` は 1 つの数値で、項目ごとに 1 ビットを持ちます。そのため、3 つのボックスのうち最初と最後にチェックが入っていれば `0b101` と読めます。[RadioButtons](radio-buttons.md) と同じく [Cluster](cluster.md) です。

![ダイアログ内の 3 つのチェックボックス。最初と最後にチェックが入り、中央は混在状態](../../en/widgets/shots/check-boxes.svg)

## マークアップで

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

チェックの初期値は Python から数値で与えます: `dialog.options.value = 0b101`。

## Python で

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

ビットごとに、またはキャプションで読み戻します:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` はボックスを `[?]` として、オンでもオフでもない状態で表示します。食い違う複数の対象を 1 つのダイアログで扱う場合です。このようなビットは `value` ではオフです。押すとオンに移ります。`tristate` に含まれるビットは、再び `[?]` に戻ることがあります。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | キャプション。それぞれに省略可能な `~A~` の文字を付けられます。 |
| `value` | `0` | チェックの入ったボックス。項目 *i* にビット *i* が対応します。 |
| `mixed` | `0` | `[?]` と表示されるボックス。 |
| `tristate` | `0` | 押したときに `[?]` に戻りうるボックス。 |
| `sel` | `0` | キーボードがある項目。移動してもチェックは変わりません。 |
| `enable_mask` | `-1` | 変更できる項目。項目ごとに 1 ビットで、クリアされたビットの項目はグレー表示になります。 |
| `tooltips` | `[]` | 各項目のツールチップ。`items` と対応します。 |
| `checked` | | チェックの入った項目のキャプション。`~` 記号は除かれます (読み取り専用)。 |

`height` に収まらない行は次の列に続きます。マークはアプリケーションの `--marks` (`[X]`、`[■]`...) またはスタイルプロパティ `look` に従います。

## キー

| キー | 動作 |
|---|---|
| Up, Down, Home, End | 項目間を移動します |
| Left, Right | 列が複数あるとき、次の列に移ります |
| Space | 項目のチェックを入れる、または外します |
| Alt+文字, 文字 | キャプションでその文字が強調されている項目のチェックを入れる、または外します |

クリックするとポインタの下の項目のチェックが切り替わります。

## 関連項目

- [ライブラリリファレンスの `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
