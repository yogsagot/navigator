<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Строка, у цифр которой есть фиксированные места: дата, время, режим доступа файла. Разделители — часть строки, и
поверх них печатать нельзя; входит только цифра и только на место для цифры. Внутри это [InputLine](input-line.md),
так что она стоит там, где стояла бы строка ввода.

![Две строки с маской в диалоге: дата и восьмеричный режим доступа файла](../../en/widgets/shots/masked-line.svg)

## В разметке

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

`mask` — это форма: `9` — место для цифры, `A` — место для `a` или `p` из `am`/`pm` 12-часового времени, а всё
остальное рисуется как есть, и курсор его перешагивает. `mask_for("%d-%m-%Y")` (в том же модуле) выводит маску из
формата `strftime`.

## На Python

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

`value` — весь текст, вместе с разделителями. Пустая строка остаётся пустой, пока не введена цифра; после этого
незаполненное место — пробел, так что проверяйте `value`, прежде чем читать его как дату.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `mask` | `""` | Форма: `9` — место для цифры, `A` — место для `am`/`pm`, всё остальное — литерал. |
| `base` | `10` | Какие цифры принимает место, от `0` до `base - 1`; восемь для режима доступа файла. |
| `page_keys` | `True` | Меняют ли PgUp и PgDn значение места на десять; если выключено, они передаются наружу. |
| `value` | `""` | Текст, как у [InputLine](input-line.md). |

## Клавиши

| Клавиша | Что делает |
|---|---|
| Цифра | Заменяет место под кареткой; каретка переходит к следующему |
| `a`, `p` | Задаёт место `am`/`pm`, где бы ни была каретка |
| Left, Right, Home, End | Перемещение между местами |
| Up, Down | Меняют число под кареткой на вес места, с переносом и переходом по кругу |
| PgUp, PgDn | Меняют на вдесятеро большую величину |
| Delete, Backspace | Очищают место под кареткой; Backspace затем отступает назад |
| Alt+Down | Раскрывает выбор своей кнопки, в [DateField](date-field.md) или [TimeField](time-field.md) |

Любая другая клавиша отклоняется, включая буквы и вставку, кроме собственных клавиш диалога.

## См. также

- [`MaskedLine` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
