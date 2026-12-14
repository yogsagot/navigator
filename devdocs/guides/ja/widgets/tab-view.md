<!-- source: 3fe14bd186e9 -->
# TabView

タブの列の後ろに並ぶページで、一度に 1 ページだけを表示します。いくつかの設定グループを持つダイアログに使います。子はすべてページで、そのタブにはページの `title` がキャプションとして付きます。`TabPage` はそれ以上の機能を持たないページで、タイトル付きのコンテナであり、その中のコントロールはダイアログの id を保ちます。

![3 つのタブを持つダイアログ。General ページを表示している](../../en/widgets/shots/tab-view.svg)

## マークアップで

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

ページの最初の行はタブのベースラインです。最初の行が枠であるダイアログと同じく、コントロールは `y: 1` 以降に配置します。どのページにあっても、id はすべてダイアログのものです (`dialog.temp.value`)。

## Python で

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

どんなウィジェットもページにできます。`title` プロパティを持つ独自のコンポーネントも `TabPage` と同じように働きます。ページは `tabs.select(index)` で切り替え、`current` に代入してはいけません。`select` はほかのページを隠し、キーボードも移します。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `current` | `0` | 表示中のページのインデックス。`select()` で変更する。 |
| `side` | `"top"` | `top`: ページの上に枠付きのタブ。`left`: ページの横にタブの列。`simple`: 罫線の上に飾りのないキャプション。 |
| `tooltips` | `[]` | 各タブのツールチップ。ページと対応する。 |
| `joins_frame` | `False` | ストリップの両端を親の枠の上に置き、T 字で接続するかどうか。 |
| `TabPage.title` | `""` | ページのタブのキャプション。 |

スタイルプロパティ: タブとベースラインの `border` (`single`)。パーツは `::tab`、`::selected`、`::arrow`、`::current` です。

| メソッド | 動作 |
|---|---|
| `select(index)` | ページ *index* だけを表示し、キーボードを渡す |
| `pages` | ページ。タブの順 |
| `page_of(widget)` | ウィジェットのあるページ |

## キー

| キー | 動作 |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | ページ上のどこからでも、次または前のページ (Ctrl+Tab、Ctrl+Shift+Tab でも) |
| PgDn, PgUp | 同じ。ただしキーボードのあるコントロールがそれらのキーを使う場合は除く |
| Left, Right, Home, End | ストリップにキーボードがあるとき: 別のタブ |
| Tab | ストリップからページへ。そのページで最後にキーボードがあった場所に移る |

ストリップはダイアログの Tab 順で最後、ボタンの後に来ます。タブをクリックするとそのタブが選択されます。収まらないタブは `←` と `→` の間でスクロールします。

## 関連項目

- [ライブラリリファレンスの `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [ライブラリリファレンスの `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
