<!-- source: 54ae5f94b021 -->
# ColorSelector

PC の 16 色を 4×4 の格子に並べ、そのうち 1 色を選ぶものです。Turbo Vision の `TColorSelector` です。相方の `ColorDisplay` は、選択中の色でテキストの見本を表示します。Navigator の *設定 > 色* はこれらで作られています。

![前景色と背景色のカラーセレクタと、選んだ組み合わせのテキスト見本](../../en/widgets/shots/color-selector.svg)

## マークアップで

`color` は `COLORS` へのインデックスで、`COLORS` は属性バイトの順に並んだ 16 の色名です。2 つのセレクタにバインドされた `ColorDisplay` は、それらの変化に追従します:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Python で

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

セレクタは 12 桁 (3 桁のセル 4 つ) × 4 行です。`choose(index)` はキーやクリックが行うことです。呼び出し側が持っている色が 16 色のどれでもない場合、`color` は `-1` になり、どのセルにも印は付きません。

## プロパティ

| ウィジェット | プロパティ | 既定値 | 説明 |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | 選んだ色の `COLORS` でのインデックス。なければ `-1`。 |
| `ColorDisplay` | `sample` | `Style()` | 見本を描くスタイル。 |
| `ColorDisplay` | `text` | `" Text "` | 表示するもの。ビュー全体に繰り返されます (翻訳されます)。 |

色は名前で描画されるので、`blue` はターミナル、または固定されたパレットが青として描く色になります。`ColorDisplay` はキーボードを受け取りません。

## キー

| キー | 動作 |
|---|---|
| Left, Right | 前または次の色。端で折り返します |
| Up, Down | 1 行上または下。端を越えると次の列に移るので、キーを押し続けるとすべての色をたどります |

クリックはポインタの下のセルを選びます。セルの上にポインタを置くと、その色の名前が表示されます。

## 関連項目

- [ライブラリリファレンスの `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)、[Control](control.md)
- [スタイルシート](../06-stylesheets.md)
