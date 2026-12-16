<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Сатре, ки рақамҳояш ҷойҳои собит доранд: сана, вақт, ҳолати файл. Ҷудокунандаҳо қисми сатранд ва болои онҳо навиштан
мумкин нест; танҳо рақам ворид мешавад, дар ҷойе, ки барои рақам аст. Дар зери он [InputLine](input-line.md) аст,
бинобар ин он дар ҳамон ҷое меистад, ки InputLine меистод.

![Ду сатри ниқобдор дар равзанаи гуфтугӯ: сана ва ҳолати ҳаштии файл](../../en/widgets/shots/masked-line.svg)

## Дар нишонагузорӣ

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

`mask` шакл аст: `9` ҷой барои рақам, `A` ҷой барои `a` ё `p`-и `am`/`pm`-и вақти 12-соата, ва ҳар чизи дигар
ҳамчун худаш кашида мешавад ва аз болояш гузашта мешавад. `mask_for("%d-%m-%Y")` (дар ҳамон модул) онро аз формати
`strftime` ҳосил мекунад.

## Дар Python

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

`value` тамоми матн аст, бо ҷудокунандаҳо. Сатри холӣ то ворид шудани рақам холӣ мемонад; баъд аз он ҷойи холӣ
фосила аст, бинобар ин пеш аз хондани `value` ҳамчун сана онро санҷед.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `mask` | `""` | Шакл: `9` ҷойи рақам, `A` ҷойи `am`/`pm`, ҳар чизи дигар аломати айнан. |
| `base` | `10` | Ҷой кадом рақамҳоро мегирад, аз `0` то `base - 1`; барои ҳолати файл ҳашт. |
| `page_keys` | `True` | Оё PgUp ва PgDn ҷойро ба даҳ қадам тағйир медиҳанд; хомӯш бошад, онҳо ба берун гузошта мешаванд. |
| `value` | `""` | Матн, мисли дар [InputLine](input-line.md). |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Рақам | Ҷоеро, ки зери курсори матн (caret) аст, иваз мекунад; курсор ба ҷойи навбатӣ мегузарад |
| `a`, `p` | Ҷойи `am`/`pm`-ро муқаррар мекунад, курсор дар куҷо набошад |
| Left, Right, Home, End | Байни ҷойҳо ҳаракат мекунанд |
| Up, Down | Адади зери курсорро ба қимати ҷой тағйир медиҳанд, бо интиқол ба ҷойи болоӣ ва давр задан |
| PgUp, PgDn | Ба даҳ баробари он тағйир медиҳанд |
| Delete, Backspace | Ҷойи зери курсорро холӣ мекунанд; баъд Backspace як қадам ба қафо меравад |
| Alt+Down | Интихобкунандаи тугмаашро мекушояд, дар [DateField](date-field.md) ё [TimeField](time-field.md) |

Ҳар тугмаи дигар, аз ҷумла ҳарфҳо ва гузоштан аз буфер, рад карда мешавад, ба ҷуз тугмаҳои худи равзанаи гуфтугӯ.

## Инчунин нигаред

- [`MaskedLine` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
