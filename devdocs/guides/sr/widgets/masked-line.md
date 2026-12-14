<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Ред чије цифре имају стална места: датум, време, режим датотеке. Раздвајачи су део реда и преко њих се не може
куцати; уписује се само цифра, на место за цифру. Испод је [InputLine](input-line.md), па стоји тамо где би стајао
и он.

![Два реда са маском у дијалогу: датум и октални режим датотеке](../../en/widgets/shots/masked-line.svg)

## У означавању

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

`mask` је облик: `9` је место за цифру, `A` место за `a` или `p` из `am`/`pm` у 12-часовном времену, а све остало
се исцртава као такво и прескаче. `mask_for("%d-%m-%Y")` (у истом модулу) изводи маску из формата `strftime`.

## У Python-у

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

`value` је цео текст, укључујући раздвајаче. Празан ред остаје празан док се не упише цифра; после тога празно
место је размак, па проверите `value` пре него што га прочитате као датум.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `mask` | `""` | Облик: `9` место за цифру, `A` место за `am`/`pm`, све остало дословни знак. |
| `base` | `10` | Које цифре место прима, од `0` до `base - 1`; осам за режим датотеке. |
| `page_keys` | `True` | Да ли PgUp и PgDn мењају место за десет; искључено, прослеђују се навише. |
| `value` | `""` | Текст, као код [InputLine](input-line.md). |

## Тастери

| Тастер | Шта ради |
|---|---|
| Цифра | Преписује место испод текстуалног курсора; курсор прелази на следеће |
| `a`, `p` | Поставља место `am`/`pm`, ма где био текстуални курсор |
| Left, Right, Home, End | Померају између места |
| Up, Down | Мењају број испод текстуалног курсора за вредност места, са преносом и преласком у круг |
| PgUp, PgDn | Мењају за десетоструко толико |
| Delete, Backspace | Празне место испод текстуалног курсора; Backspace затим иде корак назад |
| Alt+Down | Отвара бирач свог дугмета, у [DateField](date-field.md) или [TimeField](time-field.md) |

Сваки други тастер се одбија, укључујући слова и лепљење, осим тастера самог дијалога.

## Видети такође

- [`MaskedLine` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
