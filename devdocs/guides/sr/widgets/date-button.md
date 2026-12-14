<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` поред реда за датум и `Calendar` који оно отвара: Turbo Vision-ов `TCalendarView` са курсором који бира.
Дугме чита свој ред по `date_format`, отвара се на том дану (или на данашњем) и уписује изабрани дан назад у истом
запису. [DateField](date-field.md) је натпис, ред и ово дугме у једном.

![Ред за датум са отвореним календаром, на марту 2026.](../../en/widgets/shots/date-button.svg)

## У означавању

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` именује ред који дугме чита и попуњава. Alt+Down у реду отвара календар, као и клик на дугме.

## У Python-у

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` отвара календар из кода; враћа `Calendar`, или `None` када ред не може да прими датум.

## Календар

Календар приказује месец: месец и годину између две стрелице у горњем реду, имена дана у недељи, шест недеља, а
испод њих дан под курсором записан по `date_format` -- оно што ће избор уписати. Недеље почињу понедељком
(`first_weekday`, или `CalendarView.default_first_weekday` за сваки календар). Клик на месец или годину отвара
њихов списак. `CalendarView` је иста мрежа без оквира, за сопствени прозор.

| Својство `CalendarView` | Подразумевано | Шта је |
|---|---|---|
| `day` | `2000-01-01` | Дан под курсором; приказани месец је његов месец. |
| `first_weekday` | `0` | Дан у недељи прве колоне: 0 је понедељак, 6 је недеља. |
| `date_format` | `""` | Како ред испод недеља записује дан; ако је празно, тог реда нема. |
| `system` | `"gregorian"` | Календар у коме је мрежа, кључ у `navml.calendars.SYSTEMS`. |
| `label` | `""` | Календар у коме ред испод недеља записује дан. |
| `compact` | `False` | Само недеље које месец има, са записаним редом одмах испод њих. |

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `link` | `None` | Ред који дугме чита и попуњава. |
| `date_format` | `"%d-%m-%Y"` | Како ред записује датум, директивама функције `strftime`. |

## Тастери

У реду:

| Тастер | Шта ради |
|---|---|
| Alt+Down | Отвара календар |
| Up, Down | Мења датум за једно у месту под текстуалним курсором |

У календару:

| Тастер | Шта ради |
|---|---|
| Left, Right, Up, Down | Дан, недеља |
| PgUp, PgDn | Месец |
| Ctrl+PgUp, Ctrl+PgDn | Година |
| Home, End | Први и последњи дан месеца |
| T | Данас |
| M, Y | Отвара списак месеци или година |
| Tab, Shift+Tab | Између дана, месеца и године |
| Enter, Space | Бира дан: он одлази у ред |
| Esc | Затвара, остављајући ред какав је био |

Клик на дан га бира; клик на стрелицу, или точкић миша, окреће месец.

## Видети такође

- [`DateButton` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
