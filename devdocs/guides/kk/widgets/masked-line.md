<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Цифрлары белгіленген орындарда тұратын жол: күн, уақыт, файл режимі. Бөлгіштер жолдың бөлігі және олардың үстінен теруге болмайды; тек цифр, тек цифрға арналған орынға енгізіледі. Астында [InputLine](input-line.md) жатыр, сондықтан ол енгізу жолы тұратын жерге қойылады.

![Диалог терезесіндегі екі маскалы жол: күн және сегіздік файл режимі](../../en/widgets/shots/masked-line.svg)

## Белгілеуде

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

`mask` -- пішін: `9` цифрға арналған орын, `A` 12 сағаттық уақыттың `am`/`pm` белгісіндегі `a` немесе `p` әрпіне арналған орын, ал қалғанының бәрі өз күйінде сызылады және аттап өтіледі. `mask_for("%d-%m-%Y")` (сол модульде) масканы `strftime` пішімінен шығарады.

## Python-да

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

`value` -- бөлгіштерімен қоса бүкіл мәтін. Бос жол оған цифр енгізілгенше бос қалады; одан кейін бос орын -- бос аралық таңбасы, сондықтан оны күн ретінде оқымас бұрын `value` мәнін тексеріңіз.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `mask` | `""` | Пішін: `9` -- цифр орны, `A` -- `am`/`pm` орны, қалғанының бәрі -- литерал. |
| `base` | `10` | Орын қандай цифрларды қабылдайды, `0`-ден `base - 1`-ге дейін; файл режимі үшін сегіз. |
| `page_keys` | `True` | PgUp және PgDn орынды онға қадамдай ма; өшірулі болса, олар сыртқа қарай беріледі. |
| `value` | `""` | Мәтін, [InputLine](input-line.md)-дағыдай. |

## Пернелер

| Перне | Не істейді |
|---|---|
| Цифр | Мәтін меңзерінің астындағы орынды қайта жазады; мәтін меңзері келесісіне өтеді |
| `a`, `p` | Мәтін меңзері қай жерде болса да, `am`/`pm` орнын орнатады |
| Left, Right, Home, End | Орындар арасында жылжиды |
| Up, Down | Мәтін меңзерінің астындағы санды орынның мәніне қадамдайды, келесі разрядқа көшіріп және айналдырып |
| PgUp, PgDn | Соның он еселенгенімен қадамдайды |
| Delete, Backspace | Мәтін меңзерінің астындағы орынды тазартады; Backspace содан кейін артқа бір қадам жасайды |
| Alt+Down | [DateField](date-field.md) немесе [TimeField](time-field.md) ішінде оның батырмасының таңдау терезесін ашады |

Диалог терезесінің өз пернелерінен басқа барлық перне қабылданбайды, әріптер мен қою (paste) да.

## Сондай-ақ қараңыз

- [`MaskedLine` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
