<!-- source: ff1567019586 -->
# ChoiceLine

Eine Zeile, in die gewählt, nie getippt wird: Ihr Text kann nur aus einer festen Liste stammen, die die
Schaltfläche `▐↓▌` daneben aufklappt. Sie sieht aus wie eine [InputLine](input-line.md) und nimmt den Fokus wie
diese, sodass kein Tippfehler entstehen kann. Die meisten Dialoge verwenden sie über [ChoiceField](choice-field.md),
das die Beschriftung und die Schaltfläche hinzufügt.

![Eine Auswahlzeile mit "root" und ihrer Aufklapp-Schaltfläche](../../en/widgets/shots/choice-line.svg)

## In Markup

Die Liste gehört zur Schaltfläche, einer `History`, der `choices` gegeben und die mit der Zeile verknüpft ist:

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

## In Python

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

`owner.drop()` klappt die Liste aus dem Code auf; `owner.value` ist die Auswahl.

## Eigenschaften

`ChoiceLine` fügt den Eigenschaften der [InputLine](input-line.md) keine hinzu: `value` ist der Text, einer der
`choices` der Schaltfläche oder der Wert, mit dem sie vorbelegt wurde. Die Liste sind die `choices` der verknüpften
`History`.

## Tasten

| Taste | Wirkung |
|---|---|
| Jede Taste außer den unten genannten, Enter eingeschlossen | Klappt die Liste auf; eine druckbare Taste beginnt zudem ihre Suche, sodass `ro` auf `root` landet |
| Tab, Shift+Tab, Esc, Alt+Buchstabe | Dem Dialog überlassen |
| Up, Down | Dem Dialog überlassen |

Auch ein Klick klappt die Liste auf; ein Einfügen wird abgewiesen. In der aufgeklappten Liste übernehmen Enter oder
ein Doppelklick den Eintrag, und Esc lässt die Zeile, wie sie war.

## Siehe auch

- [`ChoiceLine` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
