<!-- source: ea6e78e6edaf -->
# DropDown

ボタンがダイアログの行の上に開くボックスです。枠付きで影を落とし、モーダルとしてダイアログの上に重ねられ、Esc、選択、外側のクリックで再び閉じます。自分で配置するウィジェットではなく、ライブラリの 3 つのドロップダウン、つまり [HistoryList](history-list.md) (リスト)、[DateButton](date-button.md) の `Calendar` (1 か月)、[TimeButton](time-button.md) の `TimePicker` (時計の文字盤) が共有する基底であり、自作のドロップダウンの基底にもなります。

![ダイアログの上にユーザーの一覧を開いた選択フィールド](../../en/widgets/shots/drop-down.svg)

## マークアップで

ドロップダウンを宣言することはありません。宣言するのはそれを開くボタンのほうです。ここでは [ChoiceField](choice-field.md) の `▐↓▌` が、その `choices` の `HistoryList` を開きます。

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python で

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` は、行でのキー操作やクリックと同じように、コードからこれを開きます。

## 自作のドロップダウン

`DropDown` を、実体となるビューの後ろにミックスインし、`pin_rect` で画面座標に配置して、アプリケーションの `overlay` に渡します。`close()` で閉じます。

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `close_on_outside_click` | `True` | 外側をクリックすると Esc と同じように閉じるかどうか。 |
| `shadow` | `True` | ウィンドウの影を落とす (クラス属性)。 |

最初からモーダルです。閉じるまでキーボードはこの中にとどまります。

## キー

| キー | 動作 |
|---|---|
| Esc | 何も選ばずに閉じる |
| Enter、ダブルクリック | 選択する (ビュー自身の `choose()`) |

ビュー自身のキーが先に働きます。`HistoryList` は矢印キーで移動し、入力に応じて検索します。

## 関連項目

- [ライブラリリファレンスの `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
