<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rinda, kurā cipariem ir nūteiktys vītys: datums, laiks, faila režims. Atdaleituoji ir rindys daļa, i jūs navar puorraksteit; ībreist var viņ ciparu, i viņ cipara vītā. Apakšā ir [InputLine](input-line.md), tuo ka jei nūsastuoj tur, kur stuotu īvodrinda.

![Divys maskātys rindys dialogā: datums i oktals faila režims](../../en/widgets/shots/masked-line.svg)

## Īzeimēšonā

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

`mask` ir forma: `9` ir cipara vīta, `A` ir vīta 12 stuņžu laika `am`/`pm` burtam `a` voi `p`, a vyss cyts teik zeimāts kai pats i teik puorlaists. `mask_for("%d-%m-%Y")` (tymā pošā modulī) atvasynoj masku nu `strftime` formata.

## Python kodā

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

`value` ir vyss teksts, ari atdaleituoji. Tukša rinda palīk tukša, cikom naībreist cipars; piec tam tukša vīta ir atstarpe, tuo ka puorbaudit `value`, pyrma jū nūlosot kai datumu.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `mask` | `""` | Forma: `9` cipara vīta, `A` `am`/`pm` vīta, vyss cyts burtiska zeime. |
| `base` | `10` | Kurus ciparus vīta pajem, nu `0` da `base - 1`; faila režimam ostoni. |
| `page_keys` | `True` | Voi PgUp i PgDn maina vītu pa desmit; izslāgts, jī īt tuoļuok iz uorpusi. |
| `value` | `""` | Teksts, kai [InputLine](input-line.md). |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Cipars | Puorroksta vītu zam teksta kursora; kursors īt iz nuokamū |
| `a`, `p` | Īstoda `am`/`pm` vītu, lai kur byutu teksta kursors |
| Left, Right, Home, End | Puorvītoj pa vītom |
| Up, Down | Maina skaitli zam teksta kursora par vītys vierteibu, ar puornesi i apleiceibu |
| PgUp, PgDn | Maina par desmitkuort vaira |
| Delete, Backspace | Iztukšoj vītu zam teksta kursora; Backspace piec tam īt atpakaļ |
| Alt+Down | Izmat sovys pogys izvieli, [DateField](date-field.md) voi [TimeField](time-field.md) |

Kurs kotrs cyts tausteņs teik atraideits, ari burti i īlīmēšona, izjamūt paša dialoga taustenus.

## Verīs ari

- [`MaskedLine` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
