<!-- source: bb334b16b18d -->
# Control

Osnova svega u što dijaloški okvir može postaviti tipkovnicu: fokusabilni pogled (view) iz Turbo Visiona. `Control`
je [Widget](widget.md) koji prima fokus osim ako je onemogućen, odgovara na svoje slovo `~X~` i prima svoja
deklarirana svojstva kao ključne argumente konstruktora. Izvedite podklasu iz njega za kontrolu koju knjižnica nema.

![Dijaloški okvir s brojačem količine, izgrađenim na klasi Control, i gumbom OK](../../en/widgets/shots/control.svg)

## U označavanju

Polovica kontrole u označavanju deklarira što kontrola sadrži; kako se iscrtava i što rade tipke pripada ručno
pisanoj polovici (`stepper.py` uz `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Postavljena u dijaloški okvir ponaša se kao svaka kontrola: `Stepper:` s `text: "~Q~uantity"` i `value: 3`, a
redoslijed tipke Tab u dijaloškom okviru, njezino slovo i `disabled` odmah rade.

## U Pythonu

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` je ono što omogućuje da `Stepper(value=3)` radi: svaka reaktivna vrijednost koju klasa deklarira
ključni je argument. Prva kontrola dijaloškog okvira prima tipkovnicu, pa slika prikazuje brojač u fokusu.

Stilska tablica stilizira ga prema nazivu klase, njegovim dijelovima i stanjima (vlastite varijable teme zadržavaju ga
u izgledu dijaloškog okvira):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Što dodaje klasi Widget

| Naziv | Što je |
|---|---|
| `accepts_focus` | Atribut klase: bi li primio tipkovnicu da je omogućen. `False` za [Label](label.md). |
| `disabled` | Uklanja ga iz redoslijeda tipke Tab i zasivljuje ga; `inert` je istinit dok je on ili neki predak onemogućen. |
| `can_focus` | Vezan na `accepts_focus and not inert`: čitajte ga, ne dodjeljujte mu vrijednost. |
| `key` | Ono što uređuje, po nazivu, za stranicu koja po njemu daje početne vrijednosti svojim kontrolama i prikuplja ih. |
| `shortcut` | Izračunata vrijednost: slovo `~letter~` iz njegova `text`, malim slovom, ili `""`. |
| `shortcut_match(letter)` | Dopire li slovo sada do njega. |
| `activate(letter)` | Što slovo radi: daje fokus, osim ako podklasa kaže više (gumb se pritisne). |
| `on_mouse_click` | Daje fokus na pritisak lijeve tipke i ništa ne preuzima: iz nadjačane metode pozovite ga prvo. |

`parse_shortcut("~O~K")` daje `("OK", 0, "o")`; `shortcut_runs` i `draw_caption` iscrtavaju natpis s istaknutim
slovom u jednom pozivu.

## Vidi također

- [`Control` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrola iza potvrdnih okvira i izbornih gumba
- [Widget](widget.md) i [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
