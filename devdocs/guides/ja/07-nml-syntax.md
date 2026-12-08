<!-- source: a4f4642c6a46 -->
# `.nml` 言語

`.nml` ドキュメントは 1 つのウィジェットクラスを宣言します。そのプロパティ、子とその配置、そしてイベントへの 1 行の反応です。ビルドがそれを Python に変換します ([コンポーネント](08-components.md)を参照)。構文は Kivy と同じくインデントに基づき、モデルは QML と同じく、プロパティ値が常に最新に保たれる式であるウィジェットのツリーです。

## ドキュメント全体

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

上から順に、Python のインポート、`#:` ドキュメントコメント、クラスとその基底を名指すルートブロック、宣言されたプロパティ、基底が宣言するプロパティを設定する 3 行、そしてそれぞれが独自のブロックである 3 つの子です。

## 字句規則

- ブロックはスペースによるインデントで作ります。タブはエラーです。
- `:` で終わり、その後に何もない行はブロックを開きます。
- 論理行は、Python と同じく括弧が開いている間だけ続きます。
- `#` がコメントを始めるのは、スペース、行末、`:` のいずれかが続くときだけです。したがって `style:` ブロックの中の `#1e1e2e` は色です。
- 宣言、プロパティ行、子のすぐ上にある `#:` 行はそのドキュメントです。ジェネレータはそれを書き出す Python にコピーします。

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## インポートとルートブロック

ドキュメントは通常の Python の `from ... import ...` 行で型を名指しし、その行は生成されるモジュールにそのままコピーされます。`import *` と `from __future__` は拒否されます。

