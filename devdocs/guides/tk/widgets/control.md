<!-- source: bb334b16b18d -->
# Control

Dialog penjiresiniň klawiaturany berip bilýän ähli zadynyň esasy: Turbo Vision-yň fokus alyp bilýän görnüşi (view).
`Control` öçürilmedik bolsa fokus alýan, öz `~X~` harpyna jogap berýän we yglan edilen häsiýetlerini konstruktoryň
açar sözli argumentleri hökmünde kabul edýän [Widget](widget.md)-dir. Kitaphanada ýok dolandyryş elementi üçin ondan
kiçi klas alyň.

![Control-yň üstünde gurlan san üýtgedijili (stepper) we OK düwmeli dialog penjiresi](../../en/widgets/shots/control.svg)

## Belgilemede

Dolandyryş elementiniň belgileme ýarymy onuň näme saklaýandygyny yglan edýär; onuň nähili çyzylýandygy we
düwmeleriň näme edýändigi el bilen ýazylan ýarymyň işidir (`stepper.nml`-iň ýanyndaky `stepper.py`):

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

Dialog penjiresine goýlanda ol islendik dolandyryş elementi ýalydyr: `text: "~Q~uantity"`, `value: 3` bilen
`Stepper:`, we dialog penjiresiniň Tab tertibi, onuň harpy we `disabled` derrew işleýär.

## Python-da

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

`Stepper(value=3)`-iň işlemegine `take_declared` mümkinçilik berýär: klasyň yglan edýän her reaktiw bahasy açar sözli
argumentdir. Klawiaturany dialog penjiresiniň birinji dolandyryş elementi alýar, şonuň üçin suratda san üýtgediji
fokusda görünýär.

Stil tablisasy ony klasynyň ady, bölekleri we ýagdaýlary boýunça bezeýär (temanyň öz üýtgeýänleri ony dialog
penjiresiniň görnüşinde saklaýar):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget-e näme goşýar

| At | Näme |
|---|---|
| `accepts_focus` | Klas atributy: açyk bolsa klawiaturany aljakdygy. [Label](label.md) üçin `False`. |
| `disabled` | Ony Tab tertibinden çykarýar we çal edýär; ol ýa-da onuň ata-babasy öçürilen wagty `inert` dogrudyr. |
| `can_focus` | `accepts_focus and not inert`-e baglanan: ony okaň, baha bermäň. |
| `key` | Onuň näme düzedýändigi, at boýunça; dolandyryş elementlerine şol at boýunça başlangyç baha berýän we olary ýygnaýan sahypa üçin. |
| `shortcut` | Hasaplanýan baha: onuň `text`-iniň `~harpy~`, kiçi harp bilen, ýa-da `""`. |
| `shortcut_match(letter)` | Harpyň häzir oňa ýetýändigi. |
| `activate(letter)` | Harpyň näme edýändigi: kiçi klas başga zat diýmese, fokus bermek (düwme basylýar). |
| `on_mouse_click` | Çep basyşda fokus berýär we hiç zady özüne almaýar: gaýtadan kesgitleýän metoddan ony ilki çagyryň. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` berýär; `shortcut_runs` we `draw_caption` ýazgyny onuň harpy bilen bir
çagyryşda ýagtyldyp çyzýar.

## Şeýle hem serediň

- [`Control` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), belgi gutularynyň we radio düwmeleriň aňyrsyndaky dolandyryş elementi
- [Widget](widget.md) we [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
