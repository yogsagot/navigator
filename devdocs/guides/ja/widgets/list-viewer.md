<!-- source: 5b7e60cc24ee -->
# ListViewer

独自の枠の中にある、カーソル付きのスクロールするリストで、Turbo Vision の `TListViewer` にあたります。行は自分で描画するので、行は任意の値であり、ウィジェットではありません。リストが行数より長くなると、右の枠にスクロールバーが現れます。[TreeView](tree-view.md)、[FileList](file-list.md)、[HistoryList](history-list.md) はこの種のリストです。

![ダイアログ内のカラースキームの一覧。カーソルは "nord" にある](../../en/widgets/shots/list-viewer.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

ダイアログの中では、DOS Navigator と同じく、リストは独自の枠なしにします (`framed: False`)。ダイアログの枠で十分で、スクロールバーは最後の列を使います。`items` と `cursor` は初期値を与えるだけで、バインドはしません。カーソルはリスト自身が動かします。また、リストは変更として扱われるために、その場で変更せず置き換えます (`schemes.items = [*schemes.items, "ember"]`)。

## Python で

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` はカーソル位置の項目 (`schemes.selected == "nord"`) で、空のリストでは `None` です。

行に何を表示するか、枠のキャプション、Enter の意味は、オーバーライドするメソッドです。

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | 一覧するもの。初期値を与えるだけでバインドはしない。変えるときは置き換える。 |
| `cursor` | `0` | カーソルのある行。初期値を与えるだけでバインドはしない。 |
| `scroll` | `0` | 表示される最初の行。カーソルに自動で追従する。 |
| `header` | `0` | 上の枠の下に固定しておく行数。列見出し用。 |
| `framed` | `True` | リストが独自の枠を描くかどうか。オフならスクロールバーが最後の列を使う。 |
| `tooltips` | `[]` | 項目ごとのツールチップ。項目と同じ順。 |
| `page_keys` | `True` | PgUp と PgDn でリストをページ送りするかどうか。オフならキーは外側 (タブビュー) へ渡る。 |
| `error` | `None` | 行の代わりに表示するメッセージ。 |

カーソル行は、リストがキーボードを持っている間だけ表示されます。

## キー

| キー | 動作 |
|---|---|
| Up, Down | 前または次の行 |
| PgUp, PgDn | 1 ページ上または下 |
| Home, End | 最初または最後の行 |
| Enter | `choose()`。サブクラスが定めるまでは何もしない |

クリックでカーソルが移動し、ボタンを押したままにするとカーソルをドラッグでき、端を越えるとスクロールします。ダブルクリックは `choose()` で、ホイールは 3 行ずつスクロールします。

## 関連項目

- [ライブラリリファレンスの `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
