<!-- source: bb334b16b18d -->
# Control

Bingeha her tiştê ku diyalogek dikare klavyeyê bide wê: view-a Turbo Vision-ê ya ku fokusê digire. `Control`
[Widget](widget.md)-ek e ku fokusê digire eger neçalak nebe, bersiva tîpa xwe ya `~X~` dide û taybetmendiyên xwe
yên danezandî wekî keyword-ên constructor-ê digire. Ji bo kontroleke ku pirtûkxane tune ye, subclass-ekê jê çêke.

![Diyalogek bi hejmarkereke mîqdarê ya li ser Control hatiye avakirin û bişkojkeke OK](../../en/widgets/shots/control.svg)

## Di nîşankirinê de

Nîvê nîşankirinê yê kontrolekê diyar dike ka ew çi digire; çawa xêz dike û bişkojk çi dikin karê nîvê bi destan
nivîsandî ye (`stepper.py` li kêleka `stepper.nml`):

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

Dema di diyalogekê de tê danîn, wekî her kontrolê ye: `Stepper:` bi `text: "~Q~uantity"`, `value: 3`, û rêza Tab-ê ya
diyalogê, tîpa wê û `disabled` yekser dixebitin.

## Di Python-ê de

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

`take_declared` ew e ku `Stepper(value=3)` dide xebitandin: her nirxa reaktîf a ku class danezandiye keyword-ek e.
Kontrola yekem a diyalogê klavyeyê digire, ji ber vê yekê wêne hejmarkerê di fokusê de nîşan dide.

Pelê şêwazan bi navê class-ê, beş û rewşên wê şêwaz dide wê (guherbarên temaya bi xwe wê di xuyabûna diyalogê de
dihêlin):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Çi li Widget zêde dike

| Nav | Çi ye |
|---|---|
| `accepts_focus` | Atrîbuta class-ê: ger çalak be, gelo dê klavyeyê bigire. Ji bo [Label](label.md) `False` e. |
| `disabled` | Wê ji rêza Tab-ê derdixe û gewr dike; dema ku ew an bav û kalekî wê neçalak be, `inert` rast e. |
| `can_focus` | Bi `accepts_focus and not inert` ve girêdayî ye: bixwîne, nirx nede. |
| `key` | Bi navê, ew çi diguherîne, ji bo rûpeleke ku kontrolên xwe bi wê tije dike û berhev dike. |
| `shortcut` | Hesabkirî: `~letter~`-a `text`-a wê, bi tîpa biçûk, an `""`. |
| `shortcut_match(letter)` | Gelo tîp niha digihîje wê. |
| `activate(letter)` | Tîp çi dike: fokus dide, heta ku subclass-ek bêtir nebêje (bişkojkek tê pêlkirin). |
| `on_mouse_click` | Bi pêlkirina çepê fokus dide û tiştekî ji xwe re nagire: di override-ekê de pêşî wê bang bike. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` dide; `shortcut_runs` û `draw_caption` sernavekê bi tîpa wê ya ronîkirî di
yek bangê de xêz dikin.

## Binêre jî

- [`Control` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrola li pişt qutiyên nîşankirinê û bişkojkên radyoyê
- [Widget](widget.md), û [Diyalog û kontrol](../09-dialogs-and-controls.md)
