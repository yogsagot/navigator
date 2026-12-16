<!-- source: ff1567019586 -->
# ChoiceLine

Aukeratuz betetzen den lerroa, inoiz ez idatziz: haren testua zerrenda finko batetik bakarrik etor daiteke, alboko `▐↓▌` botoiak zabaltzen duen zerrendatik. [InputLine](input-line.md) baten itxura du eta hark bezala hartzen du fokua, beraz idazketa-akatsik ezin da gertatu. Elkarrizketa-koadro gehienek [ChoiceField](choice-field.md) bidez erabiltzen dute, etiketa eta botoia gehitzen dizkiona.

![«root» duen aukera-lerroa, bere zabaltze-botoiarekin](../../en/widgets/shots/choice-line.svg)

## Markaketan

Zerrenda botoiarena da: `choices` duen eta lerroari lotuta dagoen `History` bat:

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

## Pythonen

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

`owner.drop()` metodoak zerrenda kodetik zabaltzen du; `owner.value` da aukera.

## Propietateak

`ChoiceLine` klaseak ez dio propietaterik gehitzen [InputLine](input-line.md) klaseari: `value` testua da, botoiaren `choices` zerrendako bat edo hasierako balio gisa emandakoa. Zerrenda lotutako `History` widgetaren `choices` da.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Behekoez gain beste edozein tekla, Enter barne | Zerrenda zabaltzen du; tekla inprimagarri batek bilaketa ere hasten du, beraz `ro` idatzita `root` elementura iristen da |
| Tab, Shift+Tab, Esc, Alt+letra | Elkarrizketa-koadroari uzten zaizkio |
| Up, Down | Elkarrizketa-koadroari uzten zaizkio |

Klik batek ere zerrenda zabaltzen du; itsastea baztertu egiten da. Zabaldutako zerrendan, Enter teklak edo klik bikoitzak sarrera hartzen du, eta Esc teklak lerroa zegoen bezala uzten du.

## Ikusi hauek ere

- [`ChoiceLine` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
