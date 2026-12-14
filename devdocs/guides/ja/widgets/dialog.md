<!-- source: 1cf80c3f3072 -->
# Dialog

枠付きで中央に置かれるモーダルなボックスで、ボタンの行と答えを持ちます。Turbo Vision の `TDialog` にあたります。このショールームのほかのコントロールは、たいていこの中に置かれます。ダイアログはボタンを持つ [Modal](modal.md) です。

![ファイルを消去するかどうかを Yes と No で尋ねるダイアログ](../../en/widgets/shots/dialog.svg)

## マークアップで

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python で

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## 実行して答えを読む

`execute(app)` はダイアログを表示し、閉じたときに答えを返します。ハンドラはこれを決して await しません。await するタスクを開始します。そうしないとフレームループがデッドロックします。

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

何が答えになるかはボタンの行によって決まります。OK は `accept()` が返すものを答えます。

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `title` | `""` | 上端に表示されるキャプション。 |
| `buttons` | `"ok-cancel"` | ボタンの行: `ok`、`ok-cancel`、`ok-cancel-help`、`yes-no`、`yes-no-cancel` または `none`。 |
| `prompt` | `""` | ボタンの上に置かれる 1 行のテキスト。 |
| `modal_width`, `modal_height` | `50`, `10` | 求めるサイズ。中央に置かれる。 |
| `first_focus` | `None` | キーボードが最初に向かうコントロール。 |
| `help_topic` | `""` | キーボードがこの中にある間に F1 が表示するもの。 |
| `closable` | `True` | `[■]` の角を描画し、それで閉じられるかどうか。 |
| `close_on_outside_click` | `False` | 外側をクリックすると Esc と同じように取り消すかどうか。 |
| `buttons_row` | 自身のもの | ダイアログ自身のボタン。タブ順で最後になる。`buttons: "none"` にして自分のボタンを並べる。 |

| 答え | 行 |
|---|---|
| `accept()` / `None` | OK / Cancel または Esc |
| `True` / `False` / `None` | Yes / No / Cancel または Esc |

## キー

| キー | 動作 |
|---|---|
| Tab, Shift+Tab | 次または前のコントロール。ダイアログのボタンは最後になる |
| Alt+文字 | キャプションでその文字を `~` で示しているコントロール |
| Enter | 既定のボタン (OK、Yes) |
| Esc | 取り消し: ダイアログは `None` を答える |

## 関連項目

- [ライブラリリファレンスの `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
