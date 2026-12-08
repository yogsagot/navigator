<!-- source: 211bd575d6ff -->
# მოვლენების ციკლი

ყველაფერი ერთ asyncio ციკლზე მუშაობს, რომელსაც ფლობს
[`Application`](../../reference/navkit/application.md#application). დამმუშავებლები, ეფექტები, ტაიმერები და დახატვა
მასზე რიგრიგობით სრულდება; ნაკადებში მხოლოდ დისკთან და ქსელთან მუშაობა გადადის.

## გაშვება და გაჩერება

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) იბლოკება, სანამ არ გამოიძახება
[`exit(result)`](../../reference/navkit/application.md#applicationexit), და აბრუნებს მნიშვნელობას `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) იგივეა კორუტინის სახით, იმ
გამომძახებლისთვის, რომელსაც უკვე აქვს ციკლი.

## ციკლის ერთი ბრუნი

ყოველი ბრუნი იღებს **რიგში მდგარ ყველა მოვლენას** (პაკეტს), მათ ერთმანეთის მიყოლებით აგზავნის დამმუშავებლებთან,
უშვებს მათ მიერ რიგში ჩაყენებულ რეაქტიულ ეფექტებს და შემდეგ ხატავს **ერთ** კადრს. კადრი წინას ედარება, ამიტომ
მხოლოდ შეცვლილი უჯრები იწერება. ჩასმა ან მაუსით გადათრევა ერთი ხელახლა დახატვა ჯდება და არა თითო მოვლენაზე თითო.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

ვიჯეტი ხელახლა დახატვას ითხოვს მეთოდით [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); მისი
რომელიმე რეაქტიული ატრიბუტისთვის მნიშვნელობის მინიჭება ამას თქვენ ნაცვლად აკეთებს.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.keys_seen = 0
        self.renders = 0

    def render(self, surface):
        self.renders += 1
        surface.draw_text(0, 0, str(self.keys_seen), self.style)

    async def on_key(self, event):
        self.keys_seen += 1
        self.invalidate()  # a plain attribute changed, so say so
        return True


def burst(app):
    for _ in range(5):  # posted together: one batch
        app.post_event(KeyEvent("a", "a"))


counter = Counter()
run_app(Application(counter, terminal=FakeTerminal()), [burst])
assert counter.keys_seen == 5
assert counter.renders == 2  # the first frame, then one for the whole batch
```

## მოვლენების გაგზავნა

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) მოვლენას რიგში აყენებს ისე, თითქოს იგი
ტერმინალმა გამოგზავნა. იგი მიმდინარე პაკეტს უერთდება. სხვა ნაკადიდან ამის ნაცვლად გამოიყენეთ
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## დამმუშავებლები `async def` არიან

ყოველი `on_*` მეთოდის მოლოდინი ხდება (await), ამიტომ იგი უნდა იყოს `async def`; ჩვეულებრივი `def` უარყოფილია
კლასის შექმნისას.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

სასიცოცხლო ციკლის ჰუკებს, რომელთა მოლოდინიც შეუძლებელია იქ, სადაც ისინი გამოიძახება, `on_` სახელი არ აქვთ:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) და
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ჩვეულებრივი მეთოდებია.

## დამმუშავებელი სამუშაოს იწყებს; მას არ ელოდება

ციკლი მხოლოდ მას შემდეგ ხატავს, რაც დამმუშავებელი დაბრუნდება. დამმუშავებელი, რომელიც ელოდება რამეს, რასაც
მომდევნო ღილაკის დაჭერა გადაწყვეტდა -- დიალოგის პასუხს --, ციკლს აკავებს: დიალოგი არასოდეს იხატება და ღილაკი
არასოდეს მოდის. ასეთი სამუშაო დაიწყეთ მეთოდით [`spawn()`](../../reference/navkit/widget.md#widgetspawn) და
დაბრუნდით.

```python
class Panel(Widget):
    async def on_key(self, event):
        if event.matches("f8"):
            self.spawn(self._erase())  # returns at once; the dialog opens in the next frame
            return True
        return False

    async def _erase(self):
        if await ConfirmDialog().execute(self.application):  # fine: not inside a handler
            ...
```

`Dialog.execute()` გაკიდების ნაცვლად გამონაკლისს აგდებს, თუ მისი მოლოდინი დამმუშავებლის შიგნით ხდება. გაშვებულ
ამოცანას (task) აპლიკაცია ინახავს, მისი გაჩერებისას ის უქმდება, ხოლო მისგან წამოსული გამონაკლისი ისევე
ეცნობება, როგორც დამმუშავებლისა.

<!-- test -->
```python
import asyncio

from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Slow(Widget):
    status: str = reactive("idle")

    def render(self, surface):
        surface.draw_text(0, 0, self.status, self.style)

    async def on_key(self, event):
        self.status = "working"
        self.spawn(self._work())
        return True

    async def _work(self):
        await asyncio.sleep(0.05)
        self.status = "done"  # a reactive write: the next frame shows it


widget = Slow()
terminal = FakeTerminal()
run_app(Application(widget, terminal=terminal),
        [KeyEvent("x", "x"), Until(lambda app: widget.status == "done")])
assert "working" in terminal.frames[1]  # painted while the task was still asleep
```

## ტაიმერები

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ყოველ *seconds* წამში
ელოდება `async` უკუგამოძახებას (callback);
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) კი ამას ერთხელ აკეთებს. ორივე აბრუნებს ობიექტს [`Repeat`](../../reference/navkit/application.md#repeat), რომელსაც `cancel()`
აუქმებს. თითოეული ტიკი პაკეტის შიგნით სრულდება, როგორც მოვლენა, ამიტომ მის შემდეგ ეფექტები სრულდება და ერთი კადრი
იხატება.

ვიჯეტის ტაიმერი დაიწყეთ მეთოდში `mounted()` და გააუქმეთ მეთოდში `unmounting()`:

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Ticker(Widget):
    ticks: int = reactive(0)

    def mounted(self):
        self._repeat = self.application.call_every(0.01, self._tick)

    def unmounting(self):
        self._repeat.cancel()

    async def _tick(self):
        self.ticks += 1

    def render(self, surface):
        surface.draw_text(0, 0, f"{self.ticks} ticks", self.style)


ticker = Ticker()
run_app(Application(ticker, terminal=FakeTerminal()), [Until(lambda app: ticker.ticks >= 3)])
```

## ციკლზე არ სრულდება არაფერი, რასაც დისკის ლოდინი შეუძლია

ნელმა დისკმა ან მკვდარმა ქსელურმა მიმაგრების წერტილმა ეკრანი არ უნდა გაყინოს. კითხვა, ჩაწერა და სიის მიღება
ნაკადში გადადის; ციკლი მხოლოდ პასუხს იღებს. გამონაკლისია ცალკეული იაფი სისტემური გამოძახებები იმ ბილიკზე, რომელიც
მომხმარებელმა ახლახან დაასახელა.

ვიჯეტის მცირე წაკითხვისთვის გამოიყენეთ
[`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` ნაკადში იძახებს `func(*args)`, შემდეგ ციკლზე იძახებს `done(outcome)` და
აპლიკაციას აღვიძებს, რათა ცვლილება დაიხატოს. თუ აპლიკაცია არ მუშაობს, იგი მაშინვე პასუხობს.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navml.background import Background
from navigator.testing import FakeTerminal, Until, run_app

READS = Background("preview", workers=2)


class Preview(Widget):
    text: str = reactive("")

    def __init__(self, path, **kwargs):
        super().__init__(**kwargs)
        self.path = path

    def load(self):  # from a handler, an effect or mounted()
        READS.run(self, Path.read_text, self.path, done=self._arrived)

    def _arrived(self, outcome):  # on the loop
        try:
            self.text = outcome.result()
        except OSError as error:
            self.text = str(error)

    def render(self, surface):
        surface.draw_text(0, 0, self.text or "Reading...", self.style)


Path("notes.txt").write_text("first line")
preview = Preview(Path("notes.txt"))
run_app(Application(preview, terminal=FakeTerminal()),
        [lambda app: preview.load(), Until(lambda app: preview.text)])
assert preview.text == "first line"
```

ნაკადს შეუძლია მხოლოდ ჩვეულებრივ მნიშვნელობებს შეეხოს, არასოდეს რეაქტიულ ატრიბუტს ან ვიჯეტს: შედეგი გადაეცით
უკუგამოძახებას `done`.

გრძელი ოპერაციისთვის პროგრესის ფანჯრით Navigator-ს აქვს
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). იგი ფუნქციას `func`
ნაკადში უშვებს და ფანჯარას მხოლოდ მაშინ ხსნის, თუ სამუშაო წამზე მეტხანს გრძელდება; ფანჯრის ღილაკი *გაუქმება* აჩერებს
ობიექტს [`Job`](../../reference/navigator/lib/system/job.md#job), რომელსაც შემსრულებელი ამოწმებს.

```python
from navigator.lib.system.job import Job, Stopped
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def _count_lines(self, path):  # spawned from a handler
    job = Job()
    job.position = job.total = 0  # what progress_box shows; a FileJob keeps them up to date
    job.cancellable = True

    def work():
        count = 0
        with open(path, "rb") as file:
            for count, _ in enumerate(file, 1):
                if job.stopped:
                    raise Stopped
        return count

    try:
        lines = await run_with_progress(self.application, work, job, lambda: progress_box(job, "Counting"))
    except Stopped:
        return
    ...
```

გაშვებული ამოცანის შიგნით, როცა ფანჯარა არ არის საჭირო, მარტივი ფორმაა `await asyncio.to_thread(func)`.

## როცა რამე ვერ ხერხდება

დამმუშავებლის, ეფექტის, ტაიმერის, გაშვებული ამოცანის ან ვიჯეტის მეთოდის `render()` გამონაკლისი მიდის მეთოდში
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). ნაგულისხმევად აპლიკაცია ჩერდება და
[`run()`](../../reference/navkit/application.md#applicationrun) შეცდომას აგდებს, როგორც კი ტერმინალი აღდგება.
გადაფარეთ [`report_error()`](../../reference/navkit/application.md#applicationreport_error), რათა იგი აჩვენოთ, და
დააბრუნეთ `True` მუშაობის გასაგრძელებლად, როგორც ამას Navigator აკეთებს თავისი შეცდომის ფანჯრით.
