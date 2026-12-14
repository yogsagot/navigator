<!-- source: c05477d6bb32 -->
# Button

Przycisk do naciśnięcia z wyśrodkowanym podpisem i cieniem z półbloków: `TButton` z Turbo Vision w takiej postaci,
w jakiej rysuje go DOS Navigator. `►` i `◄` oznaczają przycisk, który naciśnie Enter. Naciśnięty prosi o swoje
polecenie `command` albo emituje kliknięcie.

![Okno dialogowe z przyciskiem Browse obok pola, nad przyciskami OK i Cancel](../../en/widgets/shots/button.svg)

## W znacznikach

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Przycisk ma dwa wiersze wysokości (lico i cień) i jest o jedną kolumnę szerszy od swojego lica. `on_click:` to
jednowierszowa procedura obsługi; bez takiego wiersza kliknięcie dziecka z `id` trafia do połowy w Pythonie jako
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## W Pythonie

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Przycisk, który zamiast emitować kliknięcie uruchamia polecenie, przyjmuje je jako `command=`: klasę lub instancję
polecenia, o które prosi tak, jak prosiłby klawisz albo pozycja menu.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `text` | `""` | Podpis z jednym fragmentem `~A~` oznaczającym literę, która go naciska. |
| `default` | `False` | Czy Enter naciska ten przycisk z dowolnego miejsca okna dialogowego. Jeden na okno dialogowe. |
| `command` | `None` | Klasa lub instancja polecenia, o które prosi po naciśnięciu; `None` zamiast tego emituje kliknięcie. |
| `flat` | `False` | Rysowany bez cienia, z licem wypełniającym prostokąt: mały, jednowierszowy przycisk obok wiersza. |
| `down` | `False` | Czy jest rysowany jako wciśnięty: przytrzymany myszą lub spacją. |

## Zdarzenia i klawisze

| Zdarzenie | Kiedy |
|---|---|
| `ClickEvent` (`on_click`) | Naciśnięty przez Enter, spację, swoją kombinację Alt+litera lub kliknięcie, gdy nie ma `command` |

| Klawisz | Co robi |
|---|---|
| Enter, Space | Naciska go; spacja klika w chwili puszczenia |
| Alt+litera | Przejmuje klawiaturę i naciska, z dowolnego miejsca okna dialogowego |
| Left, Up, Right, Down | Przenosi klawiaturę do sąsiedniego przycisku w rzędzie |

Kliknięcie następuje, gdy przycisk myszy zostanie puszczony nad nim. Jego podpowiedź (tooltip) wymienia klawisze,
które go naciskają.

## Zobacz też

- [`Button` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md), [Zdarzenia, polecenia i klawisze](../05-events-commands-keys.md)
