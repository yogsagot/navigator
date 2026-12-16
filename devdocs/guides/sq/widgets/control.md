<!-- source: bb334b16b18d -->
# Control

Baza e gjithçkaje ku një kuti dialogu mund ta çojë tastierën: pamja e fokusueshme e Turbo Vision. Një `Control` është
një [Widget](widget.md) që merr fokusin përveç kur është i çaktivizuar, i përgjigjet shkronjës së vet `~X~` dhe i merr
vetitë e deklaruara si argumente me fjalë kyçe të konstruktorit. Krijoni një nënklasë të tij për një kontroll që
biblioteka nuk e ka.

![Një kuti dialogu me një numërues sasie, ndërtuar mbi Control, dhe një buton OK](../../en/widgets/shots/control.svg)

## Në shënjim

Gjysma e shënjimit të një kontrolli deklaron çfarë mban; si vizatohet dhe çfarë bëjnë tastet i takon gjysmës së
shkruar me dorë (`stepper.py` pranë `stepper.nml`):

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

I vendosur në një kuti dialogu, ai është si çdo kontroll tjetër: `Stepper:` me `text: "~Q~uantity"`, `value: 3`, dhe
radha e Tab-it e kutisë së dialogut, shkronja e tij dhe `disabled` funksionojnë menjëherë.

## Në Python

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

`take_declared` është ajo që e bën `Stepper(value=3)` të funksionojë: çdo vlerë reaktive që deklaron klasa është një
fjalë kyçe. Kontrolli i parë i kutisë së dialogut merr tastierën, prandaj figura e tregon numëruesin të fokusuar.

Një fletë stili e stilizon sipas emrit të klasës, pjesëve dhe gjendjeve të tij (ndryshoret e vetë temës e mbajnë në
pamjen e kutisë së dialogut):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Çfarë i shton Widget-it

| Emri | Çfarë është |
|---|---|
| `accepts_focus` | Atribut klase: nëse do ta merrte tastierën kur të jetë i aktivizuar. `False` për një [Label](label.md). |
| `disabled` | E nxjerr nga radha e Tab-it dhe e bën gri; `inert` është i vërtetë sa kohë që ai ose një paraardhës është i çaktivizuar. |
| `can_focus` | I lidhur me `accepts_focus and not inert`: lexojeni, mos ia caktoni. |
| `key` | Çfarë redakton, sipas emrit, për një faqe që i mbush dhe i mbledh kontrollet e veta sipas tij. |
| `shortcut` | E llogaritur: shkronja `~letter~` e `text`-it të tij, me shkronjë të vogël, ose `""`. |
| `shortcut_match(letter)` | Nëse shkronja e arrin atë tani. |
| `activate(letter)` | Çfarë bën shkronja: fokusim, përveç kur një nënklasë thotë më shumë (një buton shtypet). |
| `on_mouse_click` | Fokuson me një shtypje të majtë dhe nuk pretendon asgjë: thirreni së pari nga një mbishkrim. |

`parse_shortcut("~O~K")` jep `("OK", 0, "o")`; `shortcut_runs` dhe `draw_caption` vizatojnë një titull me shkronjën e
theksuar në një thirrje të vetme.

## Shihni edhe

- [`Control` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrolli pas kutive të zgjedhjes dhe butonave radio
- [Widget](widget.md), dhe [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
