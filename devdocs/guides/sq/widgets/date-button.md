<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` pranë një rreshti date, dhe `Calendar` që ai hap: `TCalendarView` i Turbo Vision me një kursor që zgjedh. Butoni e lexon rreshtin e vet sipas `date_format`, hapet në atë ditë (ose në ditën e sotme) dhe e shkruan ditën e zgjedhur përsëri në të njëjtën trajtë. Një [DateField](date-field.md) është një titull, një rresht dhe ky buton në një.

![Një rresht date me kalendarin e hapur, në mars 2026](../../en/widgets/shots/date-button.svg)

## Në shënjim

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

`link` emërton rreshtin që butoni lexon dhe mbush. Alt+Down në rresht e hap kalendarin, ashtu si një klikim mbi butonin.

## Në Python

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

`button.open()` e hap kalendarin nga kodi; kthen `Calendar`, ose `None` kur rreshti nuk mund të marrë një datë.

## Kalendari

Kalendari tregon një muaj: muajin dhe vitin mes dy shigjetave në rreshtin e sipërm, emrat e ditëve të javës, gjashtë javë, dhe poshtë tyre ditën nën kursor të shkruar sipas `date_format` -- atë që do të shkruajë zgjedhja. Javët fillojnë të hënën (`first_weekday`, ose `CalendarView.default_first_weekday` për çdo kalendar). Një klikim mbi muajin ose vitin hap një listë të tyre. `CalendarView` është e njëjta rrjetë pa kornizë, për një dritare më vete.

| Vetia e `CalendarView` | Parazgjedhja | Çfarë është |
|---|---|---|
| `day` | `2000-01-01` | Dita nën kursor; muaji i treguar është muaji i saj. |
| `first_weekday` | `0` | Dita e javës e kolonës së parë: 0 është e hëna, 6 e diela. |
| `date_format` | `""` | Si e shkruan ditën rreshti nën javët; bosh, nuk ka rresht të tillë. |
| `system` | `"gregorian"` | Kalendari në të cilin është rrjeta, një çelës i `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendari në të cilin rreshti nën javët e shkruan ditën. |
| `compact` | `False` | Vetëm javët që ka muaji, me rreshtin e shkruar menjëherë poshtë tyre. |

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `link` | `None` | Rreshti që butoni lexon dhe mbush. |
| `date_format` | `"%d-%m-%Y"` | Si e shkruan rreshti një datë, me direktivat e `strftime`. |

## Tastet

Në rresht:

| Tasti | Çfarë bën |
|---|---|
| Alt+Down | Hap kalendarin |
| Up, Down | Ndryshon datën me një hap sipas pozicionit nën kursorin e tekstit |

Në kalendar:

| Tasti | Çfarë bën |
|---|---|
| Left, Right, Up, Down | Një ditë, një javë |
| PgUp, PgDn | Një muaj |
| Ctrl+PgUp, Ctrl+PgDn | Një vit |
| Home, End | Dita e parë dhe e fundit e muajit |
| T | Sot |
| M, Y | Hap listën e muajve ose të viteve |
| Tab, Shift+Tab | Mes ditëve, muajit dhe vitit |
| Enter, Space | Zgjedh ditën: ajo shkon në rresht |
| Esc | Mbyll, duke e lënë rreshtin siç ishte |

Një klikim mbi një ditë e zgjedh atë; një klikim mbi një shigjetë, ose rrota e miut, ndërron muajin.

## Shihni edhe

- [`DateButton` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
