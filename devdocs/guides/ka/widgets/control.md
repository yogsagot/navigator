<!-- source: bb334b16b18d -->
# Control

ყველაფრის საფუძველი, რასაც დიალოგს შეუძლია კლავიატურა გადასცეს: Turbo Vision-ის ფოკუსირებადი ხედი. `Control` არის [Widget](widget.md), რომელიც ფოკუსს იღებს, თუ გამორთული არ არის, პასუხობს თავის `~X~` ასოს და თავის გამოცხადებულ თვისებებს კონსტრუქტორის საკვანძო არგუმენტებად იღებს. შექმენით მისი ქვეკლასი იმ მართვის ელემენტისთვის, რომელიც ბიბლიოთეკას არ აქვს.

![დიალოგური ფანჯარა Control-ზე აგებული რაოდენობის მთვლელით და ღილაკით OK](../../en/widgets/shots/control.svg)

## მარკირებაში

მართვის ელემენტის მარკირების ნახევარი აცხადებს, რას ინახავს; როგორ იხატება და რას აკეთებენ ღილაკები, ხელით დაწერილი ნახევრის საქმეა (`stepper.py` ფაილის `stepper.nml` გვერდით):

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

დიალოგში მოთავსებული ის ნებისმიერი მართვის ელემენტივითაა: `Stepper:` თვისებებით `text: "~Q~uantity"` და `value: 3`, და დიალოგის Tab-ის რიგი, მისი ასო და `disabled` მაშინვე მუშაობს.

## Python-ში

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

`take_declared` არის ის, რაც `Stepper(value=3)`-ს ამუშავებს: კლასის მიერ გამოცხადებული ყოველი რეაქტიული მნიშვნელობა საკვანძო არგუმენტია. კლავიატურას დიალოგის პირველი მართვის ელემენტი იღებს, ამიტომ სურათზე მთვლელი ფოკუსშია.

სტილების ცხრილი მას კლასის სახელით, ნაწილებითა და მდგომარეობებით აფორმებს (თემის საკუთარი ცვლადები მას დიალოგის იერსახეში ინარჩუნებს):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## რას უმატებს Widget-ს

| სახელი | რა არის |
|---|---|
| `accepts_focus` | კლასის ატრიბუტი: მიიღებდა თუ არა კლავიატურას, ჩართული რომ ყოფილიყო. [Label](label.md)-ისთვის `False`. |
| `disabled` | გამოჰყავს Tab-ის რიგიდან და ნაცრისფრად ხატავს; `inert` ჭეშმარიტია, სანამ ის ან მისი რომელიმე წინაპარი გამორთულია. |
| `can_focus` | მიბმულია `accepts_focus and not inert`-ზე: წაიკითხეთ, ნუ მიანიჭებთ. |
| `key` | რას არედაქტირებს, სახელით, იმ გვერდისთვის, რომელიც თავის მართვის ელემენტებს ამ სახელით ავსებს და აგროვებს. |
| `shortcut` | გამოთვლადი: მისი `text`-ის `~letter~` (ასო), პატარა ასოთი, ან `""`. |
| `shortcut_match(letter)` | აღწევს თუ არა ასო მასთან ახლა. |
| `activate(letter)` | რას აკეთებს ასო: ფოკუსირებას, თუ ქვეკლასი მეტს არ ამბობს (ღილაკი დაჭერილი ხდება). |
| `on_mouse_click` | მარცხენა ღილაკის დაჭერისას ფოკუსს იღებს და არაფერს ითვისებს: გადაფარვიდან პირველ რიგში ის გამოიძახეთ. |

`parse_shortcut("~O~K")` იძლევა `("OK", 0, "o")`-ს; `shortcut_runs` და `draw_caption` წარწერას გამოყოფილი ასოთი ერთი გამოძახებით ხატავენ.

## იხილეთ აგრეთვე

- [`Control` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), მართვის ელემენტი ალმებისა და გადამრთველების უკან
- [Widget](widget.md) და [დიალოგები](../09-dialogs-and-controls.md)
