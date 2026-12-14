<!-- source: 0c7682ce2495 -->
# OptionStrip

ウィンドウのオプションを並べた行で、それぞれは角かっこで囲んだ短いラベルです。オンの間は強調表示され、クリックで切り替わります。エディタとビューアの下枠にあるもの (`═[↩]═[¶]═`) がそれです。各項目はコマンドです。強調表示されるかどうかはコマンドの `checks` の答え、グレー表示されるかどうかは `enables` の答えなので、ストリップとメニューが食い違うことはありません。

![下枠にオプションストリップを持つウィンドウ。Wrap は強調表示され、Hidden はされていない](../../en/widgets/shots/option-strip.svg)

## マークアップで

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

項目は `OptionItem` で、そのラベルは呼び出し可能オブジェクトなので、手書きの半分からコンストラクタの後に与えます: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`。

## Python で

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

ストリップは項目だけを描画し、その間には何も描画しないので、枠の上では枠自身の線が透けて見えます。色は置かれている場所のものを使います。ライブラリのスタイルシートには強調表示された項目をほかと区別する規則がないので、置く場所で規則を与えてください。

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (ウィンドウのキー) と `[Wrap]` のクリックは同じコマンドを実行し、ストリップは同じ答えから強調表示されます。ストリップに何かを伝える必要はありません。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `()` | 左から右へ並ぶ `OptionItem`。置き換えるもので、その場で変更しない。 |
| `target` | `None` | 誰のオプションか: クリックのコマンドが出発するウィジェットで、その `checks` と `enables` が答える。 |
| `room` | `0` | 使える列数。はみ出す項目は、最後のものから省かれる。 |
| `used_width` | 算出値 | 表示される項目が占める幅。`width` をこれにバインドする。 |

`OptionItem(command, label, lit=None, tooltip=None)`:

| フィールド | 説明 |
|---|---|
| `command` | クリックで実行するコマンド。クラスまたはインスタンス。 |
| `label` | 角かっこの間のテキストを返す呼び出し可能オブジェクト。`""` を返すと、その項目は当面省かれる。 |
| `lit` | コマンドの `checks` を上書きする呼び出し可能オブジェクト。切り替えではなく値に応じて強調表示するためのもの。 |
| `tooltip` | 項目が何かを返す呼び出し可能オブジェクト。そのコマンドに割り当てられたキーが後ろに付け加えられる。 |

`option_label(word, (unicode, nerd), glyphs)` は、端末のグリフ段階で描ける記号を選び、描けなければ単語を選びます。`::item` パーツは `:checked` (オン) と `:disabled` (コマンドを実行できない) の状態を取ります。

## 関連項目

- [ライブラリリファレンスの `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)。ふつうはその枠の上に置かれる
- `checks` と `enables` については [イベント、コマンド、キー](../05-events-commands-keys.md)
