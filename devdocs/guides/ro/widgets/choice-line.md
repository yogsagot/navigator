<!-- source: ff1567019586 -->
# ChoiceLine

O linie în care se alege, nu se tastează: textul ei poate veni doar dintr-o listă fixă, pe care o desfășoară butonul
`▐↓▌` de lângă ea. Arată și primește focusul ca o [InputLine](input-line.md), astfel că o greșeală de tastare nu se
poate produce. Cele mai multe casete de dialog o folosesc prin [ChoiceField](choice-field.md), care adaugă titlul și
butonul.

![O linie de alegere care conține „root”, cu butonul ei de desfășurare](../../en/widgets/shots/choice-line.svg)

## În marcaj

Lista aparține butonului, un `History` care primește `choices` și este legat de linie:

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

## În Python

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

`owner.drop()` desfășoară lista din cod; `owner.value` este alegerea.

## Proprietăți

`ChoiceLine` nu adaugă nicio proprietate la cele ale [InputLine](input-line.md): `value` este textul, una dintre
`choices` ale butonului sau valoarea inițială primită. Lista este `choices` al `History` legat.

## Taste

| Tastă | Ce face |
|---|---|
| Orice tastă în afară de cele de mai jos, inclusiv Enter | Desfășoară lista; o tastă tipăribilă pornește și căutarea în ea, astfel că `ro` ajunge la `root` |
| Tab, Shift+Tab, Esc, Alt+literă | Lăsate casetei de dialog |
| Up, Down | Lăsate casetei de dialog |

Un clic desfășoară și el lista; o lipire este refuzată. În lista desfășurată, Enter sau un dublu clic ia intrarea, iar
Esc lasă linia așa cum era.

## Vedeți și

- [`ChoiceLine` în referința bibliotecii](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
