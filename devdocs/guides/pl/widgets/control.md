<!-- source: bb334b16b18d -->
# Control

Podstawa wszystkiego, do czego okno dialogowe może przenieść klawiaturę: widok Turbo Vision przyjmujący fokus. `Control`
to [Widget](widget.md), który przyjmuje fokus, o ile nie jest wyłączony, reaguje na swoją literę `~X~` i przyjmuje
zadeklarowane właściwości jako argumenty nazwane konstruktora. Należy z niego dziedziczyć, gdy potrzebna jest
kontrolka, której biblioteka nie ma.

![Okno dialogowe z licznikiem ilości zbudowanym na Control i przyciskiem OK](../../en/widgets/shots/control.svg)

## W znacznikach

Połowa w znacznikach deklaruje, co kontrolka przechowuje; to, jak się rysuje i co robią klawisze, należy do ręcznie
pisanej połowy (`stepper.py` obok `stepper.nml`):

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

Umieszczona w oknie dialogowym zachowuje się jak każda kontrolka: `Stepper:` z `text: "~Q~uantity"` i `value: 3`, a
kolejność Tab okna dialogowego, jej litera i `disabled` działają od razu.

## W Pythonie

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

To `take_declared` sprawia, że działa `Stepper(value=3)`: każda wartość reaktywna zadeklarowana przez klasę jest
argumentem nazwanym. Pierwsza kontrolka okna dialogowego przejmuje klawiaturę, dlatego na obrazku licznik ma fokus.

Arkusz stylów nadaje jej styl po nazwie klasy, częściach i stanach (zmienne samego motywu utrzymują ją w wyglądzie
okna dialogowego):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Co dodaje do Widget

| Nazwa | Co to jest |
|---|---|
| `accepts_focus` | Atrybut klasy: czy przyjęłaby klawiaturę, gdyby była włączona. `False` dla [Label](label.md). |
| `disabled` | Usuwa ją z kolejności Tab i wyszarza; `inert` jest prawdą, dopóki ona lub któryś przodek jest wyłączony. |
| `can_focus` | Powiązane z `accepts_focus and not inert`: można to odczytywać, nie przypisywać. |
| `key` | Co edytuje, po nazwie, dla strony, która wypełnia i zbiera swoje kontrolki według niej. |
| `shortcut` | Wartość obliczana: litera `~letter~` z jej `text`, małą literą, albo `""`. |
| `shortcut_match(letter)` | Czy litera dociera do niej w tej chwili. |
| `activate(letter)` | Co robi litera: ustawia fokus, chyba że podklasa stanowi inaczej (przycisk się wciska). |
| `on_mouse_click` | Ustawia fokus po naciśnięciu lewego przycisku i niczego nie przejmuje: w przesłaniającej metodzie należy wywołać ją najpierw. |

`parse_shortcut("~O~K")` daje `("OK", 0, "o")`; `shortcut_runs` i `draw_caption` rysują podpis z wyróżnioną literą w
jednym wywołaniu.

## Zobacz też

- [`Control` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), kontrolka, na której opierają się pola wyboru i przyciski opcji
- [Widget](widget.md) oraz [Okna dialogowe](../09-dialogs-and-controls.md)
