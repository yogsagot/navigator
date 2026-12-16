<!-- source: c5da391243bf -->
# InputLine

Еден ред текст што се уредува, со курсор за текст: `TInputLine` од Turbo Vision. Обично стои во дијалог, често во [Field](field.md), кој додава натпис и копче за историја.

![Линија за внес во дијалог, што содржи „readme.txt“](../../en/widgets/shots/input-line.svg)

## Во јазикот за означување

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` се поставува, никогаш не се врзува: виџетот го доделува при секој притисок на тастер. Дајте почетен текст од Python (`dialog.new_name.value = "readme.txt"`) или како клучен збор на конструкторот.

## Во Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Прочитајте го текстот назад од `accept()` или откако дијалогот ќе одговори: `name.value`.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `value` | `""` | Текстот. Се поставува, никогаш не се врзува. |
| `max_length` | `0` | Најдолгиот текст што го прифаќа; `0` за без ограничување. |
| `password` | `False` | Секој знак го прикажува како `*` и ништо од него не копира. |

## Тастери

| Тастер | Што прави |
|---|---|
| Left, Right, Home, End | Го поместуваат курсорот за текст; Ctrl+Left/Right по зборови; со Shift, избираат |
| Backspace, Delete | Бришат знак, или избраното |
| Ctrl+Insert, Ctrl+C | Го копираат избраното |
| Shift+Insert, Ctrl+V | Залепуваат |
| Down | Ја спушта историјата, кога линијата ја има |

Притисок со глушецот го става курсорот за текст под покажувачот, влечењето избира, а двоен клик избира збор.

## Видете исто така

- [`InputLine` во референцата за библиотеката](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
