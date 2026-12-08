<!-- source: 80b88576cd08 -->
# ვიჯეტები

[`Widget`](../../reference/navkit/widget.md#widget) არის მართკუთხედი ხეში. იგი საკუთარ უჯრებს თავად ხატავს, შეიძლება
კლავიატურა აიღოს და იღებს მისკენ მიმართულ მაუსის მოვლენებს. ეკრანზე ყველაფერი, პანელის მწკრივის ჩარჩოდან მთელ
სამუშაო მაგიდამდე, ვიჯეტია.

## გეომეტრია

`x`, `y`, `width` და `height` რეაქტიულია და **მშობლის მიმართ ფარდობითია**. ძირი ეკრანის სათავეში დგას.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

აპლიკაცია ზომის ყოველი ცვლილებისას ძირზე იძახებს მეთოდს
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout). ნაგულისხმევად ვიჯეტი მთელ არეს იკავებს და
მას შვილებს გადასცემს, ოღონდ გვერდს უვლის ნებისმიერ მხარეს, რომელსაც მიბმა აქვს. ამიტომ **Python-იდან განთავსებული
ვიჯეტი თავის მხარეებს მიაბამს** და არ ანიჭებს მათ მნიშვნელობებს, თორემ პირველი განლაგება მას მშობლის ზომისას
გახდის:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) და
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [მიბმების](04-reactive.md) შემოკლებული ფორმებია;
ნებისმიერი სხვა ფორმისთვის თქვენ თავად წერთ `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

მარკირებაში გეომეტრია იწერება თვისებებით და `anchors:` ბლოკით, და მთლიანად მიბმულია.

## დახატვა

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) ხატავს ვიჯეტს, მაგრამ არა მის შვილებს.
[`Surface`](../../reference/navkit/screen.md#surface) ზუსტად ვიჯეტს ფარავს, ამიტომ ხატეთ წერტილიდან `0, 0`; მის გარეთ
ვერაფერს მიწვდებით.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ავსებს მართკუთხედს.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) ხატავს ერთ სტრიქონს
  და აბრუნებს გამოყენებული უჯრების რაოდენობას.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) ხატავს ერთ სტრიქონს
  რამდენიმე სტილით, რომლებიც `(text, style)` წყვილების სახით გადაეცემა.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) ხატავს ჩარჩოს.

**ტექსტი ხატეთ მეთოდებით `draw_text`/`draw_runs` და არასოდეს თითო უჯრით.** ისინი სწორად განალაგებენ ებრაულს და არაბულს,
განიერ სიმბოლოებს და შემაერთებელ ნიშნებს, და მარჯვნიდან მარცხნივ ეკრანზე ტექსტს სარკისებურად ასახავენ. წარწერა
გამოკვეთილი ასოთი ერთი `draw_runs` გამოძახებაა:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

ფერები სტილების ცხრილიდან მოდის: `self.style` ვიჯეტისთვის, `self.part_style("row", selected=True)` მის მიერ
დახატული სახელდებული ნაწილისთვის (იხილეთ [სტილების ცხრილები](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) შვილების ზემოდან ხატავს, იმ დეკორაციისთვის,
რომელიც თავზე უნდა იყოს.

## ხე

[`add(child)`](../../reference/navkit/widget.md#widgetadd) შვილს ბოლოში ამატებს და აბრუნებს მას; ბოლო შვილი ყველაზე
ზემოთაა. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) აცალკევებს მას და ყველაფერს, რაც მის ქვეშაა.
`parent` და `children` ზუსტად ის არის, რასაც მათი სახელი ამბობს.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

შვილს მშობელი კონსტრუქტორშიც შეიძლება გადაეცეს: `Label(parent=dialog)`.

## სასიცოცხლო ციკლი: `mounted()` და `unmounting()`

ვიჯეტი *მიმაგრებულია*, სანამ აპლიკაციის ხეშია
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) გამოიძახება, როგორც კი იგი ხეს შეუერთდება (ჯერ
მშობლები); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- მისი გასვლის წინ (ჯერ შვილები).
ორივე ჩვეულებრივი სინქრონული მეთოდია.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

ეფექტებიც მეთოდში `mounted()` იქმნება; `remove()` მათ ათავისუფლებს (იხილეთ
[რეაქტიული მნიშვნელობები](04-reactive.md)).

## ფოკუსი

ღილაკები მიდის ვიჯეტთან
[`Application.focused`](../../reference/navkit/application.md#applicationfocused). ვიჯეტი,
რომელსაც ისინი სურს, აყენებს `can_focus = True` და კლავიატურას იღებს მეთოდით
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) გადადის Tab-ის რიგის მიხედვით (ხილული,
ფოკუსირებადი ვიჯეტები ხის რიგით).

ღილაკი ჯერ ფოკუსში მყოფ ვიჯეტს მიდის, შემდეგ მის თითოეულ წინაპარს, სანამ რომელიმე დამმუშავებელი არ
დააბრუნებს `True`. როცა ფოკუსში არაფერია, იგი მხოლოდ ძირამდე აღწევს.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` დააყენეთ მეთოდში `__init__` ან მარკირებით, არასოდეს როგორც კლასის ჩვეულებრივი ატრიბუტი: ის რეაქტიულს
გადაფარავდა.

