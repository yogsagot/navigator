<!-- source: bb334b16b18d -->
# Control

Osnova vsega, v kar lahko pogovorno okno usmeri tipkovnico: fokusabilni pogled iz Turbo Visiona. `Control` je
[Widget](widget.md), ki prevzame fokus, razen če je onemogočen, se odzove na svojo črko `~X~` in sprejme svoje
deklarirane lastnosti kot ključne argumente konstruktorja. Izpeljite podrazred zanj, ko potrebujete kontrolnik, ki ga
knjižnica nima.

![Pogovorno okno s števnikom količine, zgrajenim na razredu Control, in gumbom OK](../../en/widgets/shots/control.svg)

## V oznakah

Polovica kontrolnika v oznakah deklarira, kaj hrani; kako se izriše in kaj naredijo tipke, pripada ročno napisani
polovici (`stepper.py` poleg `stepper.nml`):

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

V pogovornem oknu je kot vsak drug kontrolnik: `Stepper:` z `text: "~Q~uantity"` in `value: 3`, in vrstni red tipke
Tab v pogovornem oknu, njegova črka in `disabled` delujejo takoj.

## V Pythonu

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

`take_declared` je tisto, kar omogoči `Stepper(value=3)`: vsaka reaktivna vrednost, ki jo razred deklarira, je ključni
argument. Prvi kontrolnik pogovornega okna prevzame tipkovnico, zato slika kaže števnik s fokusom.

Slogovna datoteka ga oblikuje po imenu razreda, njegovih delih in stanjih (lastne spremenljivke teme ga ohranjajo v
videzu pogovornega okna):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Kaj doda razredu Widget

| Ime | Kaj je |
|---|---|
| `accepts_focus` | Atribut razreda: ali bi prevzel tipkovnico, če bi bil omogočen. `False` pri razredu [Label](label.md). |
| `disabled` | Ga izloči iz vrstnega reda tipke Tab in ga posivi; `inert` je resničen, dokler je onemogočen on ali kateri od prednikov. |
| `can_focus` | Vezan na `accepts_focus and not inert`: berite ga, ne prirejajte mu vrednosti. |
| `key` | Kaj ureja, po imenu, za stran, ki po njem nastavi začetne vrednosti kontrolnikov in jih zbere. |
| `shortcut` | Izračunana vrednost: črka `~letter~` iz njegovega `text`, z malo začetnico, ali `""`. |
| `shortcut_match(letter)` | Ali ga črka trenutno doseže. |
| `activate(letter)` | Kaj naredi črka: premakne fokus nanj, razen če podrazred določi več (gumb se pritisne). |
| `on_mouse_click` | Ob pritisku levega gumba prevzame fokus in ničesar ne zahteva zase: v prepisani metodi ga pokličite najprej. |

`parse_shortcut("~O~K")` vrne `("OK", 0, "o")`; `shortcut_runs` in `draw_caption` izrišeta napis z označeno črko v
enem klicu.

## Glejte tudi

- [`Control` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrolnik za potrditvenimi polji in izbirnimi gumbi
- [Widget](widget.md) in [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
