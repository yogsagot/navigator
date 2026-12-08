<!-- source: 6b5688c2e2ed -->
# ダイアログとコントロール

ダイアログは [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) です。枠付きで画面中央に表示されるモーダルなボックスで、ボタンの列と応答を持ちます。このページでは、ダイアログを作り、実行し、その応答を読み取ります。

## マークアップで書くダイアログ

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` がボックスの大きさを決めます。中央への配置は基底クラスが行います。
- `buttons:` 行がなければ、ダイアログは下端に OK と 取消 を表示します。
- Tab はツリー順にコントロールを巡り、ダイアログ自身のボタンは最後になります。Alt+文字キーは、その文字をキャプションで `~` で示しているコントロールに移ります。

## コントロール

| コントロール | 保持するもの |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`。`wrap: True` で折り返す。フォーカスは受けない |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` の文字で `link` にフォーカスを移すキャプション |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | 1 行のテキスト、`value`。`password: True` で `*` を表示 |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`、`InputLine` と省略可能な履歴ボタンを 1 行に並べたもの。`value`、`label_text`、`label_width`、`history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`。`value` はビット集合で、項目 *i* がビット *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`。`value` は選ばれた項目の番号 |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`、`default`、`command`。`ClickEvent` を発行する |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` と `cursor` |

1 行のコントロール (`Label`、`InputLine`、`Field`、`StaticText`) は既定で高さ 1 行です。これらに `height: 1` は書かないでください。

### 履歴

`Field` に `history_id` を指定すると `▐↓▌` ボタンが付き、同じ id のフィールドにこれまで入力された行の一覧を開きます。OK はその行を記録し、取消 は記録しません。id はダイアログ間で共有される単なる文字列です。

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

履歴の代わりに固定の一覧を使うには、Python からフィールドの `choices` を設定します (`self.target.choices = ["/", "/tmp"]`)。

## ボタン

`buttons:` はダイアログが表示するボタンの列を選びます。

| `buttons` | 列 | 応答 |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (既定) | OK、取消 | `accept()`、`None` |
| `"ok-cancel-help"` | OK、取消、ヘルプ | 上と同じ |
| `"yes-no"` | はい、いいえ | `True`、`False`。Esc は `None` |
| `"yes-no-cancel"` | はい、いいえ、取消 | `True`、`False`、`None` |
| `"none"` | なし | ダイアログ自身のボタンが返すもの |

それ以外のボタンを使うには、`buttons: "none"` と書き、独自のボタンを [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) に置いて `buttons_row` に並べます。こうするとタブ順で最後になります。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` のボタンは、フォーカスがどこにあっても Enter で押されます。
- `command:` を指定したボタンは、クリックを発行する代わりに、そのキーと同じようにコマンドを要求します。
- `prompt` はボタンの上のメッセージで、空でない間だけ表示されます。

## ダイアログの実行

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) はダイアログを表示し、閉じられたときにその応答を返します。**ハンドラはダイアログを開始して戻ります。決して await しません。** ハンドラは、ダイアログを描画するはずのループを占有しているからです。そうしようとすると `execute()` は例外を送出します。

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

メッセージボックスには専用のドキュメントは要りません。

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Python で作るダイアログをヘッドレスで実行する

マークアップをまったく使わなくても同じことができます。ダイアログの子は、与えられたジオメトリをそのまま保ちます。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## 検証

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) は、OK がダイアログを閉じる前に呼ばれます。False を返すと、ユーザーが入力した内容を残したままダイアログは開いたままになります。理由は自分で伝えてください。

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

閉じる前 (Esc、閉じるアイコン、外側のクリック) に確認するのは [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) と [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) で、ウィンドウが持つものと同じ組です ([ウィンドウとメニュー](10-windows-and-menus.md#閉じる前の確認) を参照)。

Python からは、[`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) がダイアログをその応答で閉じます。

## 4 つの規則

- **ハンドラはダイアログを開始するだけで、待ちません。** `self.spawn(self.work())` とし、`work` の中で `await dialog.execute()` します。
- **ダイアログのジオメトリはバインドされています。** `width`/`height` ではなく `modal_width`/`modal_height` を設定してください。リテラルの大きさはダイアログの表示時に全画面で上書きされ、基底クラスのバインディングに代入すると例外が送出されます。
- **派生ダイアログのコントロールは、ツリー上で基底クラスのボタンより後に来ます。** `Dialog` は自身のボタンをタブ順の最後に移します。独自のボタンを持つダイアログはそれを `buttons_row` に並べます。
- **エフェクトは `__init__` ではなく `mounted()` に置きます。** ダイアログは閉じるときに取り除かれ、そのときエフェクトが破棄されるからです。

## レイアウト

レイアウトは子を配置します。子は `x`/`y`/`anchors` を取りません。各子はスタイルのヒントで領域を求めます。`basis` (セル数)、`grow` (残りの領域の取り分、既定は 1) です。

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`、`VerticalLayout`、`GridLayout`、`DockLayout`、`StackLayout` は `navml/widgets/layout/` にあります。
