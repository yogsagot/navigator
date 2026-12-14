<!-- source: ca0c83f4b971 -->
# StaticText

折り返して表示され、キーボードを決して受け取らないテキストのブロックで、Turbo Vision の `TStaticText` にあたります。ダイアログ自身の文章はこれに入れます。コントロールに属し、そのコントロールにフォーカスを移すキャプションなら、代わりに [Label](label.md) を使います。

![ダイアログ内の静的テキスト: 折り返された段落と中央揃えの行](../../en/widgets/shots/static-text.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` は特に指定しなければ高さ 1 行です。折り返すテキストには `height` を与えてください。

## Python で

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

表示内容を変えるには `text` に代入します。再描画されます。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `text` | `""` | テキスト。改行と、ショートカットの色で描かれる `~A~` の部分を 1 つ含められます。 |
| `align` | `"left"` | `left`、`center`、`right` のいずれか。行ごとに別々に適用されます。 |
| `wrap` | `False` | ウィジェットより長い行を次の行に折り返します。オフなら行は切り詰められます。 |
| `links` | `False` | テキスト中の `http://` や `https://` のアドレスを、端末が開けるハイパーリンクとして書き出します。 |

## 関連項目

- [ライブラリリファレンスの `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
