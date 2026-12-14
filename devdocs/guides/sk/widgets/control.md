<!-- source: bb334b16b18d -->
# Control

Základ všetkého, do čoho môže dialógové okno presunúť klávesnicu: zamerateľné zobrazenie (view) z Turbo Vision.
`Control` je [Widget](widget.md), ktorý prijíma fokus, pokiaľ nie je zakázaný, reaguje na svoje písmeno `~X~` a svoje
deklarované vlastnosti preberá ako kľúčové slová konštruktora. Odvoďte od neho podtriedu pre ovládací prvok, ktorý
knižnica nemá.

![Dialógové okno s krokovačom množstva postaveným na Control a tlačidlom OK](../../en/widgets/shots/control.svg)

## V značkovaní

Značkovacia polovica ovládacieho prvku deklaruje, čo prvok drží; ako sa vykresľuje a čo robia klávesy, patrí ručne
písanej polovici (`stepper.py` vedľa `stepper.nml`):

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

Umiestnený v dialógovom okne sa správa ako každý ovládací prvok: `Stepper:` s `text: "~Q~uantity"`, `value: 3`, a
poradie klávesu Tab v dialógovom okne, jeho písmeno aj `disabled` fungujú hneď.

## V Pythone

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

Práve `take_declared` umožňuje, aby `Stepper(value=3)` fungovalo: každá reaktívna hodnota, ktorú trieda deklaruje,
je kľúčovým slovom. Klávesnicu dostane prvý ovládací prvok dialógového okna, preto obrázok ukazuje krokovač s
fokusom.

Šablóna štýlov ho štýluje podľa názvu triedy, jeho častí a stavov (vlastné premenné témy ho udržia vo vzhľade
dialógového okna):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Čo pridáva k Widget

| Názov | Čo to je |
|---|---|
| `accepts_focus` | Atribút triedy: či by prvok prijal klávesnicu, keby bol povolený. Pri [Label](label.md) je `False`. |
| `disabled` | Vyradí prvok z poradia klávesu Tab a zošedí ho; `inert` je pravdivé, kým je zakázaný on alebo niektorý jeho predok. |
| `can_focus` | Naviazané na `accepts_focus and not inert`: čítajte ho, nepriraďujte doň. |
| `key` | Čo prvok upravuje, podľa názvu, pre stránku, ktorá podľa neho naplní a zozbiera svoje ovládacie prvky. |
| `shortcut` | Vypočítaná hodnota: písmeno `~letter~` z jeho `text`, malým písmom, alebo `""`. |
| `shortcut_match(letter)` | Či sa písmeno k prvku práve teraz dostane. |
| `activate(letter)` | Čo písmeno spraví: presunie fokus, pokiaľ podtrieda neurčí viac (tlačidlo sa stlačí). |
| `on_mouse_click` | Pri stlačení ľavého tlačidla presunie fokus a nič si nenárokuje: v prepísanej metóde ho zavolajte ako prvé. |

`parse_shortcut("~O~K")` vráti `("OK", 0, "o")`; `shortcut_runs` a `draw_caption` vykreslia popis so zvýrazneným
písmenom jedným volaním.

## Pozri tiež

- [`Control` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), ovládací prvok za začiarkavacími políčkami a prepínačmi
- [Widget](widget.md) a [Dialógové okná](../09-dialogs-and-controls.md)
