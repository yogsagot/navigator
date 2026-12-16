<!-- source: ff1567019586 -->
# ChoiceLine

Një rresht ku zgjidhet, kurrë nuk shkruhet: teksti i tij mund të vijë vetëm nga një listë e fiksuar, të cilën e hap
poshtë butoni `▐↓▌` pranë tij. Duket dhe merr fokusin si një [InputLine](input-line.md), kështu që një gabim shtypi
nuk mund të ndodhë. Shumica e kutive të dialogut e përdorin përmes [ChoiceField](choice-field.md), i cili shton
titullin dhe butonin.

![Një rresht zgjedhjeje që mban «root», me butonin e tij për hapjen e listës](../../en/widgets/shots/choice-line.svg)

## Në shënjim

Lista i përket butonit, një `History` të cilit i jepen `choices` dhe që lidhet me rreshtin:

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

## Në Python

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

`owner.drop()` e hap listën nga kodi; `owner.value` është zgjedhja.

## Vetitë

`ChoiceLine` nuk u shton asnjë veti atyre të [InputLine](input-line.md): `value` është teksti, një nga `choices` e
butonit ose ajo me të cilën u inicializua. Lista është `choices` e `History` së lidhur.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Çdo tast përveç këtyre më poshtë, përfshirë Enter | Hap listën; një tast i printueshëm nis edhe kërkimin në të, kështu që `ro` ndalet te `root` |
| Tab, Shift+Tab, Esc, Alt+shkronja | I lihen kutisë së dialogut |
| Up, Down | I lihen kutisë së dialogut |

Edhe një klikim e hap listën; një ngjitje refuzohet. Në listën e hapur, Enter ose një klikim i dyfishtë merr elementin,
ndërsa Esc e lë rreshtin siç ishte.

## Shihni edhe

- [`ChoiceLine` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
