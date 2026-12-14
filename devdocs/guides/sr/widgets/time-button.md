<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` поред реда за време и `TimePicker` који оно отвара: мали бројчаник са сатима, минутима и секундама један поред
другог и стрелицом изнад и испод сваког. Дугме чита свој ред по `time_format`, отвара се на том времену (или на
тренутном) и уписује изабрано време назад у истом запису. [TimeField](time-field.md) је натпис, ред и ово дугме у
једном.

![Ред за време са бирачем отвореним на 09:30:00](../../en/widgets/shots/time-button.svg)

## У означавању

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` именује ред који дугме чита и попуњава. Alt+Down у реду отвара бирач, као и клик на дугме.

## У Python-у

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` отвара бирач из кода; враћа `TimePicker`, или `None` када ред не може да прими време.

## TimePicker

| Својство `TimePicker` | Подразумевано | Шта је |
|---|---|---|
| `values` | `(0, 0, 0)` | Сати, минути и секунде, увек у 24-часовном запису. |
| `column` | `0` | Које од њих тастери мењају: 0, 1 или 2. |
| `seconds` | `True` | Да ли се секунде приказују и мењају. |
| `twelve` | `False` | Да ли се сат приказује од 1 до 12, са колоном `am`/`pm` на крају. |

Дугме поставља `seconds` и `twelve` према свом формату: `%S` приказује секунде, `%p` колону `am`/`pm`.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `link` | `None` | Ред који дугме чита и попуњава. |
| `time_format` | `"%H:%M:%S"` | Како ред записује време, директивама функције `strftime`. |

## Тастери

У реду:

| Тастер | Шта ради |
|---|---|
| Alt+Down | Отвара бирач |
| Up, Down | Мења време за једно у месту под текстуалним курсором |

У бирачу:

| Тастер | Шта ради |
|---|---|
| Left, Right, Tab, Shift+Tab | Бира сате, минуте или секунде |
| Up, Down | Мења изабрано за један, укруг |
| PgUp, PgDn | Мења га за десет |
| две цифре | Постављају га и прелазе на следеће |
| N | Сада |
| A, P | Пре подне или после подне, на 12-часовном бројчанику |
| Enter | Бира: време одлази у ред |
| Esc | Затвара, остављајући ред какав је био |

Клик на број га бира, клик на `▲` или `▼` га мења, а точкић миша изнад броја мења тај број.

## Видети такође

- [`TimeButton` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
