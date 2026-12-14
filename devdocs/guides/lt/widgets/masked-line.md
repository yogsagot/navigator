<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Eilutė, kurios skaitmenys turi fiksuotas vietas: data, laikas, failo režimas. Skyrikliai yra eilutės dalis, ir jų
perrašyti negalima; įvesti galima tik skaitmenį ir tik į jam skirtą vietą. Po ja slypi [InputLine](input-line.md),
todėl ji dedama ten, kur būtų dedama įvesties eilutė.

![Dvi kaukės eilutės dialogo lange: data ir aštuntainis failo režimas](../../en/widgets/shots/masked-line.svg)

## Žymėjime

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

`mask` yra forma: `9` – vieta skaitmeniui, `A` – vieta 12 valandų laiko `am`/`pm` raidei `a` arba `p`, o visa kita
piešiama tokia, kokia yra, ir peršokama. `mask_for("%d-%m-%Y")` (tame pačiame modulyje) ją išveda iš `strftime`
formato.

## Python kalba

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

`value` yra visas tekstas, kartu su skyrikliais. Tuščia eilutė lieka tuščia, kol įvedamas skaitmuo; po to tuščia
vieta yra tarpas, todėl prieš skaitydami `value` kaip datą ją patikrinkite.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `mask` | `""` | Forma: `9` – skaitmens vieta, `A` – `am`/`pm` vieta, visa kita – literalas. |
| `base` | `10` | Kuriuos skaitmenis vieta priima, nuo `0` iki `base - 1`; failo režimui aštuoni. |
| `page_keys` | `True` | Ar PgUp ir PgDn keičia vietą dešimčia; išjungus jie perduodami į išorę. |
| `value` | `""` | Tekstas, kaip [InputLine](input-line.md). |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Skaitmuo | Perrašo vietą po teksto žymekliu; teksto žymeklis pereina į kitą |
| `a`, `p` | Nustato `am`/`pm` vietą, kad ir kur būtų teksto žymeklis |
| Left, Right, Home, End | Pereina tarp vietų |
| Up, Down | Keičia skaičių po teksto žymekliu tos vietos verte, su perkėlimu ir apsukimu |
| PgUp, PgDn | Keičia dešimt kartų didesniu žingsniu |
| Delete, Backspace | Išvalo vietą po teksto žymekliu; Backspace po to pasitraukia atgal |
| Alt+Down | Išskleidžia savo mygtuko parinkiklį, esant [DateField](date-field.md) arba [TimeField](time-field.md) |

Visi kiti klavišai atmetami, įskaitant raides ir įklijavimą, išskyrus paties dialogo lango klavišus.

## Taip pat žr.

- [`MaskedLine` bibliotekos žinyne](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
