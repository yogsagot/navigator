<!-- source: c05477d6bb32 -->
# Button

Okvir koji se pritišće, s centriranim natpisom i sjenom od polublokova: Turbo Visionov `TButton` kako ga crta DOS
Navigator. `►` i `◄` označavaju gumb koji bi pritisnula tipka Enter. Kad ga pritisnete, traži svoju naredbu `command`
ili odašilje klik.

![Dijaloški okvir s gumbom Browse pokraj polja, iznad gumba OK i Cancel](../../en/widgets/shots/button.svg)

## U označavanju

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

Gumb je visok dva retka (lice i sjena) i stupac širi od svojeg lica. `on_click:` je rukovatelj od jednog retka; bez
tog retka klik na dijete s `id` stiže do Python polovice kao `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## U Pythonu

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

Gumb koji umjesto odašiljanja klika pokreće naredbu prima je kao `command=`: klasu ili instancu naredbe, koja se traži
onako kako bi je tražila tipka ili stavka izbornika.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `text` | `""` | Natpis, s jednim nizom `~A~` koji označava slovo koje ga pritišće. |
| `default` | `False` | Pritišće li Enter ovaj gumb s bilo kojeg mjesta u dijaloškom okviru. Jedan po dijaloškom okviru. |
| `command` | `None` | Klasa ili instanca naredbe koja se traži pri pritisku; `None` umjesto toga odašilje klik. |
| `flat` | `False` | Crta se bez sjene, lice ispunjava pravokutnik: malen gumb od jednog retka pokraj retka za unos. |
| `down` | `False` | Crta li se pritisnut: držan mišem ili tipkom Space. |

## Događaji i tipke

| Događaj | Kada |
|---|---|
| `ClickEvent` (`on_click`) | Pritisnut tipkom Enter, Space, svojim Alt+slovom ili klikom, a nema `command` |

| Tipka | Što radi |
|---|---|
| Enter, Space | Pritišće ga; Space klikne kad se tipka otpusti |
| Alt+slovo | Uzima tipkovnicu i pritišće, s bilo kojeg mjesta u dijaloškom okviru |
| Left, Up, Right, Down | Tipkovnica na susjedni gumb u retku |

Klik dolazi kad se tipka miša otpusti iznad gumba. Njegov savjet (tooltip) navodi tipke koje ga pritišću.

## Vidi također

- [`Button` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md), [Događaji, naredbe i tipke](../05-events-commands-keys.md)
