<!-- source: a743ccc0260b -->
# Modal

Nepremično, centrirano polje z okvirjem, ki zadrži ves vnos, dokler se ne zapre: okvir, naslov in ikona za zapiranje,
ki jih ima vsak [Dialog](dialog.md), brez gumbov in odgovora. Uporabite ga za polje, ki nekaj kaže in ga odstrani
koda, na primer „počakajte“; za vse, kar sprašuje, uporabite `Dialog`.

![Modalno polje, ki pravi, da bere imenik](../../en/widgets/shots/modal.svg)

## V oznakah

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Velikost je vezana na `modal_width` in `modal_height`, polje pa je centrirano: nastavite ti dve, nikoli `width` in
`height`, sicer se polje ob prikazu raztegne čez ves zaslon.

## V Pythonu

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalno polje nima `execute()`: postavite ga z aplikacijino metodo `overlay()` in ga odstranite s `close()`. Tipke in
kliki zunaj njega, dokler je prikazano, ne dosežejo ničesar, fokus pa se ob zaprtju vrne tja, kjer je bil.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `title` | `""` | Na sredini zgornjega roba, s presledkom na vsaki strani. |
| `modal_width`, `modal_height` | `50`, `10` | Velikost, ki jo zahteva; je centrirano. |
| `closable` | `True` | Ali je narisan kot `[■]` in ali klik nanj zapre polje. |
| `first_focus` | `None` | Kontrolnik, ki prvi dobi tipkovnico, ali prvi v vrstnem redu tipke Tab. |
| `help_topic` | `""` | Kaj kaže F1, dokler je tipkovnica tukaj. |

Slogovne lastnosti: `border` (privzeto `double`) in dela `::title` ter `::icon`. Modalno polje meče senco.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Alt+črka | Aktivira kontrolnik, katerega napis to črko označi z `~` |

Tab in Esc pripadata [Dialog](dialog.md); golo modalno polje ju prepusti svojim kontrolnikom.

## Glejte tudi

- [`Modal` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
