<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Egy sor, amelynek számjegyei rögzített helyen állnak: egy dátum, egy időpont, egy fájlmód. Az elválasztók a sor
részei, és nem írhatók felül; csak számjegy kerülhet bele, egy számjegynek való helyre. Alatta egy
[InputLine](input-line.md) van, így ott áll, ahol egy beviteli sor állna.

![Két maszkolt sor egy párbeszédablakban: egy dátum és egy oktális fájlmód](../../en/widgets/shots/masked-line.svg)

## A jelölőnyelvben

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

A `mask` az alak: a `9` egy számjegy helye, az `A` a 12 órás idő `am`/`pm` jelének `a` vagy `p` betűjéé, minden
más önmagaként rajzolódik ki, és a kurzor átlép rajta. A `mask_for("%d-%m-%Y")` (ugyanabban a modulban) egy
`strftime` formátumból állít elő egyet.

## Pythonban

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

A `value` a teljes szöveg, az elválasztókkal együtt. Egy üres sor üres marad, amíg számjegy nem kerül bele; utána egy
kitöltetlen hely szóköz, ezért ellenőrizze a `value` értéket, mielőtt dátumként olvassa.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `mask` | `""` | Az alak: `9` egy számjegy helye, `A` egy `am`/`pm` hely, minden más szó szerinti karakter. |
| `base` | `10` | Milyen számjegyeket fogad egy hely, `0`-tól `base - 1`-ig; fájlmódhoz nyolc. |
| `page_keys` | `True` | A PgUp és a PgDn tízzel lépteti-e a helyet; kikapcsolva kifelé továbbadja őket. |
| `value` | `""` | A szöveg, ahogy az [InputLine](input-line.md) esetében. |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Egy számjegy | Felülírja a beszúrási jel alatti helyet; a beszúrási jel a következőre lép |
| `a`, `p` | Beállítja az `am`/`pm` helyet, bárhol is áll a beszúrási jel |
| Left, Right, Home, End | Mozgás a helyek között |
| Up, Down | A beszúrási jel alatti számot a hely értékével lépteti, átvitellel és körbefordulással |
| PgUp, PgDn | Ennek tízszeresével léptet |
| Delete, Backspace | Kiüríti a beszúrási jel alatti helyet; a Backspace utána visszalép |
| Alt+Down | Legördíti a gombja választóját egy [DateField](date-field.md) vagy egy [TimeField](time-field.md) mezőben |

Minden más billentyűt elutasít, a betűket és a beillesztést is, kivéve a párbeszédablak saját billentyűit.

## Lásd még

- [`MaskedLine` a könyvtári referenciában](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
