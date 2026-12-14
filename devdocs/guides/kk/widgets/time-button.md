<!-- source: 5f9aca1879be -->
# TimeButton

Уақыт жолының жанындағы `▐↓▌` және ол ашатын `TimePicker`: сағат, минут және секунд қатар тұрған, әрқайсысының
үстінде және астында көрсеткісі бар шағын сағат беті. Батырма өз жолын `time_format` бойынша оқиды, сол уақытта
(немесе қазіргі уақытта) ашылады және таңдалған уақытты жолға сол жазылуымен қайта жазады.
[TimeField](time-field.md) -- тақырып, жол және осы батырма бір виджетте.

![Таңдағышы 09:30:00 уақытында ашылған уақыт жолы](../../en/widgets/shots/time-button.svg)

## Белгілеуде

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

`link` батырма оқитын және толтыратын жолды атайды. Жолдағы Alt+Down батырманы шерткендей таңдағышты ашады.

## Python-да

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

`button.open()` таңдағышты кодтан ашады; ол `TimePicker`-ді, немесе жол уақытты қабылдай алмаса `None` қайтарады.

## TimePicker

| `TimePicker` қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `values` | `(0, 0, 0)` | Сағат, минут және секунд, әрқашан 24 сағаттық. |
| `column` | `0` | Пернелер солардың қайсысын өзгертеді: 0, 1 немесе 2. |
| `seconds` | `True` | Секундтар көрсетіліп, өзгертіле ме. |
| `twelve` | `False` | Сағат 1-ден 12-ге дейін көрсетіле ме, соңында `am`/`pm` бағанымен. |

Батырма `seconds` пен `twelve`-ті өз пішімінен орнатады: `%S` секундтарды, `%p` `am`/`pm` бағанын көрсетеді.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `link` | `None` | Батырма оқитын және толтыратын жол. |
| `time_format` | `"%H:%M:%S"` | Жол уақытты қалай жазады, `strftime` директиваларымен. |

## Пернелер

Жолда:

| Перне | Не істейді |
|---|---|
| Alt+Down | Таңдағышты ашады |
| Up, Down | Уақытты мәтін меңзерінің астындағы орын бойынша өзгертеді |

Таңдағышта:

| Перне | Не істейді |
|---|---|
| Left, Right, Tab, Shift+Tab | Сағатты, минутты немесе секундты таңдайды |
| Up, Down | Таңдалғанын бірге өзгертеді, шетінен басына айналып |
| PgUp, PgDn | Оны онға өзгертеді |
| екі цифр | Оны орнатып, келесіге өтеді |
| N | Қазір |
| A, P | 12 сағаттық бетте түске дейін немесе түстен кейін |
| Enter | Таңдайды: уақыт жолға жазылады |
| Esc | Жабады, жолды бұрынғы күйінде қалдырады |

Санды шерту оны таңдайды, `▲` немесе `▼` шерту оны өзгертеді, ал санның үстіндегі тінтуір дөңгелегі соны өзгертеді.

## Сондай-ақ қараңыз

- [`TimeButton` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
