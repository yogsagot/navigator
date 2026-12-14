<!-- source: ff1567019586 -->
# ChoiceLine

Wiersz, w którym się wybiera, a nigdy nie pisze: jego tekst może pochodzić tylko ze stałej listy, którą rozwija
przycisk `▐↓▌` obok. Wygląda i przyjmuje fokus jak [InputLine](input-line.md), więc literówka nie jest możliwa.
Większość okien dialogowych używa go przez [ChoiceField](choice-field.md), który dodaje podpis i przycisk.

![Wiersz wyboru zawierający „root”, z przyciskiem rozwijania](../../en/widgets/shots/choice-line.svg)

## W znacznikach

Lista należy do przycisku, `History` z podanymi `choices` i połączonego z wierszem:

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

## W Pythonie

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

`owner.drop()` rozwija listę z kodu; `owner.value` to wybrana pozycja.

## Właściwości

`ChoiceLine` nie dodaje żadnej właściwości do tych z [InputLine](input-line.md): `value` to tekst, jedna z `choices`
przycisku albo to, czym go zainicjowano. Lista to `choices` połączonego `History`.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Każdy klawisz poza poniższymi, łącznie z Enter | Rozwija listę; klawisz drukowalny rozpoczyna też w niej wyszukiwanie, więc `ro` trafia na `root` |
| Tab, Shift+Tab, Esc, Alt+litera | Pozostawione oknu dialogowemu |
| Up, Down | Pozostawione oknu dialogowemu |

Kliknięcie również rozwija listę; wklejanie jest odrzucane. Na rozwiniętej liście Enter lub dwuklik przyjmuje pozycję,
a Esc zostawia wiersz bez zmian.

## Zobacz też

- [`ChoiceLine` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
