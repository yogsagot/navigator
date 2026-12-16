<!-- source: 579f523063ca -->
# GridLayout

Даччыныя віджэты ў роўных ячэйках, з фіксаванай колькасцю слупкоў, запоўненыя радок за радком. Сама кампаноўка нічога не малюе: яна толькі размяшчае свае даччыныя віджэты, таму тут яна паказана з панэллю кнопак у дыялогу.

![Дыялог з дзевяццю кнопкамі ў сетцы тры на тры](../../en/widgets/shots/grid-layout.svg)

## У разметцы

Даччыныя віджэты не атрымліваюць ні `x`, ні `y`, ні памеру: кампаноўка дае кожнаму ячэйку. Сама кампаноўка размяшчаецца як любы іншы даччыны віджэт дыялога.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## У Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Даччыны віджэт, дададзены пазней (`keys.add(...)`), або схаваны (`button.visible = False`) перастаўляе астатнія: схаваны даччыны віджэт ячэйкі не атрымлівае.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `columns` | `1` | Колькі ячэек у радку. Радкоў столькі, колькі патрэбна бачным даччыным віджэтам. |
| `spacing` | `0` | Пустыя ячэйкі паміж двума слупкамі і паміж двума радкамі. |

Кожны слупок такі ж шырокі, як любы іншы, і кожны радок такі ж высокі; ячэйкі, што застаюцца пасля дзялення, дастаюцца апошнім слупкам і радкам. Няма ні аб'яднання ячэек, ні памераў для асобных слупкоў, а падказкі стылю `basis` і `grow` даччыных віджэтаў ігнаруюцца.

## Глядзіце таксама

- [`GridLayout` у даведніку па бібліятэцы](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md#кампаноўкі)
