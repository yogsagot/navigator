<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Ред, чиито цифри имат фиксирани места: дата, час, права на файл. Разделителите са част от реда и не могат да бъдат
презаписани; влиза само цифра и само на място за цифра. Отдолу е [InputLine](input-line.md), така че стои там, където
би стоял и той.

![Два реда с маска в диалогов прозорец: дата и осмични права на файл](../../en/widgets/shots/masked-line.svg)

## В маркирането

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

`mask` е формата: `9` е място за цифра, `A` е място за `a` или `p` от `am`/`pm` на 12-часово време, а всичко друго се
рисува такова, каквото е, и се прескача. `mask_for("%d-%m-%Y")` (в същия модул) извежда маска от формат на
`strftime`.

## В Python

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

`value` е целият текст, заедно с разделителите. Празен ред остава празен, докато не влезе цифра; след това празно
място е интервал, затова проверете `value`, преди да го прочетете като дата.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `mask` | `""` | Формата: `9` е място за цифра, `A` място за `am`/`pm`, всичко друго е буквален знак. |
| `base` | `10` | Кои цифри приема едно място, от `0` до `base - 1`; осем за права на файл. |
| `page_keys` | `True` | Дали PgUp и PgDn променят мястото с по десет; изключено, те се предават навън. |
| `value` | `""` | Текстът, както при [InputLine](input-line.md). |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Цифра | Презаписва мястото под текстовия курсор; курсорът продължава към следващото |
| `a`, `p` | Задава мястото за `am`/`pm`, където и да е текстовият курсор |
| Left, Right, Home, End | Преместват между местата |
| Up, Down | Променят числото под текстовия курсор със стойността на мястото, с пренос и превъртане |
| PgUp, PgDn | Променят с десет пъти повече |
| Delete, Backspace | Изчистват мястото под текстовия курсор; след това Backspace се връща назад |
| Alt+Down | Разгъва избирача на бутона си в [DateField](date-field.md) или [TimeField](time-field.md) |

Всеки друг клавиш се отказва, включително букви и поставяне от клипборда, освен собствените клавиши на диалоговия
прозорец.

## Вижте също

- [`MaskedLine` в справочника на библиотеката](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
