<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` šalia laiko eilutės ir jo išskleidžiamas `TimePicker`: mažas laikrodžio ciferblatas su valandomis, minutėmis ir
sekundėmis greta ir rodykle virš ir po kiekviena. Mygtukas nuskaito savo eilutę pagal `time_format`, atsiveria ties
tuo laiku (arba dabartiniu) ir įrašo pasirinktą laiką atgal ta pačia rašyba. [TimeField](time-field.md) yra
antraštė, eilutė ir šis mygtukas kartu.

![Laiko eilutė su išskleistu parinkikliu ties 09:30:00](../../en/widgets/shots/time-button.svg)

## Žymėjime

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` nurodo eilutę, kurią mygtukas nuskaito ir užpildo. Alt+Down eilutėje išskleidžia parinkiklį, kaip ir
spustelėjimas mygtuke.

## Python kalba

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` išskleidžia parinkiklį iš kodo; jis grąžina `TimePicker` arba `None`, kai eilutė negali priimti
laiko.

## TimePicker

| `TimePicker` savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `values` | `(0, 0, 0)` | Valandos, minutės ir sekundės, visada 24 valandų formatu. |
| `column` | `0` | Kurią iš jų keičia klavišai: 0, 1 ar 2. |
| `seconds` | `True` | Ar sekundės rodomos ir keičiamos. |
| `twelve` | `False` | Ar valanda rodoma nuo 1 iki 12, su paskutiniu stulpeliu `am`/`pm`. |

Mygtukas nustato `seconds` ir `twelve` pagal savo formatą: `%S` rodo sekundes, `%p` – stulpelį `am`/`pm`.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `link` | `None` | Eilutė, kurią mygtukas nuskaito ir užpildo. |
| `time_format` | `"%H:%M:%S"` | Kaip eilutė rašo laiką, `strftime` direktyvomis. |

## Klavišai

Eilutėje:

| Klavišas | Ką jis daro |
|---|---|
| Alt+Down | Išskleidžia parinkiklį |
| Up, Down | Keičia laiką pagal vietą po teksto žymekliu |

Parinkiklyje:

| Klavišas | Ką jis daro |
|---|---|
| Left, Right, Tab, Shift+Tab | Parenka valandas, minutes arba sekundes |
| Up, Down | Keičia parinktąją vienetu, apsukant ratu |
| PgUp, PgDn | Keičia ją dešimčia |
| du skaitmenys | Nustato ją ir pereina prie kitos |
| N | Dabar |
| A, P | Prieš pietus arba po pietų, 12 valandų ciferblate |
| Enter | Pasirenka: laikas įrašomas į eilutę |
| Esc | Uždaro, palikdamas eilutę tokią, kokia buvo |

Spustelėjimas ant skaičiaus jį parenka, spustelėjimas ant `▲` ar `▼` jį keičia, o ratukas virš skaičiaus keičia tą
skaičių.

## Taip pat žr.

- [`TimeButton` bibliotekos žinyne](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
