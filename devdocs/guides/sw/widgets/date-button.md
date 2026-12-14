<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` iliyo kando ya mstari wa tarehe, na `Calendar` inayoikunjua: `TCalendarView` ya Turbo Vision yenye kishale kinachochagua. Kitufe husoma mstari wake kwa `date_format`, hufunguka kwenye siku hiyo (au leo), na huandika siku iliyochaguliwa kurudi kwa tahajia ileile. [DateField](date-field.md) ni maelezo, mstari na kitufe hiki katika kimoja.

![Mstari wa tarehe pamoja na kalenda yake imekunjuliwa, kwenye Machi 2026](../../en/widgets/shots/date-button.svg)

## Katika markup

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

`link` hutaja mstari ambao kitufe husoma na kujaza. Alt+Down katika mstari hukunjua kalenda, kama kubofya kitufe kunavyofanya.

## Katika Python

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

`button.open()` hukunjua kalenda kutoka kwa msimbo; hurudisha `Calendar`, au `None` wakati mstari hauwezi kupokea tarehe.

## Calendar

Kalenda huonyesha mwezi: mwezi na mwaka kati ya mishale miwili kwenye mstari wa juu, majina ya siku za wiki, wiki sita, na chini yake siku iliyo chini ya kishale ikiandikwa kwa `date_format` -- kile kuchagua kutaandika. Wiki huanza Jumatatu (`first_weekday`, au `CalendarView.default_first_weekday` kwa kila kalenda). Kubofya mwezi au mwaka hukunjua orodha yake. `CalendarView` ni gridi ileile bila fremu, kwa dirisha lake lenyewe.

| Sifa ya `CalendarView` | Chaguomsingi | Ni nini |
|---|---|---|
| `day` | `2000-01-01` | Siku iliyo chini ya kishale; mwezi unaoonyeshwa ni mwezi wake. |
| `first_weekday` | `0` | Siku ya wiki ya safu ya kwanza: 0 ni Jumatatu, 6 ni Jumapili. |
| `date_format` | `""` | Jinsi mstari ulio chini ya wiki unavyoiandika siku; ukiwa tupu, hakuna mstari huo. |
| `system` | `"gregorian"` | Kalenda ambayo gridi imo, ufunguo wa `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalenda ambayo mstari ulio chini ya wiki huiandika siku ndani yake. |
| `compact` | `False` | Wiki tu ambazo mwezi unazo, mstari wa tahajia ukiwa chini yake moja kwa moja. |

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `link` | `None` | Mstari ambao kitufe husoma na kujaza. |
| `date_format` | `"%d-%m-%Y"` | Jinsi mstari unavyoandika tarehe, kwa maagizo ya `strftime`. |

## Vitufe

Katika mstari:

| Kitufe | Hufanya nini |
|---|---|
| Alt+Down | Hukunjua kalenda |
| Up, Down | Hubadilisha tarehe kwa hatua ya sehemu iliyo chini ya kishale cha kuandika |

Katika kalenda:

| Kitufe | Hufanya nini |
|---|---|
| Left, Right, Up, Down | Siku moja, wiki moja |
| PgUp, PgDn | Mwezi mmoja |
| Ctrl+PgUp, Ctrl+PgDn | Mwaka mmoja |
| Home, End | Siku ya kwanza na ya mwisho ya mwezi |
| T | Leo |
| M, Y | Hukunjua orodha ya miezi au miaka |
| Tab, Shift+Tab | Kati ya siku, mwezi na mwaka |
| Enter, Space | Huchagua siku: inaingia katika mstari |
| Esc | Hufunga, ikiacha mstari kama ulivyokuwa |

Kubofya siku huichagua; kubofya mshale, au gurudumu la kipanya, hugeuza mwezi.

## Tazama pia

- [`DateButton` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
