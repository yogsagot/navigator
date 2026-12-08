<!-- source: 720aa5a61f92 -->
# イベント、コマンド、キー

入力はフォーカスのあるウィジェットまで下りていき、ウィジェット自身のイベントはそこから上へ上っていきます。コマンドとは、キーボードがどこにあっても、キー、メニュー、ボタンのいずれかでユーザが求めるイベントです。

## イベントとそのハンドラ

[`Event`](../../reference/navkit/events.md#event) は frozen な dataclass です。ハンドラの名前はクラス名から導かれます。`Event` を取り除き、残りをスネークケースにし、先頭に `on_` を付けます。

| イベント | ハンドラ |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (独自のもの) | `on_click` |
| `MakeDirectory` (コマンド) | `on_make_directory` |

ハンドラはすべて `async def` で、イベントを処理したときに `True` を返します。

## 独自のイベントを送出する

イベントを宣言し、ウィジェットの `emits` に挙げ、[`emit()`](../../reference/navkit/widget.md#widgetemit) で送出します。イベントはまずウィジェット自身に、次に祖先の一つひとつに、最後にアプリケーションに届き、`True` を返した最初のハンドラで止まります。

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

マークアップでは、子のイベントを id によってメソッドに結び付けます。`on_<id>_<event>` です ([`.nml` 言語](07-nml-syntax.md)を参照)。

## コマンド

[`Command`](../../reference/navkit/commands.md#command) は、メニューとキーバーのための `title` を持つイベントです。フォーカスのあるウィジェットから外側へ向かって送出されるので、どのウィジェットがキーをバインドしたかにかかわらず、**ハンドラを持ついちばん近いウィジェットがそれを実行します**。

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## キーテーブル

ウィジェットの `keys` はキー指定をコマンドに対応付けます。キーがフォーカスパス上のウィジェットに届くと、その `on_key` より先にテーブルが引かれます。テーブルはクラス階層に沿ってマージされ、サブクラスのバインディングが優先されます。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **キー指定**は小文字で書き、修飾キーは `ctrl+alt+shift+super` の順です。スペースは `space`、`+` は `plus` です。連続キー (chord) は空白で区切ったキーの並びです: `"ctrl+k b"`。どのキーにも一致し得ない指定は、クラスの作成時に拒否されます。
- **誰も処理しないコマンドは無効**になり、無効なコマンドのキーはバインドされていないかのように素通りします。
- **いちばん近いハンドラが決めます。** [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) をオーバーライドして、実行できない理由を返します (灰色表示のメニュー項目やキーバー項目がそれをツールチップとして表示します)。[`enables()`](../../reference/navkit/widget.md#widgetenables) は `not refusal(...)` です。
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) はトグルに対して `True`/`False` を返し、メニューはそれをチェックマークとして表示します。それ以外には `None` を返します。
- これらはリアクティブな状態から読み取ってください。メニューとキーバーは毎フレームこれらを問い合わせます。

マークアップでは、テーブルはルートの `keys:` ブロックです。

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## アプリケーションのテーブル

`Application.keys` はどのウィジェットよりも先に参照され、どこでも効かなければならないキーのためのものです。**モーダルが開いている間は脇に退きます**。アプリケーション自身の `on_key` は、このテーブルの後、ウィジェットより前にキーを受け取ります。

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## コードからコマンドを実行する

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) は、キーが押されたかのようにコマンドを求めます。メニュー項目とキーバーのボタンはこれを呼びます。[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) と [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) は、メニューが表示に必要とすることに答えます。

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## キーバー

Navigator のキーバーはバインディングから読み取られます。[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) は、いまキーボードがある場所からコマンドを求めるすべてのキーで、近いものから順に並びます。[`key_label()`](../../reference/navkit/commands.md#key_label) はキーを表示用に綴り、[`key_for()`](../../reference/navkit/commands.md#key_for) はコマンドを実行するキーを見つけます。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

したがって、キーバーには *F3 View* が通常どおり、*F4 Edit* が灰色で表示されます。ウィジェットがテーブルなしで受け取るキー (リストの Space、モードの矢印キー) は、[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) が `(label, caption)` の組としてキーバーに提示します。キーのヒントはすべてキーバーに置くもので、ウィンドウの枠には決して置きません。
