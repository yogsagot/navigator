<!-- source: 720aa5a61f92 -->
# მოვლენები, ბრძანებები და ღილაკები

შეყვანა ქვემოთ, ფოკუსის მქონე ვიჯეტამდე ჩადის; ვიჯეტის საკუთარი მოვლენები მისგან ზემოთ ადის. ბრძანება არის
მოვლენა, რომელსაც მომხმარებელი ითხოვს ღილაკით, მენიუთი ან ეკრანული ღილაკით, სადაც არ უნდა იყოს კლავიატურა.

## მოვლენები და მათი დამმუშავებლები

[`Event`](../../reference/navkit/events.md#event) არის გაყინული (frozen) dataclass. მისი დამმუშავებლის სახელი
კლასის სახელიდან გამოიყვანება: მოაცილეთ `Event`, დარჩენილი ნაწილი გადაიყვანეთ snake_case-ში და წინ დაურთეთ `on_`.

| მოვლენა | დამმუშავებელი |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (თქვენი) | `on_click` |
| `MakeDirectory` (ბრძანება) | `on_make_directory` |

ყოველი დამმუშავებელი არის `async def` და აბრუნებს `True`-ს, როცა მოვლენა დაამუშავა.

## საკუთარი მოვლენის გაგზავნა

გამოაცხადეთ მოვლენა, ჩაწერეთ იგი ვიჯეტის `emits`-ში და გაგზავნეთ
[`emit()`](../../reference/navkit/widget.md#widgetemit)-ით. მოვლენა ჯერ თავად ვიჯეტს მიდის, შემდეგ თითოეულ წინაპარს,
შემდეგ აპლიკაციას, და ჩერდება პირველ დამმუშავებელთან, რომელიც `True`-ს აბრუნებს.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

მარკირება შვილის მოვლენას მეთოდს მისი id-ით უკავშირებს: `on_<id>_<event>` (იხ. [ენა `.nml`](07-nml-syntax.md)).

## ბრძანებები

[`Command`](../../reference/navkit/commands.md#command) არის მოვლენა `title`-ით მენიუებისა და ღილაკების ზოლისთვის.
იგი ფოკუსის მქონე ვიჯეტიდან გარეთ იგზავნება, ამიტომ **მას ასრულებს უახლოესი ვიჯეტი, რომელსაც დამმუშავებელი აქვს**,
მიუხედავად იმისა, ვინ მიანიჭა ღილაკი.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## ღილაკების ცხრილები

ვიჯეტის `keys` ღილაკების აღწერებს ბრძანებებთან აკავშირებს. როცა ღილაკი ფოკუსის გზაზე მდებარე ვიჯეტს აღწევს, ჯერ
მისი ცხრილი მოწმდება და მხოლოდ შემდეგ მისი `on_key`. ცხრილები კლასების იერარქიის გასწვრივ ქვემოთ ერთიანდება და
ქვეკლასის მინიჭება იმარჯვებს.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **ღილაკის აღწერა** იწერება პატარა ასოებით, მოდიფიკატორები თანმიმდევრობით `ctrl+alt+shift+super`; ჰარი არის
  `space`, `+` არის `plus`. აკორდი (chord) ჰარით გამოყოფილი ღილაკებია: `"ctrl+k b"`. აღწერა, რომელიც ვერცერთ
  ღილაკს ვერ დაემთხვევა, უარყოფილია კლასის შექმნისას.
- **ბრძანება, რომელსაც არავინ ამუშავებს, გამორთულია**, ხოლო გამორთული ბრძანების ღილაკი ისე გადის ქვემოთ, თითქოს
  მინიჭებული არ ყოფილიყო.
- **გადაწყვეტს უახლოესი დამმუშავებელი.** გადაფარეთ
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), რათა თქვათ, რატომ არა (მენიუს ნაცრისფერი
  პუნქტი ან ღილაკების ზოლის ელემენტი ამას მინიშნებად აჩვენებს);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) არის `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) გადამრთველისთვის აბრუნებს `True`/`False`-ს,
  რასაც მენიუ ნიშნად აჩვენებს; ყველაფერი დანარჩენისთვის `None`-ს.
- ეს მნიშვნელობები რეაქტიული მდგომარეობიდან წაიკითხეთ: მენიუები და ღილაკების ზოლი მათ ყოველ კადრზე ეკითხება.

მარკირებაში ცხრილი არის ბლოკი `keys:` ძირეულ ელემენტზე:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## აპლიკაციის ცხრილი

`Application.keys` მოწმდება ნებისმიერ ვიჯეტზე ადრე, იმ ღილაკებისთვის, რომლებიც ყველგან უნდა მუშაობდეს, და
**განზე დგება, სანამ მოდალური ფანჯარა ღიაა**. აპლიკაციის საკუთარი `on_key` ღილაკს ამ ცხრილის შემდეგ და ვიჯეტებამდე
ხედავს.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## ბრძანების გაშვება კოდიდან

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ბრძანებას ისე ითხოვს,
თითქოს მისი ღილაკი დაეჭირათ; მენიუს პუნქტები და ღილაკების ზოლის ღილაკები სწორედ მას იძახებენ.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) და
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) პასუხობენ, რა უნდა აჩვენოს
მენიუმ.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## ღილაკების ზოლი

Navigator-ის ღილაკების ზოლი მინიჭებებიდან იკითხება: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
არის ყველა ღილაკი, რომელიც ბრძანებას ითხოვს იქიდან, სადაც კლავიატურა ახლაა, უახლოესი პირველი.
[`key_label()`](../../reference/navkit/commands.md#key_label) ღილაკის სახელს საჩვენებლად წერს, ხოლო
[`key_for()`](../../reference/navkit/commands.md#key_for) პოულობს ღილაკს, რომელიც ბრძანებას უშვებს.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

ასე რომ, ღილაკების ზოლი სრულად აჩვენებს *F3 ნახვა*, ხოლო *F4 რედაქტ.* ნაცრისფერია. ღილაკები, რომლებსაც ვიჯეტი
ცხრილის გარეშე იღებს (სიის Space, რეჟიმის ისრები), ღილაკების ზოლს
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints)-ით მიეწოდება წყვილებად `(label, caption)`. ყოველი
ღილაკის მინიშნება ღილაკების ზოლზეა ადგილი და არასოდეს ფანჯრის ჩარჩოში.
