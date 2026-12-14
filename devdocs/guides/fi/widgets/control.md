<!-- source: bb334b16b18d -->
# Control

Kaiken sen kanta, mihin valintaikkuna voi siirtää näppäimistön: Turbo Visionin kohdistettava näkymä. `Control` on
[Widget](widget.md), joka ottaa kohdistuksen, ellei se ole poissa käytöstä, vastaa `~X~`-kirjaimeensa ja ottaa
esitellyt ominaisuutensa konstruktorin avainsana-argumentteina. Periytä siitä ohjausobjekti, jota kirjastossa ei ole.

![Valintaikkuna, jossa on Controlin päälle rakennettu määrän säädin ja OK-painike](../../en/widgets/shots/control.svg)

## Merkintäkielellä

Ohjausobjektin merkintäpuoli esittelee sen, mitä se sisältää; se, miten se piirtyy ja mitä näppäimet tekevät, kuuluu
käsin kirjoitetulle puoliskolle (`stepper.py` tiedoston `stepper.nml` vieressä):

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

Valintaikkunaan sijoitettuna se on kuin mikä tahansa ohjausobjekti: `Stepper:`, jolla on `text: "~Q~uantity"` ja
`value: 3`, ja valintaikkunan Tab-järjestys, sen kirjain ja `disabled` toimivat heti.

## Pythonilla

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

`take_declared` on se, mikä saa `Stepper(value=3)`:n toimimaan: jokainen luokan esittelemä reaktiivinen arvo on
avainsana-argumentti. Valintaikkunan ensimmäinen ohjausobjekti saa näppäimistön, joten kuvassa säädin on kohdistettu.

Tyylitiedosto tyylittelee sen luokan nimen, osien ja tilojen mukaan (teeman omat muuttujat pitävät sen valintaikkunan
näköisenä):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Mitä se lisää Widgetiin

| Nimi | Mikä se on |
|---|---|
| `accepts_focus` | Luokka-attribuutti: ottaisiko se näppäimistön, jos se olisi käytössä. `False` [Label](label.md)-widgetillä. |
| `disabled` | Poistaa sen Tab-järjestyksestä ja harmaannuttaa sen; `inert` on tosi, kun se tai jokin sen esivanhemmista on poissa käytöstä. |
| `can_focus` | Sidottu lausekkeeseen `accepts_focus and not inert`: lue sitä, älä aseta. |
| `key` | Mitä se muokkaa, nimeltä, sivulle, joka alustaa ja kerää ohjausobjektinsa sen mukaan. |
| `shortcut` | Laskettu arvo: sen `text`-ominaisuuden `~kirjain~` pienenä kirjaimena, tai `""`. |
| `shortcut_match(letter)` | Ulottuuko kirjain siihen nyt. |
| `activate(letter)` | Mitä kirjain tekee: kohdistaa, ellei aliluokka määrää muuta (painike painuu). |
| `on_mouse_click` | Kohdistaa vasemmasta painalluksesta eikä ota tapahtumaa itselleen: kutsu sitä ensin korvaavasta metodista. |

`parse_shortcut("~O~K")` antaa `("OK", 0, "o")`; `shortcut_runs` ja `draw_caption` piirtävät tekstin korostettuine
kirjaimineen yhdellä kutsulla.

## Katso myös

- [`Control` kirjastoviitteessä](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), valintaruutujen ja valintapainikkeiden taustalla oleva ohjausobjekti
- [Widget](widget.md) ja [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
