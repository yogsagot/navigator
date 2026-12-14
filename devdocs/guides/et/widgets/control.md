<!-- source: bb334b16b18d -->
# Control

Kõige selle alus, kuhu dialoogiaken saab klaviatuuri suunata: Turbo Visioni fookust vastu võttev vaade. `Control` on
[Widget](widget.md), mis võtab fookuse, kui see pole keelatud, vastab oma tähele `~X~` ja võtab oma deklareeritud
omadused vastu konstruktori võtmesõnaargumentidena. Tehke sellest alamklass juhtelemendi jaoks, mida teegis pole.

![Dialoogiaken klassile Control ehitatud kogusesammuti ja nupuga OK](../../en/widgets/shots/control.svg)

## Märgistuses

Juhtelemendi märgistuspool deklareerib, mida see hoiab; kuidas see joonistab ja mida klahvid teevad, on käsitsi
kirjutatud poole asi (`stepper.py` faili `stepper.nml` kõrval):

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

Dialoogiaknasse paigutatuna on see nagu iga teine juhtelement: `Stepper:` koos `text: "~Q~uantity"` ja `value: 3`
ning dialoogi Tab-järjekord, selle täht ja `disabled` toimivad kohe.

## Pythonis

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

`take_declared` on see, mis paneb `Stepper(value=3)` tööle: iga reaktiivne väärtus, mille klass deklareerib, on
võtmesõnaargument. Dialoogi esimene juhtelement võtab klaviatuuri, seepärast näitab pilt sammutit fookuses.

Stiilileht kujundab seda klassinime, osade ja olekute järgi (teema enda muutujad hoiavad selle dialoogi ilmes):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Mida see lisab klassile Widget

| Nimi | Mis see on |
|---|---|
| `accepts_focus` | Klassi atribuut: kas see võtaks lubatuna klaviatuuri. [Label](label.md) puhul `False`. |
| `disabled` | Võtab selle Tab-järjekorrast välja ja muudab halliks; `inert` on tõene, kuni see või mõni selle eellane on keelatud. |
| `can_focus` | Seotud avaldisega `accepts_focus and not inert`: lugege seda, ärge omistage. |
| `key` | Mida see redigeerib, nime järgi, lehe jaoks, mis annab oma juhtelementidele selle järgi algväärtused ja kogub need kokku. |
| `shortcut` | Arvutatud: selle omaduse `text` täht `~letter~` väiketähena või `""`. |
| `shortcut_match(letter)` | Kas täht jõuab praegu selleni. |
| `activate(letter)` | Mida täht teeb: annab fookuse, kui alamklass ei ütle rohkemat (nupp vajutatakse alla). |
| `on_mouse_click` | Annab vasakklõpsul fookuse ega võta midagi enda kanda: kutsuge see ülekirjutuses esimesena välja. |

`parse_shortcut("~O~K")` annab `("OK", 0, "o")`; `shortcut_runs` ja `draw_caption` joonistavad pealdise koos
esiletõstetud tähega ühe väljakutsega.

## Vaata ka

- [`Control` teegi teatmikus](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), juhtelement märkeruutude ja raadionuppude taga
- [Widget](widget.md) ja [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
