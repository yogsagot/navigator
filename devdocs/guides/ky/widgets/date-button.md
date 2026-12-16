<!-- source: 2d50aa797923 -->
# DateButton

Дата сабынын жанындагы `▐↓▌` жана ал ачкан `Calendar`: тандоочу курсору бар Turbo Vision'дун `TCalendarView` классы. Баскыч өз сабын `date_format` боюнча окуйт, ошол күндө (же бүгүн) ачылат жана тандалган күндү ошол эле жазылышта кайра жазат. [DateField](date-field.md) — бир жерге чогултулган аталыш, сап жана ушул баскыч.

![Календары ачылган дата сабы, 2026-жылдын марты](../../en/widgets/shots/date-button.svg)

## Белгилөөдө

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

`link` баскыч окуп, толтура турган сапты атайт. Саптагы Alt+Down баскычтагы чыкылдатуу сыяктуу эле календарды ачат.

## Python'до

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

`button.open()` календарды коддон ачат; ал `Calendar` нускасын кайтарат, же сап датаны кабыл ала албаса `None`.

## Calendar

Календарь бир айды көрсөтөт: үстүңкү сапта эки жебенин ортосунда ай жана жыл, жуманын күндөрүнүн аттары, алты жума, алардын астында курсордун астындагы күн `date_format` боюнча жазылган — тандоо ушуну жазат. Жумалар дүйшөмбүдөн башталат (`first_weekday`, же бардык календарлар үчүн `CalendarView.default_first_weekday`). Айды же жылды чыкылдатуу алардын тизмесин ачат. `CalendarView` — рамкасыз ошол эле тор, өзүнчө терезе үчүн.

| `CalendarView` касиети | Демейки | Эмне |
|---|---|---|
| `day` | `2000-01-01` | Курсордун астындагы күн; көрсөтүлгөн ай ошол күндүн айы. |
| `first_weekday` | `0` | Биринчи мамычанын жуманын күнү: 0 — дүйшөмбү, 6 — жекшемби. |
| `date_format` | `""` | Жумалардын астындагы сап күндү кантип жазат; бош болсо, андай сап жок. |
| `system` | `"gregorian"` | Тор кайсы календарда, `navml.calendars.SYSTEMS` ачкычы. |
| `label` | `""` | Жумалардын астындагы сап күндү кайсы календарда жазат. |
| `compact` | `False` | Айда бар жумалар гана, жазылган сап дароо алардын астында. |

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `link` | `None` | Баскыч окуп, толтура турган сап. |
| `date_format` | `"%d-%m-%Y"` | Сап датаны кантип жазат, `strftime` директиваларында. |

## Баскычтар

Сапта:

| Баскыч | Эмне кылат |
|---|---|
| Alt+Down | Календарды ачат |
| Up, Down | Датаны каретканын астындагы орун боюнча өзгөртөт |

Календарда:

| Баскыч | Эмне кылат |
|---|---|
| Left, Right, Up, Down | Бир күн, бир жума |
| PgUp, PgDn | Бир ай |
| Ctrl+PgUp, Ctrl+PgDn | Бир жыл |
| Home, End | Айдын биринчи жана акыркы күнү |
| T | Бүгүн |
| M, Y | Айлардын же жылдардын тизмесин ачат |
| Tab, Shift+Tab | Күндөр, ай жана жыл арасында |
| Enter, Space | Күндү тандайт: ал сапка жазылат |
| Esc | Жабат, сапты мурункудай калтырат |

Күндү чыкылдатуу аны тандайт; жебени чыкылдатуу же чычкандын дөңгөлөгү айды которот.

## Ошондой эле караңыз

- [`DateButton` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
