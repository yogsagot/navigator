<!-- source: ff1567019586 -->
# ChoiceLine

Mstari unaochaguliwa ndani yake, kamwe hauandikiwi ndani yake: maandishi yake yanaweza kutoka tu kwenye orodha isiyobadilika, ambayo kitufe cha `▐↓▌` kilicho kando yake hukunjua. Unaonekana na kupokea lengo kama [InputLine](input-line.md), kwa hiyo kosa la kuandika haliwezi kutokea. Visanduku vingi vya mazungumzo huutumia kupitia [ChoiceField](choice-field.md), ambayo huongeza maelezo na kitufe.

![Mstari wa chaguo wenye "root", pamoja na kitufe chake cha kukunjua](../../en/widgets/shots/choice-line.svg)

## Katika markup

Orodha ni mali ya kitufe, `History` iliyopewa `choices` na kuunganishwa na mstari:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Katika Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` hukunjua orodha kutoka kwenye msimbo; `owner.value` ndilo chaguo.

## Sifa

`ChoiceLine` haiongezi sifa yoyote kwa zile za [InputLine](input-line.md): `value` ni maandishi, mojawapo ya `choices` za kitufe au kile ilichowekewa mwanzoni. Orodha ni `choices` za `History` iliyounganishwa.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Kitufe chochote isipokuwa hivi vilivyo hapa chini, Enter ikiwemo | Hukunjua orodha; kitufe cha herufi inayochapishwa pia huanzisha utafutaji wake, kwa hiyo `ro` hufika kwenye `root` |
| Tab, Shift+Tab, Esc, Alt+herufi | Huachiwa kisanduku cha mazungumzo |
| Up, Down | Huachiwa kisanduku cha mazungumzo |

Kubofya hukunjua orodha pia; kubandika kunakataliwa. Katika orodha iliyokunjuliwa, Enter au kubofya mara mbili huchukua kipengee na Esc huuacha mstari kama ulivyokuwa.

## Tazama pia

- [`ChoiceLine` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
