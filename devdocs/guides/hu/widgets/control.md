<!-- source: bb334b16b18d -->
# Control

Mindennek az alapja, amibe egy párbeszédablak a billentyűzetet adhatja: a Turbo Vision fókuszálható nézete. A
`Control` olyan [Widget](widget.md), amely fókuszt kap, hacsak nincs letiltva, válaszol a `~X~` betűjére, és a
deklarált tulajdonságait konstruktor-kulcsszóargumentumként veszi át. Származtasson tőle alosztályt, ha olyan
vezérlőelemre van szüksége, amely a könyvtárban nincs meg.

![Egy párbeszédablak a Control-ra épülő mennyiségléptetővel és egy OK gombbal](../../en/widgets/shots/control.svg)

## A jelölőnyelvben

A vezérlőelem jelölésben írt fele deklarálja, mit tárol; hogy hogyan rajzol, és mit tesznek a billentyűk, az a
kézzel írt félre tartozik (`stepper.py` a `stepper.nml` mellett):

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

Egy párbeszédablakba helyezve úgy viselkedik, mint bármely vezérlőelem: `Stepper:` `text: "~Q~uantity"` és
`value: 3` értékkel, és a párbeszédablak Tab-sorrendje, a betűje és a `disabled` azonnal működik.

## Pythonban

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

A `take_declared` teszi lehetővé, hogy a `Stepper(value=3)` működjön: minden reaktív érték, amelyet az osztály
deklarál, kulcsszó. A billentyűzetet a párbeszédablak első vezérlőeleme kapja, ezért a képen a léptető van
fókuszban.

Egy stíluslap az osztályneve, a részei és az állapotai szerint stílusozza (a téma saját változói a
párbeszédablak megjelenésében tartják):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Amit a Widgethez hozzátesz

| Név | Mi ez |
|---|---|
| `accepts_focus` | Osztályattribútum: megkapná-e a billentyűzetet, ha engedélyezve van. Egy [Label](label.md) esetén `False`. |
| `disabled` | Kiveszi a Tab-sorrendből és kiszürkíti; az `inert` igaz, amíg ő maga vagy egy őse le van tiltva. |
| `can_focus` | Az `accepts_focus and not inert` kifejezéshez kötve: olvassa, de ne adjon neki értéket. |
| `key` | Amit szerkeszt, név szerint, egy olyan oldal számára, amely e név alapján tölti fel és gyűjti be a vezérlőelemeit. |
| `shortcut` | Számított érték: a `text` `~betűje~` kisbetűvel, vagy `""`. |
| `shortcut_match(letter)` | Eléri-e most a betű. |
| `activate(letter)` | Mit tesz a betű: fókuszál, hacsak egy alosztály nem mond többet (egy gomb lenyomódik). |
| `on_mouse_click` | Bal gombos lenyomásra fókuszál, és semmit sem foglal le magának: egy felülírásból hívja meg először. |

A `parse_shortcut("~O~K")` eredménye `("OK", 0, "o")`; a `shortcut_runs` és a `draw_caption` egyetlen hívással
rajzol ki egy feliratot, kiemelt betűvel.

## Lásd még

- [`Control` a könyvtári referenciában](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), a jelölőnégyzetek és választógombok mögötti vezérlőelem
- [Widget](widget.md), és [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
