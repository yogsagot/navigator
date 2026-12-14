<!-- source: ff1567019586 -->
# ChoiceLine

Egy sor, amelybe választani lehet, gépelni soha: a szövege csak egy rögzített listából származhat, amelyet a mellette
lévő `▐↓▌` gomb legördít. Úgy néz ki és úgy kap fókuszt, mint egy [InputLine](input-line.md), így elgépelés nem
fordulhat elő. A legtöbb párbeszédablak a [ChoiceField](choice-field.md) révén használja, amely hozzáadja a feliratot
és a gombot.

![Egy választósor „root” értékkel, a legördítő gombjával](../../en/widgets/shots/choice-line.svg)

## A jelölőnyelvben

A lista a gombé: egy `History`, amely `choices` értéket kap, és a sorhoz van kapcsolva:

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

## Pythonban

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

Az `owner.drop()` kódból gördíti le a listát; az `owner.value` a választás.

## Tulajdonságok

A `ChoiceLine` nem ad tulajdonságot az [InputLine](input-line.md) tulajdonságaihoz: a `value` a szöveg, a gomb
`choices` értékeinek egyike, vagy az, amellyel kezdőértéket kapott. A lista a kapcsolt `History` `choices` értéke.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Bármely billentyű az alábbiakon kívül, az Enter is | Legördíti a listát; egy nyomtatható billentyű a keresését is elindítja, így a `ro` a `root` elemre ugrik |
| Tab, Shift+Tab, Esc, Alt+betű | A párbeszédablakra marad |
| Up, Down | A párbeszédablakra marad |

Egy kattintás is legördíti a listát; a beillesztést elutasítja. A legördített listában az Enter vagy egy dupla
kattintás átveszi az elemet, az Esc pedig úgy hagyja a sort, ahogy volt.

## Lásd még

- [`ChoiceLine` a könyvtári referenciában](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
