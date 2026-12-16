<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Цифралары белгилүү орундарда турган сап: дата, убакыт, файлдын режими. Бөлгүчтөр саптын бир бөлүгү жана алардын
үстүнөн терүүгө болбойт; цифра гана, жана цифра үчүн орунга гана киргизилет. Астында [InputLine](input-line.md)
турат, ошондуктан ал InputLine турчу жерде турат.

![Диалогдогу эки маскалуу сап: дата жана файлдын сегиздик режими](../../en/widgets/shots/masked-line.svg)

## Белгилөөдө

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

`mask` — форма: `9` — цифра үчүн орун, `A` — 12 сааттык убакыттын `am`/`pm`'синдеги `a` же `p` үчүн орун, ал эми
калган нерселердин баары өзү катары тартылат жана аттап өтүлөт. `mask_for("%d-%m-%Y")` (ошол эле модулда) масканы
`strftime` форматынан чыгарат.

## Python'до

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

`value` — бөлгүчтөрү менен бирге бүт текст. Бош сап ага цифра киргенге чейин бош бойдон калат; андан кийин бош орун
боштук болот, ошондуктан аны дата катары окуудан мурун `value`'ну текшериңиз.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `mask` | `""` | Форма: `9` — цифранын орду, `A` — `am`/`pm` орду, калганы — литерал. |
| `base` | `10` | Орун кайсы цифраларды алат, `0`дөн `base - 1`ге чейин; файлдын режими үчүн сегиз. |
| `page_keys` | `True` | PgUp жана PgDn орунду ондон өзгөртөбү; өчүк болсо, алар сыртка өткөрүлөт. |
| `value` | `""` | Текст, [InputLine](input-line.md)'дагыдай. |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Цифра | Каретканын астындагы орунга жазат; каретка кийинкисине өтөт |
| `a`, `p` | Каретка кайда болбосун, `am`/`pm` ордун коёт |
| Left, Right, Home, End | Орундардын ортосунда жылуу |
| Up, Down | Каретканын астындагы санды ордунун маанисине өзгөртөт, жогорку разрядга өткөрүп жана айланып |
| PgUp, PgDn | Мунун он эсесине өзгөртөт |
| Delete, Backspace | Каретканын астындагы орунду бошотот; андан кийин Backspace артка кадам шилтейт |
| Alt+Down | [DateField](date-field.md) же [TimeField](time-field.md) ичинде анын баскычынын тандагычын ачат |

Диалогдун өз баскычтарынан башка ар бир баскыч, тамгалар жана чаптоолор да, четке кагылат.

## Ошондой эле караңыз

- [`MaskedLine` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
