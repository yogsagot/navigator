<!-- source: ff1567019586 -->
# ChoiceLine

Eilutė, į kurią reikšmė pasirenkama, bet niekada neįvedama: jos tekstas gali būti tik iš fiksuoto sąrašo, kurį
išskleidžia šalia esantis mygtukas `▐↓▌`. Ji atrodo ir fokusą gauna kaip [InputLine](input-line.md), todėl rašybos
klaida neįmanoma. Dauguma dialogo langų ją naudoja per [ChoiceField](choice-field.md), kuris prideda antraštę ir
mygtuką.

![Pasirinkimo eilutė su reikšme „root“ ir jos išskleidimo mygtuku](../../en/widgets/shots/choice-line.svg)

## Žymėjime

Sąrašas priklauso mygtukui – `History`, kuriam duoti `choices` ir kuris susietas su eilute:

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

## Python kalba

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

`owner.drop()` išskleidžia sąrašą iš kodo; `owner.value` yra pasirinkimas.

## Savybės

`ChoiceLine` prie [InputLine](input-line.md) savybių neprideda nė vienos: `value` yra tekstas, viena iš mygtuko
`choices` arba tai, kas buvo nustatyta iš pradžių. Sąrašas – susieto `History` savybė `choices`.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Bet kuris klavišas, išskyrus žemiau nurodytus, įskaitant Enter | Išskleidžia sąrašą; spausdinamas klavišas dar ir pradeda jame paiešką, todėl `ro` nuveda į `root` |
| Tab, Shift+Tab, Esc, Alt+raidė | Paliekami dialogo langui |
| Up, Down | Paliekami dialogo langui |

Sąrašą išskleidžia ir spustelėjimas; įklijavimas atmetamas. Išskleistame sąraše Enter arba dvigubas spustelėjimas
paima įrašą, o Esc palieka eilutę tokią, kokia ji buvo.

## Taip pat žr.

- [`ChoiceLine` bibliotekos žinyne](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
