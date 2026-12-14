<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Рядок, цифри в якому мають фіксовані місця: дата, час, режим доступу файлу. Роздільники є частиною рядка, і поверх них не можна вводити; входить лише цифра і лише в місце для цифри. Під ним — [InputLine](input-line.md), тож він стоїть там, де стояв би рядок введення.

![Два рядки з маскою в діалозі: дата і вісімковий режим доступу файлу](../../en/widgets/shots/masked-line.svg)

## У розмітці

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` — це форма: `9` — місце для цифри, `A` — місце для `a` або `p` з `am`/`pm` 12-годинного часу, а все інше малюється як є і пропускається. `mask_for("%d-%m-%Y")` (у тому ж модулі) виводить маску з формату `strftime`.

## У Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` — увесь текст, разом із роздільниками. Порожній рядок лишається порожнім, доки не введено цифру; після цього незаповнене місце — пропуск, тож перевірте `value`, перш ніж читати його як дату.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `mask` | `""` | Форма: `9` — місце цифри, `A` — місце `am`/`pm`, усе інше — літерал. |
| `base` | `10` | Які цифри приймає місце, від `0` до `base - 1`; вісім для режиму доступу файлу. |
| `page_keys` | `True` | Чи змінюють PgUp і PgDn значення місця на десять; якщо вимкнено, вони передаються назовні. |
| `value` | `""` | Текст, як у [InputLine](input-line.md). |

## Клавіші

| Клавіша | Що робить |
|---|---|
| Цифра | Перезаписує місце під курсором введення; курсор переходить до наступного |
| `a`, `p` | Задає місце `am`/`pm`, де б не був курсор введення |
| Left, Right, Home, End | Переміщення між місцями |
| Up, Down | Змінює число під курсором введення на вагу місця, з перенесенням і переходом по колу |
| PgUp, PgDn | Змінює в десять разів більше |
| Delete, Backspace | Очищає місце під курсором введення; Backspace потім крокує назад |
| Alt+Down | Розгортає вибір своєї кнопки в [DateField](date-field.md) або [TimeField](time-field.md) |

Усі інші клавіші відхиляються, зокрема літери та вставлення, крім власних клавіш діалогу.

## Див. також

- [`MaskedLine` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
