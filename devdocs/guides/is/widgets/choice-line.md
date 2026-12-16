<!-- source: ff1567019586 -->
# ChoiceLine

Lína sem valið er í, aldrei slegið inn í: texti hennar getur aðeins komið úr föstum lista, sem `▐↓▌` hnappurinn við
hlið hennar fellir niður. Hún lítur út og tekur við fókus eins og [InputLine](input-line.md), svo að innsláttarvilla
getur ekki orðið. Flestir svargluggar nota hana í gegnum [ChoiceField](choice-field.md), sem bætir við yfirskriftinni
og hnappnum.

![Vallína sem geymir „root“, með fellihnappinn sinn](../../en/widgets/shots/choice-line.svg)

## Í ívafi

Listinn tilheyrir hnappnum, `History` sem fær `choices` og er tengdur línunni:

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

## Í Python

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

`owner.drop()` fellir listann niður úr kóða; `owner.value` er valið.

## Eiginleikar

`ChoiceLine` bætir engum eiginleika við eiginleika [InputLine](input-line.md): `value` er textinn, eitt af `choices`
hnappsins eða það sem línan fékk sem upphafsgildi. Listinn er `choices` tengda `History`.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Hvaða lykill sem er annar en þeir hér fyrir neðan, Enter meðtalinn | Fellir listann niður; prentanlegur lykill byrjar líka leit í honum, svo að `ro` lendir á `root` |
| Tab, Shift+Tab, Esc, Alt+stafur | Látnir svarglugganum eftir |
| Up, Down | Látnir svarglugganum eftir |

Smellur fellir listann líka niður; límingu er hafnað. Í felldum listanum tekur Enter eða tvísmellur færsluna og Esc
skilur línuna eftir eins og hún var.

## Sjá einnig

- [`ChoiceLine` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
