<!-- source: 712ab3f62a2c -->
# HistoryList

Orodha ya mistari iliyoandikwa awali, inayokunjuliwa juu ya mstari wa ingizo na kitufe cha `▐↓▌` kilicho kando yake: `THistory` na `THistoryWindow` za Turbo Vision. Wewe huweka kitufe, `History`; orodha, `HistoryList`, ndiyo kile kinachofungua. Kila kitufe kinachotaja `history_id` ileile hushiriki orodha moja, inayohifadhiwa katika hifadhidata kati ya vipindi.

![Kisanduku cha "Find" chenye historia yake ikiwa imekunjuliwa juu ya mstari, kishale kikiwa kwenye kipengee cha pili](../../en/widgets/shots/history-list.svg)

## Katika markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Kitufe huja moja kwa moja baada ya mstari wake na kuutaja mstari kwa `link`. [Field](field.md) ni maelezo, mstari na kitufe hiki kwa pamoja: `history_id: "find"` kwenye sehemu ndicho kinachohitajika tu.

## Katika Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` ni hifadhi ambayo kila kitufe hutumia: `add(id, text)` huweka mstari juu (orodha huweka ishirini, mpya zaidi kwanza), `entries(id)` huisoma moja tena, `remove` na `clear` husahau. Orodha ya picha ilikunjuliwa na `History.open()`, kama Down katika mstari ifanyavyo. Ilihifadhi kwanza `on_key` ya mstari wenyewe, kwa hiyo orodha hufunguka kwenye kipengee cha pili, kile cha kabla yake.

Hakuna zaidi kinachohitaji kufanywa ili kukumbuka kinachoandikwa: kukubali kisanduku cha mazungumzo huhifadhi kila mstari wenye historia, na kukighairi hakuhifadhi chochote. Ita `button.record()` ili kufanya hivyo wewe mwenyewe.

### Badala yake, orodha isiyobadilika

Kitufe kilichopewa `choices` hukunjua hizo badala ya historia: orodha ambayo programu hukabidhi, kama vile watumiaji ambao faili inaweza kupewa. Hakihifadhi chochote, hufunguka kwenye kipengee ambacho mstari tayari unashikilia, na kuandika huitafuta.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Sifa

`History`, kitufe:

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) ambayo maandishi yake hukumbuka na kubadilisha. |
| `history_id` | `""` | Orodha ipi; kila kitufe kinachotaja kitambulisho kilekile huishiriki. |
| `choices` | `[]` | Orodha isiyobadilika ya kukunjua badala ya historia, isipokuwa tupu. |

`store` ni `HistoryStore` ambayo husoma, `HISTORY` isipokuwa programu ikikabidhi nyingine. `HistoryList` ambayo hukunjua ni [ListViewer](list-viewer.md) yenye safuwima moja pana zaidi ya mstari kila upande na safu nane kwenda chini, iliyokatwa kwa mipaka ya kisanduku.

## Matukio na vitufe

| Kitufe | Hufanya nini |
|---|---|
| Down katika mstari, au kubofya `▐↓▌` | Huhifadhi mstari na kukunjua orodha |
| Enter, kubofya mara mbili | Huweka kipengee katika mstari, kikiwa kimeteuliwa kizima, ili kuandika kukibadilishe |
| Esc | Hufunga orodha; mstari hubaki kama ulivyokuwa |
| Del | Husahau kipengee kilicho chini ya kishale (historia pekee) |
| Kuandika | Hutafuta orodha ya `choices`: kipengee cha kwanza kinachoanza hivyo |

## Tazama pia

- [`History` na `HistoryList` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Hifadhidata](../12-database.md)
