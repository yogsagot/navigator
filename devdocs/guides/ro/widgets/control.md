<!-- source: bb334b16b18d -->
# Control

Baza a tot ce poate primi tastatura într-o casetă de dialog: vederea focalizabilă din Turbo Vision. Un `Control` este
un [Widget](widget.md) care primește focusul dacă nu este dezactivat, răspunde la litera sa `~X~` și își primește
proprietățile declarate ca argumente cu nume ale constructorului. Derivați o subclasă din el pentru un control pe care
biblioteca nu îl are.

![O casetă de dialog cu un selector de cantitate, construit pe Control, și un buton OK](../../en/widgets/shots/control.svg)

## În marcaj

Jumătatea de marcaj a unui control declară ce conține; cum se desenează și ce fac tastele ține de jumătatea scrisă
manual (`stepper.py` lângă `stepper.nml`):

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

Pus într-o casetă de dialog, este ca orice control: `Stepper:` cu `text: "~Q~uantity"`, `value: 3`, iar ordinea Tab a
casetei, litera sa și `disabled` funcționează imediat.

## În Python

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

`take_declared` este ceea ce face ca `Stepper(value=3)` să funcționeze: fiecare valoare reactivă declarată de clasă
este un argument cu nume. Primul control al casetei de dialog primește tastatura, așa că imaginea arată selectorul
cu focus.

O foaie de stil îl stilizează după numele clasei, părțile și stările sale (variabilele proprii ale temei îl păstrează
în aspectul casetei de dialog):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ce adaugă la Widget

| Nume | Ce este |
|---|---|
| `accepts_focus` | Atribut de clasă: dacă ar primi tastatura atunci când este activat. `False` pentru o [Label](label.md). |
| `disabled` | Îl scoate din ordinea Tab și îl face gri; `inert` este adevărat cât timp el sau un strămoș este dezactivat. |
| `can_focus` | Legat la `accepts_focus and not inert`: citiți-l, nu îl atribuiți. |
| `key` | Ce editează, după nume, pentru o pagină care își inițializează și își colectează controalele după el. |
| `shortcut` | Valoare calculată: litera `~letter~` din `text`, cu literă mică, sau `""`. |
| `shortcut_match(letter)` | Dacă litera ajunge acum la el. |
| `activate(letter)` | Ce face litera: dă focusul, dacă o subclasă nu spune mai mult (un buton se apasă). |
| `on_mouse_click` | Dă focusul la o apăsare cu butonul stâng și nu revendică nimic: apelați-o întâi dintr-o suprascriere. |

`parse_shortcut("~O~K")` dă `("OK", 0, "o")`; `shortcut_runs` și `draw_caption` desenează un titlu cu litera sa
evidențiată într-un singur apel.

## Vedeți și

- [`Control` în referința bibliotecii](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), controlul din spatele casetelor de bifare și al butoanelor radio
- [Widget](widget.md) și [Casete de dialog și controale](../09-dialogs-and-controls.md)
