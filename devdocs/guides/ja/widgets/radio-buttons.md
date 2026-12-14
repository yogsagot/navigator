<!-- source: 6d035ea79436 -->
# RadioButtons

選択肢の列で、そのうちちょうど 1 つが選ばれます。Turbo Vision の `TRadioButtons` にあたります。`value` は選ばれた項目のインデックスです。[Cluster](cluster.md) の一種で、[CheckBoxes](check-boxes.md) も同様です。

![ダイアログ内の 3 つのラジオボタン。2 番目が選ばれている](../../en/widgets/shots/radio-buttons.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python で

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

答えはインデックスとしても、そのキャプションとしても読めます。

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | キャプション。それぞれに `~A~` の文字を付けられる。 |
| `value` | `0` | 選ばれた項目のインデックス。 |
| `sel` | `0` | キーボードのある項目。ここではそれを動かすと項目も選ばれる。 |
| `enable_mask` | `-1` | 選べる項目。1 項目につき 1 ビットで、クリアしたビットの項目は灰色になる。 |
| `tooltips` | `[]` | 各項目のツールチップ。`items` と対応する。 |
| `choice` | | 選ばれたキャプション。`~` の印は除く (読み取り専用)。 |

`height` に収まらない行は次の列に続きます。

## キー

| キー | 動作 |
|---|---|
| Up, Down, Home, End | 移動し、移動先の項目を選ぶ |
| Left, Right | 列が複数あるとき、隣の列 |
| Space | 項目を選ぶ |
| Alt+文字、文字 | キャプションでその文字を示している項目を選ぶ |

クリックはポインタの下の項目を選びます。

## 関連項目

- [ライブラリリファレンスの `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
