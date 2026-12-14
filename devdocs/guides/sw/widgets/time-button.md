<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` iliyo kando ya mstari wa muda, na `TimePicker` inayoikunjua: uso mdogo wa saa wenye saa, dakika na sekunde kando kwa kando na mshale juu na chini ya kila moja. Kitufe husoma mstari wake kwa `time_format`, hufunguka kwenye muda huo (au sasa), na huandika muda uliochaguliwa kurudi kwa tahajia ileile. [TimeField](time-field.md) ni maelezo, mstari na kitufe hiki katika kimoja.

![Mstari wa muda pamoja na kichaguzi chake kimekunjuliwa kwenye 09:30:00](../../en/widgets/shots/time-button.svg)

## Katika markup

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

`link` hutaja mstari ambao kitufe husoma na kujaza. Alt+Down katika mstari hukunjua kichaguzi, kama kubofya kitufe kunavyofanya.

## Katika Python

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

`button.open()` hukunjua kichaguzi kutoka kwa msimbo; hurudisha `TimePicker`, au `None` wakati mstari hauwezi kupokea muda.

## TimePicker

| Sifa ya `TimePicker` | Chaguomsingi | Ni nini |
|---|---|---|
| `values` | `(0, 0, 0)` | Saa, dakika na sekunde, daima kwa mfumo wa saa 24. |
| `column` | `0` | Ipi kati yao vitufe hubadilisha: 0, 1 au 2. |
| `seconds` | `True` | Kama sekunde huonyeshwa na kubadilishwa. |
| `twelve` | `False` | Kama saa huonyeshwa 1 hadi 12, ikiwa na safu ya `am`/`pm` mwishoni. |

Kitufe huweka `seconds` na `twelve` kutoka kwa muundo wake: `%S` huonyesha sekunde, `%p` safu ya `am`/`pm`.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `link` | `None` | Mstari ambao kitufe husoma na kujaza. |
| `time_format` | `"%H:%M:%S"` | Jinsi mstari unavyoandika muda, kwa maagizo ya `strftime`. |

## Vitufe

Katika mstari:

| Kitufe | Hufanya nini |
|---|---|
| Alt+Down | Hukunjua kichaguzi |
| Up, Down | Hubadilisha muda kwa hatua ya sehemu iliyo chini ya kishale cha kuandika |

Katika kichaguzi:

| Kitufe | Hufanya nini |
|---|---|
| Left, Right, Tab, Shift+Tab | Huchagua saa, dakika au sekunde |
| Up, Down | Hubadilisha iliyochaguliwa kwa moja, ikizunguka |
| PgUp, PgDn | Huibadilisha kwa kumi |
| tarakimu mbili | Huiweka, na kwenda inayofuata |
| N | Sasa |
| A, P | Asubuhi au mchana, kwenye uso wa saa 12 |
| Enter | Huchagua: muda unaingia katika mstari |
| Esc | Hufunga, ikiacha mstari kama ulivyokuwa |

Kubofya namba huichagua, kubofya `▲` au `▼` huibadilisha, na gurudumu la kipanya juu ya namba hubadilisha hiyo.

## Tazama pia

- [`TimeButton` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
