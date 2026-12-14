<!-- source: 3ba862d1356b -->
# HexLine

別の行のテキストのバイトを 16 進数の組で表示し、16 進数で編集するものです。DOS Navigator の `THexLine` で、ビューアの *検索* ボックスで *検索文字列* の下に置かれています。`link` が指定する [InputLine](input-line.md) のテキストを表示・編集し、どちらに入力しても両方が変わります。

![テキストの行と、その下に同じテキストを 16 進バイトで表示したダイアログ](../../en/widgets/shots/hex-line.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python で

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` がバイトを保持します。それは `encoding` でのテキストですが、16 進編集ではその符号化でテキストにならないバイト (UTF-8 での `FF`) も作れます: `data` はそれを保持し、テキストの行は復号できない部分を `U+FFFD` で表示します。必要なのがバイトであれば、テキストではなく `data` を読んでください。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `link` | `None` | テキストを表示する対象の `InputLine`。マークアップでは同じドキュメントの `id` です。 |
| `encoding` | `"utf-8"` | テキストをバイトにする符号化。 |
| `data` | `b""` | バイト。編集のたびに丸ごと置き換えられます。 |
| `cursor` | `0` | カーソルのあるバイト。 |
| `low` | `False` | カーソルがバイトの下位ニブルにあるかどうか。 |

## キー

| キー | 動作 |
|---|---|
| `0`-`9`, `A`-`F` | 上位ニブル、次に下位ニブルを設定し、次へ進みます。末尾を越えると、先に `00` バイトが追加されます |
| Left, Right | 1 ニブル移動します |
| Backspace | 前のバイトを削除します (下位ニブルにあるときはカーソル位置のバイト) |
| Delete | カーソル位置のバイトを削除します |
| Up | Shift+Tab と同じく、前のコントロールへ |

ほかの印字可能なキーは無視されます。Tab、Enter、Esc はダイアログのものです。2 つのカーソルは互いに追従し、ミラー表示の画面でもこの行は左から右のままです。

## 関連項目

- [ライブラリリファレンスの `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)、[MaskedLine](masked-line.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
