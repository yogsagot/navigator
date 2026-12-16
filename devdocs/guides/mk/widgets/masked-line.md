<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Линија чии цифри имаат фиксни места: датум, време, режим на датотека. Разделувачите се дел од линијата и не може да се
препишат; влегува само цифра, на место за цифра. Под неа е [InputLine](input-line.md), па стои таму каде што би стоела
таа.

![Две линии со маска во дијалог: датум и октален режим на датотека](../../en/widgets/shots/masked-line.svg)

## Во јазикот за означување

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

`mask` е обликот: `9` е место за цифра, `A` место за `a` или `p` од `am`/`pm` на 12-часовно време, а сè друго се
исцртува такво какво што е и се прескокнува. `mask_for("%d-%m-%Y")` (во истиот модул) изведува маска од формат на
`strftime`.

## Во Python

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

`value` е целиот текст, вклучително и разделувачите. Празна линија останува празна додека не влезе цифра; потоа празно
место е празно место (space), па проверете ја `value` пред да ја читате како датум.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `mask` | `""` | Обликот: `9` место за цифра, `A` место за `am`/`pm`, сè друго буквален знак. |
| `base` | `10` | Кои цифри ги прима едно место, од `0` до `base - 1`; осум за режим на датотека. |
| `page_keys` | `True` | Дали PgUp и PgDn го менуваат местото за десет; исклучено, тие продолжуваат нанадвор. |
| `value` | `""` | Текстот, како кај [InputLine](input-line.md). |

## Тастери

| Тастер | Што прави |
|---|---|
| Цифра | Го препишува местото под курсорот за текст; курсорот за текст оди на следното |
| `a`, `p` | Го поставува местото за `am`/`pm`, каде и да е курсорот за текст |
| Left, Right, Home, End | Поместување меѓу местата |
| Up, Down | Го менуваат бројот под курсорот за текст за вредноста на местото, со пренос и превртување |
| PgUp, PgDn | Менуваат за десет пати толку |
| Delete, Backspace | Го празнат местото под курсорот за текст; Backspace потоа оди назад |
| Alt+Down | Го спушта избирачот на своето копче, во [DateField](date-field.md) или [TimeField](time-field.md) |

Секој друг тастер се одбива, вклучително букви и вметнувања, освен оние на самиот дијалог.

## Видете исто така

- [`MaskedLine` во референцата за библиотеката](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
