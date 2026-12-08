<!-- source: 5d5c54aadec6 -->
# Python-dan widjetler

Belgilemäniň edip bilýän hemme zadyny Python-da hem edip bolýar: belgileme diňe Python kodyny döredýär. Bu sahypa
kodda widjetleri gurýar, üýtgedýär, baglaýar, tapýar, olara fokus berýär we aýyrýar hem-de iň köp ýalňyşdyrýan
düzgünleri jemleýär.

## Gurmak

Her [`Widget`](../../reference/navkit/widget.md#widget) öz geometriýasyny we `parent`-ini açar sözler hökmünde alýar.
Komponent mundan başga özüniň yglan edýän her häsiýetini hem alýar:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Komponentiň belgilemesiniň gurýan her çagasy konstruktordan soň eýýäm bar: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Goşmak we ýerleşdirmek

`parent.add(child)` (ýa-da konstruktordaky `parent=`) widjeti birikdirýär. Eýýäm ekranda duran widjete goşulsa, ol
şol bada ýerleşdirilýär we goşulýar (mount).

Adaty `Widget` ene widjeti, çagalarynyň bir tarapy **baglanan** bolmasa, olary öz ölçegine görä ýerleşdirýär.
Çagany özüňiz ýerleşdirmek üçin ony baglaň:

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

Belgileme komponentiniň (`Dialog`, `Window`) çagalary özlerine berleni saklaýar: komponent hiç haçan öz çagalaryny
ýerleşdirmeýär.

## Öz widjetiňiz, ekransyz işledilýär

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

- Her `on_*` işleýjisi `async def`-dir; sinhron işleýji klas döredilende kabul edilmeýär.
- Işleýji wakany sarp eden bolsa, True gaýtarýar.
- Islendik ýerde ýazylan reaktiw atribut ony okan her zady täzeden çyzýar.

## Häsiýetleri üýtgetmek

Reaktiw atributa baha beriň, ony okaýan her zat yzyna eýerer. Iki zat ret edilýär ýa-da üns berilmeýär:

- **Işjeň baglamanyň üstünden baha bermek kadadan çykma döredýär.** Ilki `unbind()` ediň.
- **Kolleksiýa üýtgedi hasaplanmagy üçin onuň içini üýtgetmän, ony çalyşmaly**: `w.items = [*w.items, "new"]`,
  hiç haçan `w.items.append("new")` däl.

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

`unbind()` atributy setir bilen däl-de, onuň yglan edilişi (`Widget.width`, `Label.text`) bilen atlandyrýar.

**Ýol berýän** (yielding) baglama adaty baha bermegiň ret etmän, çalyşýan bellenen bahasydyr. Belgilemäniň terjime
edilen ýazgylary şeýle baglanýar, şonuň üçin `dialog.ok.text = "~S~ave"` `text: "O~K~"`-yň üstünden işleýär:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Widjetiň daşky görnüşi `inline_style` ýa-da `merge_style()` bilen berilýär; onuň `style`-y hasaplanýan baha bolup,
oňa baha berip bolmaýar.

## Effektler `mounted()`-de bolmaly

[`effect`](../../reference/navkit/reactive.md#effect) funksiýany häzir işledýär we onuň okan zady üýtgände ýene
işledýär. Widjeti aýyrmak onuň effektlerini ýok edýär, şonuň üçin aýrylyp, yzyna goýlup bilinýän widjet (her dialog
penjiresi, her penjire) olary her birikdirilende işleýän [`mounted()`](../../reference/navkit/widget.md#widgetmounted)-de
yglan edýär. Reaktiw grafigiň daşyndaky zatlary (taýmer, proses)
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)-de boşadyň.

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

Işleýän sikliň daşynda üýtgeşme bilen effektiň eden zadyny okamagyň arasynda `navigator.testing`-dan `settle()`
çagyryň.

## Widjetleri tapmak

Sorag dili ýok; agaç adaty atributlardan ybarat.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Nämä ýetmek üçin | Ulanyň |
|---|---|
| belgilemäniň çagasy | onuň `id`-si atribut hökmünde: `dialog.ok`, `field.entry` |
| agaç | `widget.children`, `widget.parent` |
| programma | `widget.application` (birikdirilýänçä None) |
| klawiatura kimde | `app.focused` |
| iň üstündäki dialog penjiresi ýa-da menýu | `app.modal` |
| penjireler | `desktop.windows()`, `desktop.active_window` |
| dialog penjiresiniň dolandyryş elementleri | `dialog.controls()` |

`Widget.name` stil tablisasyndaky `#name` selektorynyň gabat gelýän zadydyr; ol id däl.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) widjete klawiaturany berýär we muny başaryp-başarmandygyny
jogap berýär: onuň `can_focus`-y bolmaly, görünmeli, öçürilen bolmaly däl, birikdirilen bolmaly we eger bar bolsa
iň üstündäki dialog penjiresiniň içinde bolmaly. `app.focus_next()` we `app.focus_next(reverse=True)` Tab we
Shift+Tab-dyr.

**Fokusy görkezilýän zady üýtgedýän şol bir çagyryşda geçiriň**, hiç haçan effektden däl, sebäbi effekt diňe tutuş
wakalar toplumyndan soň işleýär:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialog penjiresi ýa-da penjire haýsy dolandyryş elementiniň klawiaturany ilki aljakdygyny `first_focus` bilen
belgilemede ýa-da açar söz hökmünde aýdýar.

## Aýyrmak

`parent.remove(child)` çagany we onuň aşagyndaky hemme zady aýyrýar (unmount), olaryň `unmounting()`-ini işledýär,
effektlerini ýok edýär we fokus içinde bolan bolsa ony taşlaýar. Widjeti soňra ýene goşup bolýar.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Penjireleri we dialog penjirelerini ýapmak

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Dialog penjiresini ýa-da penjiräni hiç haçan ene widjetinden el bilen aýyrmaň: `close()` mundan başga ony garaşýana
jogap berýär we indiki penjiräni işjeňleşdirýär.

## Dialog penjirelerini işleýjilerden başlatmak

Dialog penjiresine garaşýan işleýji programmany doňdurýar: ol dialog penjiresini çyzmaly we onuň düwmelerini
ýetirmeli sikli eýeläp saklaýar. Işi `spawn` bilen başladyň we gaýdyp geliň:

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

`spawn` işleýän programmany talap edýär; programma birikdirilmedik widjetde ol kadadan çykma döredýär.
