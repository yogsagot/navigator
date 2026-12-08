<!-- source: 5d5c54aadec6 -->
# Վիջեթները Python կոդից

Այն ամենը, ինչ անում է նշագրումը, կարելի է անել Python-ով. նշագրումը պարզապես Python կոդ է գեներացնում։ Այս էջում վիջեթները կոդով կառուցում, փոխում, կապում, գտնում, ֆոկուս տալիս և հեռացնում ենք, իսկ վերջում ներկայացնում այն կանոնները, որոնց վրա հաճախ սայթաքում են։

## Կառուցում

Յուրաքանչյուր [`Widget`](../../reference/navkit/widget.md#widget) իր երկրաչափությունը և `parent`-ը ստանում է որպես անվանված արգումենտներ։ Բաղադրիչը ստանում է նաև իր հայտարարած յուրաքանչյուր հատկությունը․

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Բաղադրիչի նշագրման կառուցած յուրաքանչյուր զավակ արդեն առկա է կոնստրուկտորից հետո՝ `dialog.ok`, `dialog.cancel`, `host.entry`։

## Ավելացում և տեղադրում

`parent.add(child)`-ը (կամ կոնստրուկտորում `parent=`-ը) կցում է վիջեթը։ Եթե այն ավելացվում է արդեն էկրանին գտնվող վիջեթին, անմիջապես դասավորվում և մոնտաժվում է։

Սովորական `Widget` ծնողը իր զավակներին դասավորում է իր չափով, եթե որևէ կողմ **կապված** չէ։ Զավակին ինքներդ տեղադրելու համար կապեք այն․

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Նշագրման բաղադրիչի (`Dialog`, `Window`) զավակները պահպանում են իրենց տրվածը. բաղադրիչը երբեք չի դասավորում իր զավակներին։

## Ձեր սեփական վիջեթը՝ առանց էկրանի

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Յուրաքանչյուր `on_*` մշակիչ `async def` է. սինխրոնը մերժվում է դասը ստեղծելիս։
- Մշակիչը վերադարձնում է True, երբ սպառել է իրադարձությունը։
- Ցանկացած տեղում գրված ռեակտիվ ատրիբուտը վերանկարում է այն ամենը, ինչ կարդացել է այն։

## Հատկությունների փոփոխում

Վերագրեք ռեակտիվ ատրիբուտը, և այն ամենը, ինչ կարդում է այն, կհետևի։ Երկու բան մերժվում է կամ բաց է թողնվում․

- **Կենդանի կապման վրա վերագրելը բացառություն է նետում։** Նախ `unbind()` արեք։
- **Հավաքածուն պետք է փոխարինել, ոչ թե փոփոխել**, որպեսզի այն համարվի փոխված՝ `w.items = [*w.items, "new"]`, երբեք՝ `w.items.append("new")`։

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()`-ը ատրիբուտը նշում է իր հայտարարությամբ (`Widget.width`, `Label.text`), ոչ թե տողով։

**Զիջող** (yielding) կապումը լռելյայն արժեք է, որը սովորական վերագրումը փոխարինում է՝ մերժելու փոխարեն։ Նշագրման թարգմանվող վերնագրերը կապվում են այդպես, և դրա համար է `dialog.ok.text = "~S~ave"`-ը աշխատում `text: "O~K~"`-ի վրա․

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Վիջեթի տեսքը սահմանվում է `inline_style`-ով կամ `merge_style()`-ով. նրա `style`-ը հաշվարկվող արժեք է և չի կարող վերագրվել։

## Էֆեկտները պատկանում են `mounted()`-ին

[`effect`](../../reference/navkit/reactive.md#effect)-ը գործարկում է ֆունկցիան հիմա և ամեն անգամ, երբ փոխվում է այն, ինչ նա կարդացել է։ Վիջեթի հեռացումը ոչնչացնում է նրա էֆեկտները, ուստի վիջեթը, որը կարող է հեռացվել և հետ դրվել (յուրաքանչյուր երկխոսության պատուհան, յուրաքանչյուր պատուհան), դրանք հայտարարում է [`mounted()`](../../reference/navkit/widget.md#widgetmounted)-ում, որը կատարվում է ամեն կցման ժամանակ։ Ռեակտիվ գրաֆից դուրս գտնվող ամեն ինչ (թայմեր, պրոցես) ազատեք [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)-ում։

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Աշխատող ցիկլից դուրս կանչեք `navigator.testing`-ի `settle()`-ը փոփոխության և էֆեկտի արածը կարդալու միջև։

## Վիջեթների որոնում

Հարցումների լեզու չկա. ծառը սովորական ատրիբուտներ է։

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Ինչին հասնել | Ինչ օգտագործել |
|---|---|
| նշագրման զավակին | նրա `id`-ն որպես ատրիբուտ՝ `dialog.ok`, `field.entry` |
| ծառին | `widget.children`, `widget.parent` |
| հավելվածին | `widget.application` (None, քանի դեռ կցված չէ) |
| նրան, ով ունի ստեղնաշարը | `app.focused` |
| վերևի երկխոսության պատուհանին կամ մենյուին | `app.modal` |
| պատուհաններին | `desktop.windows()`, `desktop.active_window` |
| երկխոսության պատուհանի կառավարման տարրերին | `dialog.controls()` |

`Widget.name`-ն այն է, ինչին համապատասխանում է ոճերի աղյուսակի `#name` սելեկտորը. այն id չէ։

## Ֆոկուս

[`focus()`](../../reference/navkit/widget.md#widgetfocus)-ը վիջեթին տալիս է ստեղնաշարը և պատասխանում, թե արդյոք դա հաջողվեց. վիջեթը պետք է ունենա `can_focus`, լինի տեսանելի, ոչ անջատված, կցված և, եթե վերևում երկխոսության պատուհան կա, լինի դրա ներսում։ `app.focus_next()`-ը և `app.focus_next(reverse=True)`-ը Tab-ն ու Shift+Tab-ն են։

**Ֆոկուսը տեղափոխեք նույն կանչում, որը փոխում է ցուցադրվողը**, երբեք՝ էֆեկտից, որը կատարվում է միայն իրադարձությունների ամբողջ խմբաքանակից հետո․

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Երկխոսության պատուհանը կամ պատուհանը նշում է, թե որ կառավարման տարրն է առաջինը ստանում ստեղնաշարը, `first_focus`-ով՝ նշագրման մեջ կամ որպես անվանված արգումենտ։

## Հեռացում

`parent.remove(child)`-ը ապամոնտաժում է զավակին և նրա տակ գտնվող ամեն ինչ, կատարում նրանց `unmounting()`-ը, ոչնչացնում նրանց էֆեկտները և հանում ֆոկուսը, եթե այն ներսում էր։ Վիջեթը կարելի է հետագայում նորից ավելացնել։

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Պատուհանների և երկխոսության պատուհանների փակում

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Երբեք մի հեռացրեք երկխոսության պատուհանը կամ պատուհանը նրա ծնողից ձեռքով. `close()`-ը նաև պատասխանում է նրան, ով սպասում է դրան, և ակտիվացնում հաջորդ պատուհանը։

## Երկխոսության պատուհանների գործարկում մշակիչներից

Մշակիչը, որը սպասում է (await) երկխոսության պատուհանին, սառեցնում է ծրագիրը. այն զբաղեցնում է այն ցիկլը, որը պետք է նկարեր երկխոսության պատուհանը և հասցներ նրան ստեղները։ Գործարկեք աշխատանքը `spawn`-ով և վերադարձեք․

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn`-ին աշխատող հավելված է պետք. այն բացառություն է նետում հավելվածին չկցված վիջեթի վրա։
