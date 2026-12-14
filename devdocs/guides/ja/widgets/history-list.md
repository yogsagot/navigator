<!-- source: 712ab3f62a2c -->
# HistoryList

以前に入力した行のリストで、入力行の横にある `▐↓▌` ボタンによってその行の上にドロップされます。Turbo Vision の `THistory` と `THistoryWindow` にあたります。配置するのはボタン、つまり `History` で、それが開くのがリスト、つまり `HistoryList` です。同じ `history_id` を指定したボタンはすべて 1 つのリストを共有し、そのリストはセッションをまたいでデータベースに保存されます。

![行の上に履歴をドロップした「Find」ダイアログ。カーソルは 2 番目の項目にある](../../en/widgets/shots/history-list.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

ボタンは行の直後に置き、`link` で行を指定します。[Field](field.md) は、キャプション、行、このボタンを 1 つにしたものです。フィールドに `history_id: "find"` を書くだけで済みます。

## Python で

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` は、すべてのボタンが使うストアです。`add(id, text)` は行を先頭に置き (リストは新しいものから 20 行を保持します)、`entries(id)` は 1 つのリストを読み返し、`remove` と `clear` は忘れさせます。図のリストは、行で Down を押したときと同じように `History.open()` でドロップしたものです。最初に行自身の `on_key` を記録したので、リストは 2 番目の項目、つまりその 1 つ前の項目で開いています。

入力したものを覚えさせるために、ほかに何かする必要はありません。ダイアログを確定すると、履歴を持つすべての行が記録され、取り消すと何も記録されません。自分で行うには `button.record()` を呼び出します。

### 代わりに固定のリスト

`choices` を与えたボタンは、履歴の代わりにそれをドロップします。プログラムが渡すリストで、たとえばファイルの所有者にできるユーザーなどです。何も記録せず、行にすでにある項目で開き、文字を入力するとリストを検索します。

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## プロパティ

ボタンである `History`:

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `link` | `None` | テキストを記録し、置き換える [InputLine](input-line.md)。 |
| `history_id` | `""` | どのリストか。同じ id を指定したボタンはすべてそれを共有する。 |
| `choices` | `[]` | 空でないとき、履歴の代わりにドロップする固定のリスト。 |

`store` はボタンが読む `HistoryStore` で、プログラムが別のものを渡さない限り `HISTORY` です。ボタンがドロップする `HistoryList` は、行より左右それぞれ 1 列広く、高さ 8 行の [ListViewer](list-viewer.md) で、ダイアログの範囲で切り取られます。

## イベントとキー

| キー | 動作 |
|---|---|
| 行での Down、または `▐↓▌` のクリック | 行を記録し、リストをドロップする |
| Enter、ダブルクリック | 項目を行に入れ、全体を選択する。文字を入力するとそれが置き換わる |
| Esc | リストを閉じる。行は元のまま |
| Del | カーソル下の項目を忘れる (履歴のみ) |
| 文字の入力 | `choices` のリストを検索する: そのように始まる最初の項目 |

## 関連項目

- [ライブラリリファレンスの `History` と `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [データベース](../12-database.md)