## ღილაკები და მაუსი

`on_key` იღებს მოვლენას [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` მთელი ღილაკია (`"ctrl+shift+f6"`),
`matches()` მას სპეციფიკაციებს ადარებს, `char` აკრეფილი ტექსტია, `is_printable` კი ამბობს, ჩასვას თუ არა იგი.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` იღებს მოვლენას [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **ვიჯეტის
საკუთარ კოორდინატებში**. ეს მაუსის ყოველი შეტყობინებაა, მოძრაობისა და ბორბლის ჩათვლით, ამიტომ შეამოწმეთ `action` და
`button`. ორმაგი დაწკაპუნება მოდის როგორც `DoubleClickEvent` (`on_double_click`) მისი დაჭერის შემდეგ; ჩასმა კი
როგორც `PasteEvent` (`on_paste`), რომელიც ფოკუსის გზას ღილაკის მსგავსად სთავაზობენ.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

ბრძანებებზე მიბმული ღილაკები უკეთესი ინსტრუმენტია, ვიდრე გრძელი `on_key`; იხილეთ
[მოვლენები, ბრძანებები და ღილაკები](05-events-commands-keys.md).

## მოდალური ვიჯეტები და გადაფარვები

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ვიჯეტს ძირის ბოლო შვილად ამატებს,
ყველაფრის ზემოთ. ვიჯეტი, რომელსაც აქვს `modal = True`, მიმაგრებულ მდგომარეობაში მთელ შეყვანას იღებს: ფოკუსი მის
შიგნით რჩება, მის გარეთ დაწკაპუნებები ვერაფერს აღწევს, ხოლო აპლიკაციის საკუთარი ღილაკების ცხრილი განზე დგება. მისი
მოხსნა ფოკუსს უკან აბრუნებს.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

დიალოგები, ფანჯრები და მენიუები ამაზეა აგებული; navml-ის `Dialog.execute()` თავის თავს გადაფარვად ამატებს და
დახურვისას პასუხობს ([დიალოგები და მართვის ელემენტები](09-dialogs-and-controls.md)). დიალოგის გეომეტრია მიბმული
უნდა იყოს იმავე მიზეზით, რის გამოც აქ ამომხტარი ფანჯრისა.

## კურსორი

ტერმინალის კურსორი მხოლოდ იქ ჩანს, სადაც მას ფოკუსის გზაზე მყოფი ვიჯეტი ითხოვს.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) აბრუნებს `(x, y)` ვიჯეტის საკუთარ
კოორდინატებში, ან `None`. მისი ფორმა სტილის თვისებაა [`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
