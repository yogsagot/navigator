<!-- source: bb334b16b18d -->
# Control

Základ všeho, čemu dialogové okno může předat klávesnici: focusovatelný pohled Turbo Vision. `Control` je
[Widget](widget.md), který přijímá fokus, pokud není zakázán, reaguje na své písmeno `~X~` a přijímá své deklarované
vlastnosti jako klíčové argumenty konstruktoru. Odvoďte od něj podtřídu pro ovládací prvek, který knihovna nemá.

![Dialogové okno s krokovým polem pro množství postaveným na Control a tlačítkem OK](../../en/widgets/shots/control.svg)

## Ve značkování

Značkovací polovina ovládacího prvku deklaruje, co drží; jak se vykresluje a co dělají klávesy, patří ručně psané
polovině (`stepper.py` vedle `stepper.nml`):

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

Umístěný v dialogovém okně se chová jako každý ovládací prvek: `Stepper:` s `text: "~Q~uantity"` a `value: 3`, a
pořadí klávesy Tab v dialogovém okně, jeho písmeno i `disabled` fungují hned.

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

`take_declared` je to, co umožňuje zápis `Stepper(value=3)`: každá reaktivní hodnota, kterou třída deklaruje, je
klíčový argument. Klávesnici dostane první ovládací prvek dialogového okna, proto obrázek ukazuje krokové pole s
fokusem.

Šablona stylů jej styluje podle názvu třídy, jejích částí a stavů (vlastní proměnné motivu jej drží ve vzhledu
dialogového okna):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Co přidává k Widget

| Jméno | Co to je |
|---|---|
| `accepts_focus` | Atribut třídy: zda by převzal klávesnici, kdyby byl povolen. U [Label](label.md) `False`. |
| `disabled` | Vyřadí jej z pořadí klávesy Tab a zašedí jej; `inert` je pravdivé, dokud je zakázán on nebo některý předek. |
| `can_focus` | Navázáno na `accepts_focus and not inert`: čtěte jej, nepřiřazujte do něj. |
| `key` | Co upravuje, podle jména, pro stránku, která podle něj své ovládací prvky naplňuje a sbírá. |
| `shortcut` | Vypočítaná hodnota: písmeno `~letter~` z jeho `text`, malými písmeny, nebo `""`. |
| `shortcut_match(letter)` | Zda k němu písmeno právě teď dorazí. |
| `activate(letter)` | Co písmeno udělá: přesune fokus, pokud podtřída neříká víc (tlačítko se stiskne). |
| `on_mouse_click` | Při stisku levého tlačítka přesune fokus a nic si nenárokuje: v přepsané metodě jej volejte jako první. |

`parse_shortcut("~O~K")` vrátí `("OK", 0, "o")`; `shortcut_runs` a `draw_caption` vykreslí popisek se zvýrazněným
písmenem jediným voláním.

## Viz také

- [`Control` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), ovládací prvek za zaškrtávacími poli a přepínači
- [Widget](widget.md) a [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
