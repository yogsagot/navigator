<!-- source: bb334b16b18d -->
# Control

Dialoqun klaviaturanı yönəldə biləcəyi hər şeyin bazası: Turbo Vision-un fokus ala bilən görünüşü. `Control`
söndürülmədikcə fokus alan, öz `~X~` hərfinə cavab verən və elan olunmuş xassələrini konstruktorun açar sözlü
arqumentləri kimi qəbul edən [Widget](widget.md)-dir. Kitabxanada olmayan idarəetmə elementi üçün ondan alt sinif
yaradın.

![Control üzərində qurulmuş say artırıb-azaldanı və OK düyməsi olan dialoq](../../en/widgets/shots/control.svg)

## Nişanlamada

İdarəetmə elementinin nişanlama yarısı onun nəyi saxladığını elan edir; necə çəkildiyi və düymələrin nə etdiyi isə
əl ilə yazılmış yarının işidir (`stepper.nml`-in yanındakı `stepper.py`):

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

Dialoqa qoyulanda o, istənilən idarəetmə elementi kimidir: `text: "~Q~uantity"`, `value: 3` ilə `Stepper:`, və
dialoqun Tab sırası, onun hərfi və `disabled` dərhal işləyir.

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

`Stepper(value=3)`-ün işləməsini təmin edən `take_declared`-dir: sinfin elan etdiyi hər reaktiv qiymət açar sözlü
arqumentdir. Klaviaturanı dialoqun ilk idarəetmə elementi alır, ona görə də şəkildə artırıb-azaldan fokusdadır.

Üslub cədvəli onu sinfinin adı, hissələri və vəziyyətləri ilə üslublandırır (mövzunun öz dəyişənləri onu dialoqun
görünüşündə saxlayır):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget-ə nə əlavə edir

| Ad | Nədir |
|---|---|
| `accepts_focus` | Sinif atributu: aktiv olsaydı, klaviaturanı alardımı. [Label](label.md) üçün `False`. |
| `disabled` | Onu Tab sırasından çıxarır və boz göstərir; o və ya əcdadlarından biri söndürüləndə `inert` doğrudur. |
| `can_focus` | `accepts_focus and not inert`-ə bağlanıb: onu oxuyun, ona qiymət mənimsətməyin. |
| `key` | Nəyi redaktə etdiyi, adı ilə; idarəetmə elementlərinə onunla qiymət verən və onları onunla toplayan səhifə üçün. |
| `shortcut` | Hesablanan: `text`-in `~letter~`-i, kiçik hərflə, və ya `""`. |
| `shortcut_match(letter)` | Hərfin indi ona çatıb-çatmadığı. |
| `activate(letter)` | Hərfin nə etdiyi: fokuslamaq, əgər alt sinif daha artığını demirsə (düymə basılır). |
| `on_mouse_click` | Sol basışda fokuslanır və heç nəyi öz üzərinə götürmür: yenidən təyin edəndə əvvəlcə onu çağırın. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` qaytarır; `shortcut_runs` və `draw_caption` başlığı hərfi vurğulanmış
şəkildə bir çağırışla çəkir.

## Həmçinin baxın

- [`Control` kitabxana arayışında](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), seçim qutularının və radio düymələrinin arxasındakı idarəetmə elementi
- [Widget](widget.md) və [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
