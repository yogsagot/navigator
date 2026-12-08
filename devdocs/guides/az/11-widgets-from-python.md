<!-- source: 5d5c54aadec6 -->
# Python-dan vidcetlər

Nişanlamanın etdiyi hər şeyi Python-da etmək olar: nişanlama sadəcə Python kodu generasiya edir. Bu səhifədə vidcetlər
kodda qurulur, dəyişdirilir, bağlanır, tapılır, fokus alır və silinir, sonda isə ən çox çaşdıran qaydalar toplanır.

## Qurmaq

Hər [`Widget`](../../reference/navkit/widget.md#widget) həndəsəsini və `parent`-i açar sözlər (keyword) kimi alır.
Komponent bundan əlavə elan etdiyi hər xassəni də alır:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Komponentin nişanlamasının qurduğu hər uşaq konstruktordan sonra artıq mövcuddur: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Əlavə etmək və yerləşdirmək

`parent.add(child)` (və ya konstruktorda `parent=`) vidceti qoşur. Artıq ekranda olan vidcetə əlavə edildikdə o, dərhal
yerləşdirilir və ağaca qoşulur (mount).

Adi `Widget` valideyni, tərəflərdən biri **bağlanmayıbsa**, uşaqlarını öz ölçüsünə uyğun yerləşdirir. Uşağı özünüz
yerləşdirmək üçün onu bağlayın:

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

Nişanlama komponentinin (`Dialog`, `Window`) uşaqları onlara veriləni saxlayır: komponent heç vaxt uşaqlarını
yerləşdirmir.

## Öz vidcetiniz, ekransız işlədilən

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

- Hər `on_*` emaledicisi `async def`-dir; sinxron emaledici sinif yaradılanda rədd edilir.
- Emaledici hadisəni emal etdikdə True qaytarır.
- Harada yazılırsa yazılsın, reaktiv atribut onu oxuyan hər şeyi yenidən çəkdirir.

## Xassələri dəyişmək

Reaktiv atributa qiymət mənimsədin, onu oxuyan hər şey ona uyğunlaşacaq. İki şey ya rədd edilir, ya da gözdən qaçır:

- **Canlı bağlamanın üzərinə mənimsətmə istisna atır.** Əvvəlcə `unbind()` edin.
- **Kolleksiya dəyişmiş sayılması üçün dəyişdirilməməli, əvəz olunmalıdır**: `w.items = [*w.items, "new"]`, heç vaxt
  `w.items.append("new")` yox.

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

`unbind()` atributu sətirlə deyil, elanı ilə adlandırır (`Widget.width`, `Label.text`).

**Güzəştli** (yielding) bağlama, adi mənimsətmənin rədd edilmədən əvəz etdiyi standart qiymətdir. Nişanlamanın
tərcümə olunan başlıqları belə bağlanır, buna görə `dialog.ok.text = "~S~ave"` `text: "O~K~"` üzərində işləyir:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Vidcetin görünüşü `inline_style` və ya `merge_style()` ilə yazılır; onun `style`-ı hesablanandır və ona qiymət
mənimsətmək olmaz.

## Effektlər `mounted()`-ə aiddir

[`effect`](../../reference/navkit/reactive.md#effect) funksiyanı indi işlədir və oxuduğu şey dəyişdikcə yenidən
işlədir. Vidcetin silinməsi onun effektlərini ləğv edir, ona görə çıxarılıb geri qoyula bilən vidcet (hər dialoq, hər
pəncərə) onları hər qoşulmada işləyən [`mounted()`](../../reference/navkit/widget.md#widgetmounted) metodunda elan edir.
Reaktiv qrafikdən kənarda olan hər şeyi (taymer, proses)
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) metodunda azad edin.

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

İşləyən dövrdən kənarda, dəyişiklik ilə effektin etdiyini oxumaq arasında `navigator.testing`-dən `settle()` çağırın.

## Vidcetləri tapmaq

Sorğu dili yoxdur; ağac adi atributlardır.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Nəyə çatmaq | İstifadə edin |
|---|---|
| nişanlamadakı uşaq | atribut kimi onun `id`-si: `dialog.ok`, `field.entry` |
| ağac | `widget.children`, `widget.parent` |
| tətbiq | `widget.application` (qoşulana qədər None) |
| klaviatura kimdədir | `app.focused` |
| üstdəki dialoq və ya menyu | `app.modal` |
| pəncərələr | `desktop.windows()`, `desktop.active_window` |
| dialoqun idarəetmə elementləri | `dialog.controls()` |

`Widget.name` üslub cədvəlindəki `#name` selektorunun uyğunlaşdırdığıdır; o, id deyil.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) vidcetə klaviaturanı verir və bunun alınıb-alınmadığını
qaytarır: vidcetin `can_focus`-u olmalı, görünən, aktiv və qoşulmuş olmalı, üstdə dialoq varsa, onun daxilində
olmalıdır. `app.focus_next()` və `app.focus_next(reverse=True)` Tab və Shift+Tab-dır.

**Fokusu göstərilən şeyi dəyişən eyni çağırışda keçirin**, heç vaxt effektdən yox; effekt yalnız bütün hadisə
paketindən sonra işləyir:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialoq və ya pəncərə klaviaturanı ilk alan idarəetmə elementini `first_focus` ilə, nişanlamada və ya açar söz kimi
göstərir.

## Silmək

`parent.remove(child)` uşağı və altındakı hər şeyi ağacdan ayırır (unmount), onların `unmounting()`-ini işlədir,
effektlərini ləğv edir və fokus içəridə idisə, onu götürür. Vidceti sonra yenidən əlavə etmək olar.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Pəncərələri və dialoqları bağlamaq

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Dialoqu və ya pəncərəni heç vaxt valideynindən əl ilə silməyin: `close()` həm də onu gözləyənə cavab verir və növbəti
pəncərəni aktivləşdirir.

## Dialoqları emaledicilərdən işə salmaq

Dialoqu gözləyən emaledici proqramı dondurur: o, dialoqu çəkəcək və düymələrini çatdıracaq dövrü tutub saxlayır. İşi
`spawn` ilə başladın və qayıdın:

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

`spawn` işləyən tətbiq tələb edir; tətbiqə qoşulmamış vidcetdə istisna atır.
