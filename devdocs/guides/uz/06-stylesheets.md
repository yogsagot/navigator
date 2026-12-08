<!-- source: 315cf2589486 -->
# Uslublar jadvallari

Ranglar hech qachon kodda yozilmaydi. Vidjet `self.style` yoki `self.part_style(...)` bilan chizadi, ular nima
ekanini esa `.nss` uslublar jadvali aytadi. Til shakli boʻyicha CSS ga oʻxshaydi: selektorlar, jingalak qavslar,
aniqlik darajasi (specificity) boʻyicha kaskad.

## Jadval

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

Eʼlonlar -- [`Style`](../../reference/navkit/style.md#style) maydonlari (`fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike`) yoki vidjet eʼlon qiladigan xususiyat (pastda). Qiymatlar literallardir:

| Turi | Yozilishi |
|---|---|
| nomlangan rang | `black` ... `light_gray`, `dark_gray` ... `white` (VGA ning oʻn olti nomi) |
| palitra indeksi | `0` dan `255` gacha |
| haqiqiy rang (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalning oʻz rangi | `default` (`fg` va `bg` da) |
| bayroq | `true`, `false` |
| oʻzgaruvchi | `$name` |

Notanish xususiyat, oʻqib boʻlmaydigan qiymat yoki aniqlanmagan oʻzgaruvchi satrni koʻrsatuvchi xatodir.

## Selektorlar

| Selektor | Nimaga mos keladi |
|---|---|
| `Panel` | sinfi yoki asosiy sinfi `Panel` deb nomlangan vidjet |
| `.default` | `classes` ida shu klass boʻlgan vidjet |
| `:focused` | shu nomli atributi rost boʻlgan vidjet (`focused`, `focus_within`, `hovered`, `inert` yoki sizning istalgan reaktiv atributingiz) |
| `:not(.hidden)` | murakkab selektorning inkori |
| `#clock` | `name` i `clock` boʻlgan vidjet |
| `Panel::row` | vidjet emas, balki vidjet chizadigan *qism* |
| `Dialog Button`, `Dialog > Button` | avlod, bola |

Aniqlik darajasi CSS dagidek: avval nomlar, keyin klasslar va holatlar, keyin turlar. Teng boʻlsa, keyinroq
yuklangan qoida yutadi. `!important` yoʻq.

`#name` belgilashdagi `id` ga emas, reaktiv [`Widget.name`](../../reference/navkit/widget.md#widgetname) ga mos
keladi. Qoida nomlagan vidjetning belgilashida `name: "clock"` boʻlishi kerak.

## Kaskad

Vidjetning [`style`](../../reference/navkit/widget.md#widgetstyle) qiymati hisoblanadigan qiymat boʻlib, quyidagi
tartibda hosil boʻladi:

1. ota vidjetning uslubi (har bir `Style` maydoni meros oladi),
2. mos keladigan qoidalar,
3. vidjetning oʻz [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) i.

Jadval hech narsa demagan vidjet oʻz konteyneriga oʻxshab koʻrinadi. `style` ga qiymat berib boʻlmaydi; bitta
vidjetning uslubini uning ichki uslubi orqali yoki unga klass belgilab oʻzgartiring:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Uslubni faqat reaktiv atributlar oʻzgartiradi: oddiy atributni oʻqiydigan `:state` bir marta mos keladi va boshqa
hech qachon.

## Qismlar

Vidjet chizadigan, lekin oʻzi alohida vidjet boʻlmagan narsa -- roʻyxat satrlari, ramka sarlavhasi -- qismdir.
Vidjet oʻz qismlarini eʼlon qiladi va chizayotganda ularning holatlarini uzatadi.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` qismning klasslari va holatlarini oladi; faqat rost holatlar
  hisobga olinadi.
- Qism vidjetning oʻz uslubidan meros oladi; vidjetning oʻz holati yoki klassi qismni toraytirishi mumkin:
  `Panel:active::row`, `EditWindow.modified::title`.
- Vidjet `parts` da sanab oʻtmagan qism nomi birinchi chizishda istisno chiqaradi.
- Qismni har bir katak uchun emas, har bir satr yoki kadr uchun bir marta aniqlang.

## Uslub xususiyatlari

Rang boʻlmagan sozlama -- chegara, belgilar toʻplami -- uni oʻqiydigan vidjetda eʼlon qilingan
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) dir. Standart qiymat turini belgilaydi;
`values` kalit soʻzni lugʻat bilan cheklaydi. Ular meros qilib olinmaydi.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

Uslub xususiyatini oʻqish kaskad javobini beradi; unga qiymat berish istisno chiqaradi. Hech bir import qilingan
vidjet eʼlon qilmagan xususiyatni nomlagan jadval rad etiladi, shuning uchun **jadval u uslub beradigan
vidjetlar import qilingandan keyin tahlil qilinadi**. `Widget.border` (`single`, `double`, ...) va `Widget.caret`
(kursor shakli) har bir vidjetda eʼlon qilingan.

## Belgilash tilida

Komponentning `style:` bloki -- uning ichki uslubi, jadvalning oʻz qiymat grammatikasida, oʻzgaruvchilar bilan
birga:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Jadvallar va mavzularni yuklash

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) bitta jadvalni oʻqiydi;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) va
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) bir nechtasini tartib bilan birlashtiradi. Avval
ularning hammasidagi oʻzgaruvchilar birlashtiriladi, keyingilari yutadi, shuning uchun mavzu -- qoidalardan keyin
yuklanadigan oʻzgaruvchi taʼriflari jadvali.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Vidjet oʻz jadvalini [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) da olib kelishi mumkin,
shunda u ilovaning jadvali oʻrniga vidjetning oʻzini va uning quyi daraxtini boshqaradi.

Navigator qoidalari `navigator/styles/navigator.nss` da (`attributes.nss` bilan birga); `navigator/styles/themes/`
dagi har bir mavzu oʻzgaruvchilarni aniqlaydi. `navigator/lib/appearance/scheme.py` dagi `load_scheme(theme)`
vidjetlarni import qiladi va jadvallarni tartib bilan oʻqiydi:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` ishga tushishda bittasini tanlaydi, `--list-themes` esa ularni sanab beradi; foydalanuvchining
*Parametrlar > Ranglar* palitralari va saqlangan mavzulari `navigator.ini` yonida turadi.
