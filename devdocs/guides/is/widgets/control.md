<!-- source: bb334b16b18d -->
# Control

Grunnurinn að öllu sem svargluggi getur sett lyklaborðið í: sýn Turbo Vision sem tekið getur við fókus. `Control` er
[Widget](widget.md) sem tekur við fókus nema hann sé óvirkur, svarar stafnum sínum `~X~` og tekur yfirlýsta
eiginleika sína sem lykilorðsrök smiðsins. Gerðu undirklasa af honum fyrir stýringu sem forritasafnið hefur ekki.

![Svargluggi með fjöldateljara, byggðum á Control, og hnappinum OK](../../en/widgets/shots/control.svg)

## Í ívafi

Ívafshelmingur stýringar lýsir því sem hún geymir; hvernig hún teiknast og hvað lyklar gera heyrir undir
handskrifaða helminginn (`stepper.py` við hlið `stepper.nml`):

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

Í svarglugga er hún eins og hver önnur stýring: `Stepper:` með `text: "~Q~uantity"`, `value: 3`, og Tab-röð
svargluggans, stafurinn hennar og `disabled` virka strax.

## Í Python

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

`take_declared` er það sem lætur `Stepper(value=3)` virka: hvert hvarfgjarnt gildi sem klasinn lýsir yfir er
lykilorðsrök. Fyrsta stýring svargluggans fær lyklaborðið, svo myndin sýnir teljarann með fókus.

Stílblað stílar hann eftir klasaheiti hans, hlutum og ástandi (eigin breytur þemans halda honum í útliti
svargluggans):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Það sem hann bætir við Widget

| Nafn | Hvað það er |
|---|---|
| `accepts_focus` | Klasaeigind: hvort hann tæki við lyklaborðinu ef hann væri virkur. `False` fyrir [Label](label.md). |
| `disabled` | Tekur hann úr Tab-röðinni og gráar hann; `inert` er satt meðan hann eða forfaðir hans er óvirkur. |
| `can_focus` | Bundið við `accepts_focus and not inert`: lestu það, úthlutaðu því ekki. |
| `key` | Það sem hann breytir, eftir nafni, fyrir síðu sem gefur stýringum sínum upphafsgildi og safnar þeim saman eftir því. |
| `shortcut` | Reiknað: `~letter~`-stafur `text`, með lágstaf, eða `""`. |
| `shortcut_match(letter)` | Hvort stafurinn nær til hans núna. |
| `activate(letter)` | Hvað stafurinn gerir: setur fókus á hann, nema undirklasi segi meira (hnappur ýtist niður). |
| `on_mouse_click` | Setur fókus við vinstri smell og eignar sér ekkert: kallaðu fyrst á það úr aðferð sem yfirskrifar það. |

`parse_shortcut("~O~K")` gefur `("OK", 0, "o")`; `shortcut_runs` og `draw_caption` teikna yfirskrift með auðkenndum
staf í einu kalli.

## Sjá einnig

- [`Control` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), stýringin á bak við gátreiti og valhnappa
- [Widget](widget.md), og [Svargluggar og stýringar](../09-dialogs-and-controls.md)
