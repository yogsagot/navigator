<!-- source: 6222934c4d1d -->
# Реактив утгууд

Реактив атрибут энгийн атрибут шиг харагддаг боловч түүнийг хэн уншсаныг санаж байдаг. Түүнийг өөрчилбөл түүнээс
гаргасан бүх зүйл хуучирна; түүнийг зурсан виджетүүд дахин зурагдана. Энэ бүхэн
[`navkit.reactive`](../../reference/navkit/reactive.md) дотор байдаг.

| Зарлалт | Юу вэ |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | эх үүсвэр: таны оноодог утга |
| [`computed`](../../reference/navkit/reactive.md#computed) | бусад утгаас гаргасан утга; тэдгээр өөрчлөгдсөний дараа уншихад дахин тооцоологдоно |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | илэрхийллийг дагадаг, *нэг объектын* реактив атрибут |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | оролтууд нь өөрчлөгдсөний дараа дахин ажилладаг гаж нөлөө |

## `reactive` ба `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__`-тэй ямар ч объект тэдгээрийг агуулж болно; [`Widget`](../../reference/navkit/widget.md#widget) дээр аль ч
реактив атрибутын өөрчлөлт дахин зурахыг хүснэ. Өөрчлөгдөх анхдагч утгыг `factory=`-ээр өгнө үү:
`entries: list = reactive(factory=list)`.

**Бичилтийг тайлбарын төрөлтэй (annotation) тулгаж шалгана.** `count: int = reactive(0)` нь `str`-ийг
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)-оор (`TypeError`) хүлээн авахгүй.
Шалгалтыг алгасахын тулд `Any` гэж тэмдэглэх эсвэл огт тэмдэглэхгүй байна уу.

## Цуглуулгыг солих ёстой

Атрибутад *өөр* утга оноох үед л өөрчлөлтийг анзаардаг. Жагсаалтыг байранд нь өөрчлөөд буцааж оноох нь юуг ч
өөрчлөхгүй.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Тооцоолсон утга бичиж болохгүй

Тооцоолсон утга (computed) цэвэр: түүнийг хэзээ ч, бүр зурах явцын дунд ч дахин ажиллуулж болно. Түүн дотроос
реактив атрибутад утга оноох нь [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) үүсгэнэ. Үүнд
эффект ашиглана уу.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Холболтууд

`obj.attr = bind(lambda obj: ...)` нь нэг объектын атрибутыг илэрхийллийг дагадаг болгоно. Илэрхийлэл атрибутыг
эзэмшдэг объектыг авна; энэ нь залхуу байдлаар ажиллаж, уншсан зүйлсийн аль нэг нь өөрчлөгдсөн үед л дахин
ажиллана. Тэмдэглэгээний шинж чанарын илэрхийллүүд яг үүн рүү хөрвүүлэгддэг.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Идэвхтэй холболтын дээгүүр утга оноох нь онцгой тохиолдол (exception) үүсгэнэ.** Эхлээд `unbind()` хийх, эсвэл
  солихын тулд өөр `bind()` оноогоорой.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ба [`peek()`](../../reference/navkit/reactive.md#peek) нь атрибутыг мөрөөр биш, классын атрибутаар нь
  (`Widget.width`) нэрлэнэ.
- Реактив биш атрибут дээрх `bind()` зүгээр л хадгалагдана: юу ч дагахгүй. Түүний repr болох
  `<unassigned binding ...>` үүнийг илчилнэ.
- Виджетийн өөрөө удирддаг шинж чанар, тухайлбал самбарын `path`, холбогдож чадахгүй: хэрэглэгч шилжих үед түүнд
  утга оноогддог. Оронд нь эхлэх утга өгнө үү.

## Эффектүүд

Эффект эхлээд шууд нэг удаа ажилладаг (ингэж юуг уншдагаа мэддэг), дараа нь тэдгээр утгын аль нэг нь өөрчлөгдсөний
дараа дахин ажиллана. Энэ нь хэзээ ч боловсруулагчийн дунд биш, **үйл явдлын багцын дараа, зурахын өмнө** ажилладаг.
Энэ нь утга оноох, урсгалаар дамжуулан диск унших болон бусад юуг ч хийж болно.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

Устгаж, буцааж тавьж болох аливаа виджетэд **эффектүүд `mounted()` дотор байх ёстой**:
[`remove()`](../../reference/navkit/widget.md#widgetremove) нь бүх дэд модны эффектүүдийг устгадаг бөгөөд буцааж
тавьсан виджет дахин залгагдана. `effect()` нь бариул буцаадаг бөгөөд түүний `dispose()` эффектийг эрт зогсооно.

Эффект дотор утгаас хамааралгүйгээр түүнийг уншихын тулд
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek)-ийг ашиглана уу; ихэвчлэн эффектийн оноох гэж
буй атрибутыг.

## Програмгүйгээр тестлэх

Давталт ажиллаагүй үед дараалалд байгаа эффектүүдийг хэн ч ажиллуулахгүй. Загварыг шууд өөрчилдөг тест шалгахаасаа
өмнө [`settle()`](../../reference/navigator/testing.md#settle)-ийг дуудна.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
