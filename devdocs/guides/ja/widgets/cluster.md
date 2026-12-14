<!-- source: 312ba75240ee -->
# Cluster

[チェックボックス](check-boxes.md)の列と[ラジオボタン](radio-buttons.md)の列に共通する部分で、Turbo Vision の `TCluster` です。自分の項目を描画する [Control](control.md) で、各項目は前にマークの付いたキャプションです。矢印キーで項目間を移動し、すべての項目の文字に応答します。独自の規則を持つ選択を作るにはサブクラス化します。項目のマークが何を表示するか、Space がその項目に何をするかだけが、サブクラスの違いのすべてです。

![5 つのうち 2 つのトッピングを選べるダイアログ。2 つ選ぶと残りが灰色になります](../../en/widgets/shots/cluster.svg)

## マークアップで

Python で書いたサブクラスは、ライブラリのクラスタと同じようにマークアップに置かれ、`items` もそれらと同じように翻訳されます:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

独自のクラスが独立したモジュールになったら、その場所でそれをインポートします (`from myapp.picks import Picks`)。

## Python で

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

残りは基底クラスが行います: 矢印キーは灰色の項目を飛ばし、クリックや文字ではそれを選べず、マークはアプリケーションの外観 (`[X]`、`(•)`、またはボックス) から来ます。項目より高さの低いクラスタは 2 列目に続きます。

型セレクタは階層全体にわたってクラス名で一致するので、`Cluster::item:disabled` は選べない項目をすでに灰色にします。色は自分で与えるもので、ここではダイアログのクラスタの色を使います:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

代わりに `CheckBoxes` をサブクラス化すれば、その外観も継承します。

## サブクラスがオーバーライドするもの

| メソッド | 基底クラスの答え | 決めること |
|---|---|---|
| `chosen(index)` | `False` | 項目がオンかどうか。 |
| `toggle(index)` | 何もしない | Space、クリック、または項目の文字が何をするか。 |
| `mark_index(index)` | 選択されていれば `1`、そうでなければ `0` | 5 つのマーク `[ ]`、`[X]`、`[?]`、`( )`、`(•)` のどれを表示するか。 |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` パーツのスタイルを決める状態。 |
| `item_enabled(index)` | その `enable_mask` のビット | 選択できるかどうか。 |

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | キャプション。それぞれ省略可能な `~letter~` を持ちます。 |
| `value` | `0` | 選択されているもの。その意味はサブクラスが決めます (項目ごとのビット、インデックス)。 |
| `sel` | `0` | キーボードがどの項目にあるか。移動は選択ではありません。 |
| `enable_mask` | `-1` | 項目ごとに 1 ビット。クリアされたビットはその項目を灰色にします。 |
| `tooltips` | `[]` | 項目ごとに 1 つ、`items` と対応します。`""` はクラスタの `tooltip` を使います。 |
| `look` (スタイル) | `auto` | マーク。`auto` はアプリケーションに従い、または名前でセットを指定します。 |

パーツ: `::item`、`::mark`、`::shortcut`。状態は `:selected` (フォーカスがあるときのキーボードの項目) と `:disabled` です。キー: Up/Down で移動、Left/Right で列を移動、Home/End、Space で切り替え。

## 関連項目

- [ライブラリリファレンスの `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- ライブラリにある 2 つ、[CheckBoxes](check-boxes.md) と [RadioButtons](radio-buttons.md)
- 基底クラスの [Control](control.md)
