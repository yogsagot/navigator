<!-- source: 80b88576cd08 -->
# ウィジェット

[`Widget`](../../reference/navkit/widget.md#widget) はツリーの中の長方形です。自分のセルを描画し、キーボードを受け取ることができ、自分に向けられたマウスイベントを受け取ります。パネルの行の枠からデスクトップ全体まで、画面上のものはすべてウィジェットです。

## ジオメトリ

`x`、`y`、`width`、`height` はリアクティブで、**親からの相対値**です。ルートは画面の原点にあります。

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

アプリケーションはサイズ変更のたびにルートの [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) を呼びます。既定では、ウィジェットは領域全体を占めてそれを子に渡し、バインディングを持つ辺は避けます。そのため、**Python から配置するウィジェットは辺を代入せずにバインドします**。そうしないと、最初のレイアウトで親と同じ大きさになってしまいます:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)、[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent)、[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) は[バインディング](04-reactive.md)の省略形です。それ以外の形は自分で書く `bind()` になります:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

マークアップでは、ジオメトリはプロパティと `anchors:` で書き、そのすべてがバインドされます。

## 描画

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) はウィジェットを描画しますが、その子は描画しません。[`Surface`](../../reference/navkit/screen.md#surface) はちょうどウィジェットを覆うので、`0, 0` から描画してください。外側には届きません。

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) は長方形を塗りつぶします。
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) は 1 つの文字列を描画し、使ったセル数を返します。
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) は 1 つの文字列を複数のスタイルで描画します。スタイルは `(text, style)` のペアで与えます。
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) は枠を描きます。

**テキストは `draw_text`/`draw_runs` で描画し、決して 1 セルずつ描画しないでください。** これらはヘブライ語とアラビア語、全角文字、結合文字をレイアウトし、右から左の画面では左右を反転します。強調表示された文字を含むキャプションは、1 回の `draw_runs` 呼び出しで描きます:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

色はスタイルシートから来ます。ウィジェット自体には `self.style`、ウィジェットが描画する名前付きのパーツには `self.part_style("row", selected=True)` を使います ([スタイルシート](06-stylesheets.md)を参照)。[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) は子の上に描画するもので、一番上に置く必要がある装飾に使います。

## ツリー

[`add(child)`](../../reference/navkit/widget.md#widgetadd) は子を末尾に追加してそれを返します。最後の子が一番上になります。[`remove(child)`](../../reference/navkit/widget.md#widgetremove) は子とその下にあるすべてを切り離します。`parent` と `children` は名前のとおりです。

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

子にはコンストラクタで親を与えることもできます: `Label(parent=dialog)`。

## ライフサイクル: `mounted()` と `unmounting()`

ウィジェットは、アプリケーションのツリーの中にある間*マウント*されています ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))。[`mounted()`](../../reference/navkit/widget.md#widgetmounted) はツリーに加わったときに呼ばれ (親が先)、[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) は離れる直前に呼ばれます (子が先)。どちらも普通の同期メソッドです。

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

エフェクトも `mounted()` で作成します。`remove()` がそれらを破棄します ([リアクティブな値](04-reactive.md)を参照)。

## フォーカス

キーは [`Application.focused`](../../reference/navkit/application.md#applicationfocused) に届きます。キーを受け取りたいウィジェットは `can_focus = True` を設定し、[`focus()`](../../reference/navkit/widget.md#widgetfocus) でキーボードを取ります。[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) はタブ順 (ツリー順に並んだ、表示中でフォーカス可能なウィジェット) に沿って移動します。

キーはまずフォーカスされたウィジェットに届き、次にその祖先へ順に渡され、どれかのハンドラが `True` を返すまで続きます。何もフォーカスされていなければ、キーはルートにだけ届きます。

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` は `__init__` かマークアップで設定し、決して普通のクラス属性にしないでください。そうするとリアクティブな属性を覆い隠してしまいます。

## キーとマウス

`on_key` は [`KeyEvent`](../../reference/navkit/events.md#keyevent) を受け取ります。`name` はキー全体 (`"ctrl+shift+f6"`)、`matches()` は指定と比較し、`char` は入力されたテキスト、`is_printable` はそれを挿入すべきかどうかを示します。

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` は **ウィジェット自身の座標** での [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) を受け取ります。移動やホイールを含むすべてのマウス報告がこれで届くので、`action` と `button` を確認してください。ダブルクリックは押下の後に `DoubleClickEvent` (`on_double_click`) として届き、貼り付けは `PasteEvent` (`on_paste`) として届き、キーと同じようにフォーカスパスに渡されます。

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

長い `on_key` よりも、コマンドに割り当てたキーのほうが適した手段です。[イベント、コマンド、キー](05-events-commands-keys.md)を参照してください。

## モーダルウィジェットとオーバーレイ

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) はウィジェットをルートの最後の子として、すべての上に追加します。`modal = True` のウィジェットは、マウントされている間すべての入力を受け取ります。フォーカスはその中にとどまり、外側のクリックはどこにも届かず、アプリケーション自身のキーテーブルは身を引きます。それを取り除くとフォーカスが元に戻ります。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

ダイアログ、ウィンドウ、メニューはこの上に作られています。navml の `Dialog.execute()` は自分をオーバーレイし、閉じたときに答えを返します ([ダイアログとコントロール](09-dialogs-and-controls.md))。ここでのポップアップと同じ理由で、ダイアログのジオメトリはバインドしなければなりません。

## カーソル

端末のカーソルは、フォーカスパス上のウィジェットが要求した場所にだけ表示されます。[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) はウィジェット自身の座標で `(x, y)` を、または `None` を返します。カーソルの形は [`caret`](../../reference/navkit/widget.md#widgetcaret) スタイルプロパティで決まります。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
