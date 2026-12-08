<!-- source: 315cf2589486 -->
# Stil sayfaları

Renkler asla kodda yazılmaz. Bir widget `self.style` ya da `self.part_style(...)` ile çizer, bunların ne olduğunu da
bir `.nss` stil sayfası söyler. Dil biçim olarak CSS'tir: seçiciler, süslü parantezler, özgüllüğe göre bir
basamaklama (cascade).

## Bir sayfa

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

Bildirimler [`Style`](../../reference/navkit/style.md#style)'ın alanlarıdır -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- ya da bir widget'ın bildirdiği bir özellik (aşağıda). Değerler sabit değerlerdir:

| Tür | Yazılışı |
|---|---|
| adlandırılmış renk | `black` ... `light_gray`, `dark_gray` ... `white` (on altı VGA adı) |
| palet dizini | `0` ile `255` arası |
| gerçek renk | `#0088ff`, `rgb(0, 136, 255)` |
| terminalin kendi rengi | `default` (`fg` ve `bg` üzerinde) |
| bayrak | `true`, `false` |
| değişken | `$name` |

Bilinmeyen bir özellik, okunamayan bir değer ya da tanımsız bir değişken, satırı belirten bir hatadır.

## Seçiciler

| Seçici | Eşleştiği |
|---|---|
| `Panel` | sınıfının ya da bir temel sınıfının adı `Panel` olan widget |
| `.default` | `classes` içinde o sınıfı bulunan widget |
| `:focused` | o adlı özniteliği doğru olan widget (`focused`, `focus_within`, `hovered`, `inert` ya da sizin herhangi bir reaktif özniteliğiniz) |
| `:not(.hidden)` | bir bileşik seçicinin olumsuzu |
| `#clock` | `name` değeri `clock` olan widget |
| `Panel::row` | widget'ın çizdiği bir *parça*, widget değil |
| `Dialog Button`, `Dialog > Button` | alt soy, doğrudan alt öğe |

Özgüllük CSS'tekiyle aynıdır: önce adlar, sonra sınıflar ve durumlar, sonra türler. Eşitlikte sonra yüklenen kural
kazanır. `!important` yoktur.

`#name`, işaretlemedeki bir `id` ile değil, reaktif
[`Widget.name`](../../reference/navkit/widget.md#widgetname) ile eşleşir. Bir kuralın adıyla andığı widget'ın
işaretlemesinde `name: "clock"` bulunmalıdır.

## Basamaklama

Bir widget'ın [`style`](../../reference/navkit/widget.md#widgetstyle) değeri şu sırayla hesaplanır:

1. üst öğenin stili (her `Style` alanı miras alınır),
2. eşleşen kurallar,
3. widget'ın kendi [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) değeri.

Sayfanın hakkında hiçbir şey söylemediği bir widget, kapsayıcısı gibi görünür. `style`'a değer atanamaz; tek bir
widget'ın stilini satır içi stiliyle ya da ona bir sınıf ekleyerek değiştirin:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stili yalnızca reaktif öznitelikler değiştirir: düz bir özniteliği okuyan bir `:state` bir kez eşleşir ve bir daha
asla.

## Parçalar

Bir widget'ın çizdiği ama kendi başına bir widget olmayan şey -- bir listenin satırları, bir çerçevenin başlığı --
bir parçadır. Widget parçalarını bildirir ve çizerken durumlarını iletir.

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

- `part_style(part, *, classes=(), **states)` parçanın sınıflarını ve durumlarını alır; yalnızca doğru (truthy)
  durumlar sayılır.
- Bir parça widget'ın kendi stilinden miras alır; widget'ın kendi durumu ya da sınıfı bir parçayı daraltabilir:
  `Panel:active::row`, `EditWindow.modified::title`.
- Widget'ın `parts` içinde listelemediği bir parça adı, ilk çizimde istisna fırlatır.
- Bir parçayı hücre başına değil, satır ya da kare başına bir kez çözün.

## Stil özellikleri

Renk olmayan bir ayar -- bir kenarlık, bir karakter kümesi -- onu okuyan widget üzerinde bildirilmiş bir
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)'dir. Varsayılan değer türü belirler; `values`
bir anahtar sözcüğü bir sözcük dağarcığıyla sınırlar. Bunlar miras alınmaz.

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

Bir stil özelliğini okumak basamaklamanın yanıtını verir; ona değer atamak istisna fırlatır. İçe aktarılmış hiçbir
widget'ın bildirmediği bir özelliği anan sayfa reddedilir; bu yüzden **bir sayfa, stillendirdiği widget'lar içe
aktarıldıktan sonra ayrıştırılır**. `Widget.border` (`single`, `double`, ...) ve `Widget.caret` (imlecin biçimi) her
widget'ta bildirilmiştir.

## İşaretlemede

Bir bileşenin `style:` bloğu, değişkenler dahil sayfanın kendi değer dilbilgisiyle yazılmış satır içi stilidir:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Sayfaları ve temaları yüklemek

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) tek bir sayfa okur;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) ve [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
birkaçını sırayla birleştirir. Önce hepsinin değişkenleri birleştirilir, sonrakiler kazanır; bu yüzden bir tema,
kurallardan sonra yüklenen değişken tanımlarından oluşan bir sayfadır.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Bir widget kendi sayfasını [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) içinde getirebilir; o
zaman uygulamanınki yerine bu sayfa onu ve alt ağacını yönetir.

Navigator'ın kuralları `navigator/styles/navigator.nss`'tedir (`attributes.nss` ile birlikte);
`navigator/styles/themes/` içindeki her tema değişkenleri tanımlar. `navigator/lib/appearance/scheme.py` içindeki
`load_scheme(theme)` widget'ları içe aktarır ve sayfaları sırayla okur:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` başlangıçta birini seçer, `--list-themes` ise adlarını sıralar; kullanıcının Seçenekler > Renkler
paletleri ve saklanan temaları `navigator.ini`'nin yanında durur.
