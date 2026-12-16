<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` pranë një rreshti ore, dhe `TimePicker` që ai hap: një fushë e vogël ore me orët, minutat dhe sekondat krah për krah dhe një shigjetë mbi dhe nën secilën. Butoni e lexon rreshtin e vet sipas `time_format`, hapet në atë orë (ose në çastin e tanishëm) dhe e shkruan orën e zgjedhur përsëri në të njëjtën trajtë. Një [TimeField](time-field.md) është një titull, një rresht dhe ky buton në një.

![Një rresht ore me zgjedhësin e hapur në 09:30:00](../../en/widgets/shots/time-button.svg)

## Në shënjim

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

`link` emërton rreshtin që butoni lexon dhe mbush. Alt+Down në rresht e hap zgjedhësin, ashtu si një klikim mbi butonin.

## Në Python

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

`button.open()` e hap zgjedhësin nga kodi; kthen `TimePicker`, ose `None` kur rreshti nuk mund të marrë një orë.

## TimePicker

| Vetia e `TimePicker` | Parazgjedhja | Çfarë është |
|---|---|---|
| `values` | `(0, 0, 0)` | Orët, minutat dhe sekondat, gjithmonë në formatin 24-orësh. |
| `column` | `0` | Cilën prej tyre e ndryshojnë tastet: 0, 1 ose 2. |
| `seconds` | `True` | Nëse sekondat tregohen dhe ndryshohen. |
| `twelve` | `False` | Nëse ora tregohet nga 1 në 12, me një kolonë `am`/`pm` në fund. |

Butoni i cakton `seconds` dhe `twelve` sipas formatit të vet: `%S` tregon sekondat, `%p` kolonën `am`/`pm`.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `link` | `None` | Rreshti që butoni lexon dhe mbush. |
| `time_format` | `"%H:%M:%S"` | Si e shkruan rreshti një orë, me direktivat e `strftime`. |

## Tastet

Në rresht:

| Tasti | Çfarë bën |
|---|---|
| Alt+Down | Hap zgjedhësin |
| Up, Down | Ndryshon orën me një hap sipas pozicionit nën kursorin e tekstit |

Në zgjedhës:

| Tasti | Çfarë bën |
|---|---|
| Left, Right, Tab, Shift+Tab | Zgjedh orët, minutat ose sekondat |
| Up, Down | Ndryshon me një atë që është zgjedhur, duke u kthyer në fillim |
| PgUp, PgDn | E ndryshon me dhjetë |
| dy shifra | E caktojnë dhe kalojnë te tjetra |
| N | Tani |
| A, P | Paradite ose pasdite, në një fushë 12-orëshe |
| Enter | Zgjedh: ora shkon në rresht |
| Esc | Mbyll, duke e lënë rreshtin siç ishte |

Një klikim mbi një numër e zgjedh atë, një klikim mbi `▲` ose `▼` e ndryshon me një hap, dhe rrota e miut mbi një numër ndryshon atë.

## Shihni edhe

- [`TimeButton` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
