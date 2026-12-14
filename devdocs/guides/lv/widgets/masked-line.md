<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rinda, kuras cipariem ir noteiktas vietas: datums, laiks, faila režīms. Atdalītāji ir rindas daļa, un tiem nevar uzrakstīt pāri; ievadīt var tikai ciparu un tikai vietā, kas paredzēta ciparam. Apakšā tā ir [InputLine](input-line.md), tāpēc tā novietojas tur, kur novietotos ievades rinda.

![Divas maskētas rindas dialogā: datums un astoņnieku faila režīms](../../en/widgets/shots/masked-line.svg)

## Iezīmēšanā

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

`mask` ir forma: `9` ir vieta ciparam, `A` vieta 12 stundu laika `am`/`pm` burtam `a` vai `p`, un viss pārējais tiek zīmēts kā ir un pārlēkts. `mask_for("%d-%m-%Y")` (tajā pašā modulī) to atvasina no `strftime` formāta.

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

`value` ir viss teksts, ieskaitot atdalītājus. Tukša rinda paliek tukša, līdz tajā tiek ievadīts cipars; pēc tam tukša vieta ir atstarpe, tāpēc pārbaudiet `value`, pirms to nolasāt kā datumu.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `mask` | `""` | Forma: `9` vieta ciparam, `A` vieta `am`/`pm`, viss pārējais literālis. |
| `base` | `10` | Kurus ciparus vieta pieņem, no `0` līdz `base - 1`; faila režīmam astoņi. |
| `page_keys` | `True` | Vai PgUp un PgDn maina vietu par desmit; izslēgts, tie tiek nodoti tālāk uz āru. |
| `value` | `""` | Teksts, kā [InputLine](input-line.md). |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Cipars | Pārraksta vietu zem kursora; kursors pāriet uz nākamo |
| `a`, `p` | Iestata `am`/`pm` vietu, lai kur atrastos kursors |
| Left, Right, Home, End | Pārvietojas starp vietām |
| Up, Down | Maina skaitli zem kursora par vietas vērtību, ar pārnesi un apli |
| PgUp, PgDn | Maina par desmitkārt tik daudz |
| Delete, Backspace | Notīra vietu zem kursora; Backspace pēc tam paiet atpakaļ |
| Alt+Down | [DateField](date-field.md) vai [TimeField](time-field.md) laukā nolaiž tās pogas izvēlētāju |

Katrs cits taustiņš tiek atteikts, ieskaitot burtus un ielīmēšanu, izņemot paša dialoga taustiņus.

## Skatīt arī

- [`MaskedLine` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
