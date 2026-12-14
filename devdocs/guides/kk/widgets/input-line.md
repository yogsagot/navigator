<!-- source: c5da391243bf -->
# InputLine

Мәтін меңзері (caret) бар, өңделетін мәтіннің бір жолы: Turbo Vision-ның `TInputLine`-ы. Әдетте ол диалог
терезесінде, көбінесе жазу мен тарих батырмасын қосатын [Field](field.md) ішінде тұрады.

![Диалог терезесіндегі «readme.txt» мәтінін ұстайтын енгізу жолы](../../en/widgets/shots/input-line.svg)

## Белгілеуде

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

`value` бастапқы мәнмен толтырылады, ешқашан байланбайды: виджет оны әр перне басқан сайын тағайындайды. Бастапқы
мәтінді Python-нан (`dialog.new_name.value = "readme.txt"`) немесе конструктордың кілттік аргументі ретінде беріңіз.

## Python-да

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

Мәтінді `accept()` ішінде немесе диалог терезесі жауап бергеннен кейін қайта оқыңыз: `name.value`.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `value` | `""` | Мәтін. Бастапқы мәнмен толтырылады, ешқашан байланбайды. |
| `max_length` | `0` | Ол қабылдайтын ең ұзын мәтін; шексіз болса `0`. |
| `password` | `False` | Әр таңбаны `*` ретінде көрсетеді және одан ештеңе көшірмейді. |

## Пернелер

| Перне | Не істейді |
|---|---|
| Left, Right, Home, End | Мәтін меңзерін жылжытады; Ctrl+Left/Right сөз бойынша; Shift-пен бірге белгілейді |
| Backspace, Delete | Таңбаны немесе белгіленген бөлікті жояды |
| Ctrl+Insert, Ctrl+C | Белгіленген бөлікті көшіреді |
| Shift+Insert, Ctrl+V | Қояды |
| Down | Жолдың тарихы болса, оны ашады |

Тінтуірді басу мәтін меңзерін тінтуір меңзерінің астына қояды, сүйреу белгілейді, ал қос шерту сөзді белгілейді.

## Сондай-ақ қараңыз

- [`InputLine` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