ルートブロックの見出しはクラスを名指しします。`Name(Base):` はインポートしたクラスから派生し、単独の `Name:` は [`Widget`](../../reference/navkit/widget.md#widget) から派生します。

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- ルートブロックは `id` を取りません。どの式の中でも `root` です。
- `Banner(Widget):` ではなく、単独の `Banner:` と書いてください。名指しする基底はインポートされていなければなりません。
- 子の型は引数なしで構築できなければなりません。子ブロックは `Type(parent=self)` にコンパイルされます。

## 子と id

ブロックの中の大文字で始まる見出しは子ウィジェットです。`id` を付けるとそれはルートの属性になり、ドキュメント内のすべての式と Python の半分から参照できます。

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id はドキュメント内で一意でなければならず、ルートのプロパティを隠してはなりません (`name` は `Widget.name` なので拒否されます)。
- Python では、子は `prompt.query` です。

## プロパティ行

`name: expression` はプロパティを設定します。リアクティブなものを何か読む式は**バインディング**になり、読んだものが変わるたびに評価し直されます。

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

式の中の名前は次の順に解決されます。

| 名前 | 意味 |
|---|---|
| `self` | その行があるウィジェット |
| `parent` | そのウィジェットの親 |
| `root` | ドキュメントが宣言するコンポーネント |
| ウィジェット自身のプロパティ (`width`、`text`) | そのプロパティ |
| `id` | ルートのその子 |
| それ以外 | グローバル: 組み込みまたはインポート |

単独の名前はまずウィジェット自身のプロパティを意味します。`Label` の下では、`id: text` があっても `text` はラベルのキャプションです。子を参照するには `root.text` と書きます。

リアクティブなものを何も読まない行は単純な代入です (`width: 11`)。インポートしたモジュールやオブジェクトを読む行 (`SETTINGS.interface.clock`) は、それが変わり得るのでバインドされます。

## 一度だけ設定する: `name = expression`

`:` の代わりに `=` を使うと、式はウィジェットの構築中に一度だけ評価され、結果が代入されます。ウィジェット自身が後から変えるプロパティ (パネルのパス、ウィンドウの矩形) に使います。バインディングではそれが禁じられるからです。

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

有効なバインディングの上に代入すると例外を送出するので、ナビゲーションなどで値を変えていくプロパティはバインドしてはなりません。

## 宣言

5 つのディレクティブ行が、ルートのクラスに対して宣言を行います。いずれもルートブロックの行です。

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` の値は式で、型は既定値から推論されます。
- `style_property` の値は Python ではなくスタイルシートの値です: `auto | none`、`0`、`true`。
- `alias` の対象は `id.attribute` で、1 階層だけです。エイリアスを通して代入されたバインディングは、エイリアスを持つウィジェットに対して評価されます。
- `class` は基底がすでに持つ属性を名指ししなければならず、その値に使えるのはインポートだけです。
- `event Submitted` はクラスに `emits` の項目とハンドラ名 `on_submitted` を与えます。Python の半分が送出するイベントは代わりに Python で宣言し、両方で宣言することはありません。

## ハンドラ

ウィジェット上の `on_<event>: statement` は 1 行のハンドラです。唯一の引数は `event` で、常にイベントを消費します。`await` を使えます。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- 行で処理できるのは、ウィジェットのクラスが送出するイベントだけです (`Button` は `ClickEvent` を送出するので `on_click`)。
- 1 文より長いものは Python の半分のメソッドにし、行からそれを呼びます。
- ハンドラからダイアログを開始するには、それを `spawn` に渡します: `on_click: root.spawn(root.edit_link())`。ハンドラの中でダイアログを await してはいけません。

`id` を持つ子には、そのクラスが送出するイベントごとに `on_<id>_<event>` メソッドもできます。生成されたものは何もしないので、Python の半分でオーバーライドします。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

その子に明示的な `on_click:` 行を書くと、`on_browse_click` の経路はそれに置き換わります。

## 子のインライン形式

子の見出しには、プロパティをキーワード引数として書けます。それぞれが対応するプロパティ行になるので、結果はブロック形式と同じです。その後に本体を続けることもできます。

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

見出しに書けないもの: `id=`、`on_*=`、そしてブロック (`style`、`keys`、`anchors`、`when`)。ルートブロックにはインライン形式はありません。

## `style:`

どのウィジェットにも書ける `style:` ブロックは、そのウィジェットだけに対するスタイルシートの宣言の集まりです。ビルド時に検査され、`$variables` はプログラムの実行時に解決されます。[スタイルシート](06-stylesheets.md)を参照してください。

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

ルートでのみ使えます。コンポーネントのキーテーブルで、キー指定からコマンドへの対応です。

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` は連続キー (chord) で、2 つのキーを順に押します。[イベント、コマンド、キー](05-events-commands-keys.md)を参照してください。

## `commands:`

ルートでのみ使えます。このコンポーネントが処理するコマンドで、それぞれ 1 文です。コマンドの下の `enabled:` 行と `checked:` 行は、いつ実行できるか、メニューがチェックマークを付けるかどうかを指定します。

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

各行は、コマンドが届けられるメソッド (`on_zoom_window`、`on_clear`) にコンパイルされます。2 文以上を必要とするハンドラや、コマンドを断らなければならないハンドラは Python に残します。

## `anchors:`

ウィジェットの位置を辺で指定します。ビルドがそれを `x`/`y`/`width`/`height` のバインディングに変換します。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| キー | 意味 |
|---|---|
| `left`、`top` | 親の開始側の辺からの内側の距離 |
| `right`、`bottom` | 親の終了側の辺からの内側の距離。単独ではウィジェットはサイズを保ちます |
| `after: id + gap`、`below: id + gap` | 兄弟の終了側の辺からその分だけ先 |
| `before: id + gap`、`above: id + gap` | 兄弟の開始側の辺からその分だけ手前 |
| 1 つの軸の開始側と終了側 | その間に引き伸ばす |
| `fill: N` | 4 辺すべての内側の距離 |
| `center: horizontal`、`vertical`、`both` | 親の中央に置く |

アンカーで指定した辺をプロパティ行でも書くことはできません。レイアウトの子はレイアウトが配置するので、アンカーを取りません。

## `when` ブロック

`when CONDITION:` は、条件が成り立つ間ウィジェット自身のものに置き換わるプロパティ行 (と最大 1 つの `anchors:` ブロック) を持ちます。置き換える各行は、その外側にも書いておかなければなりません。

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

`when` ブロックが複数ある場合は、条件が成り立つ最初のものが勝ちます。

## 予約名

- `self`、`root`、`parent`、`event` はどの式でも意味を持ちます。id、プロパティ、インポートでこれらの名前を使うことはできません。
- `when` はキーワードです。プロパティや id にこの名前を付けることはできません。
- ジェネレータが自分のために書くものはすべて `_` で始まるので、それ以外の名前は自由に使えます。

## キャプションは翻訳される

`text`、`title`、`label_text`、`items`、`prompt` に与えた文字列リテラルは自動的に翻訳され、言語の変更に追従します。他のプロパティの文字列 (`key:`、`history_id:`) は名前なので、書いたとおりに残ります。[翻訳と右から左へ書くテキスト](13-i18n.md)を参照してください。
