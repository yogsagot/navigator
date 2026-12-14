<!-- source: c7cb46934b2d -->
# Widget

navkit-ის საბაზო კლასი, რომელიც არის ყველაფერი, რაც ეკრანზეა: მართკუთხედი თავის მშობელში, შვილებით, სტილით
სტილების ცხრილიდან და `render`-ით, რომელიც მას ხატავს. საკუთარი ვიჯეტი ქვეკლასია, რომელიც თავის მდგომარეობას
`reactive` ველებად აცხადებს და მათ ხატავს; ყველაფერი, რაც რომელიმე მათგანს ცვლის, ვიჯეტს ხელახლა ხატავს.

![სამი დონის საზომი, დახატული საკუთარი ვიჯეტით: CPU, Memory და Disk](../../en/widgets/shots/widget.svg)

## მარკირებაში

დოკუმენტი, რომლის ძირს საბაზო კლასი არ აქვს, `Name:`, `Widget`-იდან წარმოდგება. მარკირება ვიჯეტს სხვა ვიჯეტებისგან
აგებს; ის, რომელიც თავს თავად ხატავს, ამას თავისი ხელით დაწერილი ნახევრის `render`-ში აკეთებს.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python-ში

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

ჩვეულებრივი `Widget`-ის ქვეკლასი მხოლოდ საბაზო კლასის საკვანძო არგუმენტებს იღებს (გეომეტრია, `parent`,
`inline_style`): მისი საკუთარი რეაქტიული ველები შექმნის შემდეგ ენიჭება. მარკირების კომპონენტი და
[Control](control.md) თავისას საკვანძო არგუმენტებადაც იღებენ. ჩვეულებრივი `Widget` თავის შვილებს თავის ზომაზე
ალაგებს, თუ რომელიმე მხარე მიბმული არ არის: `pin_rect` ოთხივეს მიაბამს.

სტილების ცხრილი ახალ კლასს მისი სახელით აფორმებს, მის ნაწილებს კი `::`-ის შემდეგ:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

ტექსტი `draw_text`-ით ან `draw_runs`-ით იხატება, არასოდეს თითო უჯრით, რათა ებრაული და არაბული სწორი რიგით გამოვიდეს.

## რას იყენებს ქვეკლასი

| სახელი | რა არის |
|---|---|
| `x`, `y`, `width`, `height` | მისი ადგილი მშობელში. მიაბით ისინი (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), რომ შეინარჩუნოთ. |
| `visible` | იხატება და მიიღწევა თუ არა ის და მისი შვილები. |
| `can_focus` | იღებს თუ არა კლავიატურას; `focus()` აძლევს მას. |
| `tooltip` | რას აჩვენებს მასზე გაჩერებული მაუსი; `tooltip_at(x, y)` ვიჯეტისთვის, რომელიც რამდენიმე რამეს ხატავს. |
| `inline_style`, `merge_style()` | მისი საკუთარი დეკლარაციები, სტილების ცხრილისაზე მაღლა. `style` ორივესგან გამოითვლება. |
| `parts`, `part_style(name, **states)` | ნაწილები, რომლებსაც ის საკუთარი სახით ხატავს, და როგორ გამოიყურება თითოეული რომელიმე მდგომარეობაში. |
| `default_height` | მისი სიმაღლე, როცა არცერთი არ არის მიცემული. |
| `render(surface)` | ხატავს მას, მის საკუთარ კოორდინატებში. |
| `mounted()`, `unmounting()` | როცა ის ცოცხალ ხეს უერთდება და ტოვებს: ეფექტები და ტაიმერები აქ იწყება და ჩერდება. |
| `on_key`, `on_mouse_click`, `on_<event>` | დამმუშავებლები, ყველა `async`; `True` ნიშნავს დამუშავებულს. |
| `keys` | ღილაკების ცხრილი, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | მისი შვილები. |
| `emit(event)` | მოვლენას მასა და მის წინაპრებს უგზავნის. |

## იხილეთ აგრეთვე

- [`Widget` ბიბლიოთეკის ცნობარში](../../../reference/navkit/widget.md#widget)
- [Control](control.md), ყველაფრის საბაზო კლასი, რასაც დიალოგი ფოკუსს აძლევს
- [ვიჯეტები Python-იდან](../11-widgets-from-python.md) და [სტილების ცხრილები](../06-stylesheets.md)
