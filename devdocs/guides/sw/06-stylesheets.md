<!-- source: 315cf2589486 -->
# Laha za mitindo

Rangi haziandikwi kamwe kwenye msimbo. Wijeti huchora kwa `self.style` au `self.part_style(...)`, na laha ya mitindo ya `.nss` husema hizo ni nini. Lugha hii ina umbo la CSS: viteuzi (selectors), mabano ya kujipinda, na mtiririko (cascade) kwa umahususi (specificity).

## Laha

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

Matamko ni sehemu za [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- au sifa ambayo wijeti hutangaza (tazama hapa chini). Thamani ni halisi (literals):

| Aina | Uandishi |
|---|---|
| rangi yenye jina | `black` ... `light_gray`, `dark_gray` ... `white` (majina kumi na sita ya VGA) |
| faharasa ya paleti | `0` hadi `255` |
| rangi halisi (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| ya kituo chenyewe | `default` (kwenye `fg` na `bg`) |
| bendera | `true`, `false` |
| kigeu | `$name` |

Sifa isiyojulikana, thamani isiyosomeka au kigeu kisichofafanuliwa ni hitilafu inayotaja mstari.

## Viteuzi

| Kiteuzi | Hulingana na |
|---|---|
| `Panel` | wijeti ambayo darasa lake, au darasa msingi, linaitwa `Panel` |
| `.default` | wijeti yenye darasa hilo katika `classes` |
| `:focused` | wijeti ambayo atribuuti yake ya jina hilo ni kweli (`focused`, `focus_within`, `hovered`, `inert`, au atribuuti yoyote tendaji yako) |
| `:not(.hidden)` | ukanushi wa kiteuzi ambatani (compound) |
| `#clock` | wijeti ambayo `name` yake ni `clock` |
| `Panel::row` | *sehemu* ambayo wijeti huchora, si wijeti |
| `Dialog Button`, `Dialog > Button` | kizazi (descendant), mtoto |

Umahususi ni ule wa CSS: majina, kisha madarasa na hali, kisha aina. Sare huamuliwa kwa kanuni iliyopakiwa baadaye. Hakuna `!important`.

`#name` hulingana na [`Widget.name`](../../reference/navkit/widget.md#widgetname) tendaji, si `id` ya markup. Wijeti inayotajwa na kanuni inahitaji `name: "clock"` katika markup yake.

## Mtiririko

[`style`](../../reference/navkit/widget.md#widgetstyle) ya wijeti hukokotolewa kwa mpangilio huu:

1. mtindo wa mzazi (kila sehemu ya `Style` hurithiwa),
2. kanuni zinazolingana,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) ya wijeti yenyewe.

Wijeti ambayo laha haisemi chochote kuihusu huonekana kama kontena lake. `style` haiwezi kupewa thamani; badilisha mtindo wa wijeti moja kupitia mtindo wake wa ndani (inline), au kwa kuipa darasa:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Ni atribuuti tendaji pekee zinazobadilisha mtindo: `:state` inayosoma atribuuti ya kawaida hulingana mara moja na kamwe tena.

## Sehemu

Kile ambacho wijeti huchora ambacho si wijeti yake yenyewe -- safu za orodha, kichwa cha fremu -- ni sehemu (part). Wijeti hutangaza sehemu zake na hupitisha hali zao inapochora.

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

- `part_style(part, *, classes=(), **states)` huchukua madarasa na hali za sehemu; hali zenye thamani ya kweli pekee ndizo huhesabiwa.
- Sehemu hurithi kutoka kwa mtindo wa wijeti yenyewe; hali au darasa la wijeti yenyewe linaweza kuibana sehemu: `Panel:active::row`, `EditWindow.modified::title`.
- Jina la sehemu ambalo wijeti haiorodheshi katika `parts` hutupa hitilafu (exception) katika uchoraji wa kwanza.
- Tafuta mtindo wa sehemu mara moja kwa kila safu au fremu, si kwa kila seli.

## Sifa za mtindo

Mpangilio ambao si rangi -- mpaka, seti ya herufi -- ni [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) iliyotangazwa kwenye wijeti inayousoma. Thamani chaguomsingi hutoa aina; `values` huwekea neno kuu kikomo cha msamiati. Hizi hazirithiwi.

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

Kusoma sifa ya mtindo hutoa jibu la mtiririko; kuipa thamani hutupa hitilafu. Laha inayotaja sifa ambayo hakuna wijeti iliyoingizwa inayoitangaza hukataliwa, kwa hiyo **laha huchanganuliwa baada ya wijeti inazopamba kuingizwa**. `Widget.border` (`single`, `double`, ...) na `Widget.caret` (umbo la kielekezi) zimetangazwa kwenye kila wijeti.

## Katika markup

Kizuizi (block) cha `style:` cha kijenzi ni mtindo wake wa ndani, katika sarufi ya thamani ya laha yenyewe, vigeu vikiwemo:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Kupakia laha na mandhari

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) husoma laha moja; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) na [`load(pairs)`](../../reference/navkit/stylesheet.md#load) huunganisha kadhaa kwa mpangilio. Vigeu kutoka kwa zote huunganishwa kwanza, vya baadaye vikishinda, kwa hiyo mandhari ni laha ya fasili za vigeu inayopakiwa baada ya kanuni.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Wijeti inaweza kuleta laha yake yenyewe katika [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), ambayo kisha huitawala yenyewe na mti wake mdogo badala ya laha ya programu.

Kanuni za Navigator ziko katika `navigator/styles/navigator.nss` (pamoja na `attributes.nss`); kila mandhari katika `navigator/styles/themes/` hufafanua vigeu. `load_scheme(theme)` katika `navigator/lib/appearance/scheme.py` huingiza wijeti na kuzisoma kwa mpangilio:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` huchagua moja wakati wa kuanza na `--list-themes` huzitaja; paleti za mtumiaji za *Chaguo > Rangi* na mandhari zilizohifadhiwa huishi kando ya `navigator.ini`.
