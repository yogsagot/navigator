<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` šalia datos eilutės ir jo išskleidžiamas `Calendar`: Turbo Vision `TCalendarView` su žymekliu, kuris
pasirenka. Mygtukas nuskaito savo eilutę pagal `date_format`, atsiveria ties ta diena (arba šiandiena) ir įrašo
pasirinktą dieną atgal ta pačia rašyba. [DateField](date-field.md) yra antraštė, eilutė ir šis mygtukas kartu.

![Datos eilutė su išskleistu 2026 m. kovo kalendoriumi](../../en/widgets/shots/date-button.svg)

## Žymėjime

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` nurodo eilutę, kurią mygtukas nuskaito ir užpildo. Alt+Down eilutėje išskleidžia kalendorių, kaip ir
spustelėjimas mygtuke.

## Python kalba

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` išskleidžia kalendorių iš kodo; jis grąžina `Calendar` arba `None`, kai eilutė negali priimti datos.

## Calendar

Kalendorius rodo mėnesį: viršutinėje eilutėje tarp dviejų rodyklių mėnuo ir metai, savaitės dienų pavadinimai,
šešios savaitės, o po jomis žymeklio dienos rašyba pagal `date_format` – tai, ką įrašys pasirinkimas. Savaitės
prasideda pirmadieniu (`first_weekday` arba `CalendarView.default_first_weekday` visiems kalendoriams).
Spustelėjus mėnesį ar metus išskleidžiamas jų sąrašas. `CalendarView` yra tas pats tinklelis be rėmelio, skirtas
atskiram langui.

| `CalendarView` savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `day` | `2000-01-01` | Diena po žymekliu; rodomas jos mėnuo. |
| `first_weekday` | `0` | Pirmojo stulpelio savaitės diena: 0 yra pirmadienis, 6 – sekmadienis. |
| `date_format` | `""` | Kaip eilutė po savaitėmis rašo dieną; jei tuščia, tokios eilutės nėra. |
| `system` | `"gregorian"` | Kalendorius, kuriuo sudarytas tinklelis, `navml.calendars.SYSTEMS` raktas. |
| `label` | `""` | Kalendorius, kuriuo eilutė po savaitėmis rašo dieną. |
| `compact` | `False` | Tik tos savaitės, kurias turi mėnuo, o rašybos eilutė iškart po jomis. |

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `link` | `None` | Eilutė, kurią mygtukas nuskaito ir užpildo. |
| `date_format` | `"%d-%m-%Y"` | Kaip eilutė rašo datą, `strftime` direktyvomis. |

## Klavišai

Eilutėje:

| Klavišas | Ką jis daro |
|---|---|
| Alt+Down | Išskleidžia kalendorių |
| Up, Down | Keičia datą pagal vietą po teksto žymekliu |

Kalendoriuje:

| Klavišas | Ką jis daro |
|---|---|
| Left, Right, Up, Down | Diena, savaitė |
| PgUp, PgDn | Mėnuo |
| Ctrl+PgUp, Ctrl+PgDn | Metai |
| Home, End | Pirmoji ir paskutinė mėnesio diena |
| T | Šiandiena |
| M, Y | Išskleidžia mėnesių arba metų sąrašą |
| Tab, Shift+Tab | Tarp dienų, mėnesio ir metų |
| Enter, Space | Pasirenka dieną: ji įrašoma į eilutę |
| Esc | Uždaro, palikdamas eilutę tokią, kokia buvo |

Spustelėjimas dienoje ją pasirenka; spustelėjimas rodyklėje arba ratukas keičia mėnesį.

## Taip pat žr.

- [`DateButton` bibliotekos žinyne](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
