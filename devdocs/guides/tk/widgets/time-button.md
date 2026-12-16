<!-- source: 5f9aca1879be -->
# TimeButton

Wagt setiriniň ýanyndaky `▐↓▌` we onuň aşak açýan `TimePicker`-i: sagatlary, minutlary we sekuntlary ýanaşyk,
her biriniň üstünde we aşagynda ok bolan kiçijik sagat ýüzi. Düwme öz setirini `time_format` boýunça okaýar, şol
wagtda (ýa-da häzirki wagtda) açylýar we saýlanan wagty şol ýazylyşda yzyna ýazýar. [TimeField](time-field.md)
ýazgy, setir we bu düwme bir ýerde.

![Saýlaýjysy 09:30:00-da aşak açylan wagt setiri](../../en/widgets/shots/time-button.svg)

## Belgilemede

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

`link` düwmäniň okaýan we doldurýan setirini atlandyrýar. Setirde Alt+Down düwmä basyş ýaly saýlaýjyny aşak açýar.

## Python-da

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

`button.open()` saýlaýjyny koddan açýar; ol `TimePicker`-i ýa-da setir wagt alyp bilmeýän bolsa `None` gaýtarýar.

## TimePicker

| `TimePicker` häsiýeti | Adaty baha | Näme |
|---|---|---|
| `values` | `(0, 0, 0)` | Sagatlar, minutlar we sekuntlar, hemişe 24 sagat görnüşinde. |
| `column` | `0` | Düwmeleriň olaryň haýsysyny üýtgedýändigi: 0, 1 ýa-da 2. |
| `seconds` | `True` | Sekuntlaryň görkezilýändigi we üýtgedilýändigi. |
| `twelve` | `False` | Sagadyň 1-den 12-ä çenli, iň soňunda `am`/`pm` sütüni bilen görkezilýändigi. |

Düwme `seconds` we `twelve` häsiýetlerini öz formatyndan goýýar: `%S` sekuntlary, `%p` bolsa `am`/`pm` sütünini
görkezýär.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `link` | `None` | Düwmäniň okaýan we doldurýan setiri. |
| `time_format` | `"%H:%M:%S"` | Setiriň wagty nähili ýazýandygy, `strftime`-yň direktiwalarynda. |

## Düwmeler

Setirde:

| Düwme | Näme edýär |
|---|---|
| Alt+Down | Saýlaýjyny aşak açýar |
| Up, Down | Wagty karetkanyň astyndaky orun boýunça bir ädim üýtgedýär |

Saýlaýjyda:

| Düwme | Näme edýär |
|---|---|
| Left, Right, Tab, Shift+Tab | Sagatlary, minutlary ýa-da sekuntlary saýlaýar |
| Up, Down | Saýlananyny bir üýtgedýär, ahyryndan başyna aýlanýar |
| PgUp, PgDn | Ony on üýtgedýär |
| iki san | Ony goýýar we indikisine geçýär |
| N | Häzir |
| A, P | 12 sagatlyk ýüzde günortadan öň ýa-da soň |
| Enter | Saýlaýar: wagt setire düşýär |
| Esc | Setiri öňki ýagdaýynda goýup ýapýar |

Sana basmak ony saýlaýar, `▲` ýa-da `▼` belgisine basmak ony üýtgedýär, sanyň üstünde syçanyň tigirjigi bolsa şol sany
üýtgedýär.

## Şeýle hem serediň

- [`TimeButton` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
