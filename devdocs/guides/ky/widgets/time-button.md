<!-- source: 5f9aca1879be -->
# TimeButton

Убакыт сабынын жанындагы `▐↓▌` жана ал ачкан `TimePicker`: сааттар, мүнөттөр жана секунддар катар турган, ар биринин үстүндө жана астында жебеси бар кичинекей саат бети. Баскыч өз сабын `time_format` боюнча окуйт, ошол убакытта (же азыркы убакытта) ачылат жана тандалган убакытты ошол эле жазылышта кайра жазат. [TimeField](time-field.md) — бир жерге чогултулган аталыш, сап жана ушул баскыч.

![Тандагычы 09:30:00 убакытта ачылган убакыт сабы](../../en/widgets/shots/time-button.svg)

## Белгилөөдө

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

`link` баскыч окуп, толтура турган сапты атайт. Саптагы Alt+Down баскычтагы чыкылдатуу сыяктуу эле тандагычты ачат.

## Python'до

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

`button.open()` тандагычты коддон ачат; ал `TimePicker` нускасын кайтарат, же сап убакытты кабыл ала албаса `None`.

## TimePicker

| `TimePicker` касиети | Демейки | Эмне |
|---|---|---|
| `values` | `(0, 0, 0)` | Сааттар, мүнөттөр жана секунддар, дайыма 24 сааттык. |
| `column` | `0` | Баскычтар алардын кайсынысын өзгөртөт: 0, 1 же 2. |
| `seconds` | `True` | Секунддар көрсөтүлүп, өзгөртүлөбү. |
| `twelve` | `False` | Саат 1ден 12ге чейин көрсөтүлүп, акырында `am`/`pm` мамычасы болобу. |

Баскыч `seconds` жана `twelve` маанилерин өз форматынан коёт: `%S` секунддарды, `%p` `am`/`pm` мамычасын көрсөтөт.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `link` | `None` | Баскыч окуп, толтура турган сап. |
| `time_format` | `"%H:%M:%S"` | Сап убакытты кантип жазат, `strftime` директиваларында. |

## Баскычтар

Сапта:

| Баскыч | Эмне кылат |
|---|---|
| Alt+Down | Тандагычты ачат |
| Up, Down | Убакытты каретканын астындагы орун боюнча өзгөртөт |

Тандагычта:

| Баскыч | Эмне кылат |
|---|---|
| Left, Right, Tab, Shift+Tab | Сааттарды, мүнөттөрдү же секунддарды тандайт |
| Up, Down | Тандалганын бирге өзгөртөт, айланып |
| PgUp, PgDn | Аны онго өзгөртөт |
| эки цифра | Аны коёт жана кийинкисине өтөт |
| N | Азыр |
| A, P | 12 сааттык бетте түшкө чейин же түштөн кийин |
| Enter | Тандайт: убакыт сапка жазылат |
| Esc | Жабат, сапты мурункудай калтырат |

Санды чыкылдатуу аны тандайт, `▲` же `▼` белгисин чыкылдатуу аны өзгөртөт, ал эми сандын үстүндөгү чычкандын дөңгөлөгү ошол санды өзгөртөт.

## Ошондой эле караңыз

- [`TimeButton` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
