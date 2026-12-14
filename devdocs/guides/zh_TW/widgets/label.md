<!-- source: b17231b80132 -->
# Label

屬於旁邊那個控制項的標題：Turbo Vision 的 `TLabel`。它標記的字母或對它的點按，會把鍵盤放到其 `link` 所指名的控制項中；當那個控制項擁有鍵盤時，它會亮起。

![對話方塊中兩個輸入列旁的兩個標籤](../../en/widgets/shots/label.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` 接受同一份文件中的 `id`。標題與它的那一列並排十分常見，因此有專屬的控制項：[Field](field.md)。

## 在 Python 中

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `text` | `""` | 標題，其中一段 `~A~` 標出到達它的字母。 |
| `align` | `"left"` | `left`、`center` 或 `right`。 |
| `link` | `None` | 這個標題所屬的控制項；在標記中，是同一份文件中的 `id`。 |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Alt+字母 | 把鍵盤放到連結的控制項中，字母就是 `~` 所標記的那一個 |

點按標籤也有相同效果。標籤本身永遠不會取得鍵盤。

## 另請參閱

- [程式庫參考中的 `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)、[StaticText](static-text.md)、[InputLine](input-line.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
