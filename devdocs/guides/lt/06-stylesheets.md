<!-- source: 315cf2589486 -->
# Stilių lapai

Spalvos niekada nerašomos kode. Valdiklis piešia su `self.style` arba `self.part_style(...)`, o `.nss` stilių lapas
nurodo, kas tai yra. Kalbos forma yra CSS: selektoriai, riestiniai skliaustai, kaskada pagal specifiškumą.

## Lapas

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

Deklaracijos yra [`Style`](../../reference/navkit/style.md#style) laukai -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- arba savybė, kurią aprašo valdiklis (žr. toliau). Reikšmės yra literalai:

| Rūšis | Užrašymas |
|---|---|
| spalvos pavadinimas | `black` ... `light_gray`, `dark_gray` ... `white` (šešiolika VGA pavadinimų) |
| paletės indeksas | nuo `0` iki `255` |
| tikroji spalva (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| paties terminalo | `default` (savybėms `fg` ir `bg`) |
| požymis | `true`, `false` |
| kintamasis | `$name` |

Nežinoma savybė, neperskaitoma reikšmė ar neapibrėžtas kintamasis yra klaida, nurodanti eilutę.

## Selektoriai

| Selektorius | Atitinka |
|---|---|
| `Panel` | valdiklį, kurio klasė arba bazinė klasė vadinasi `Panel` |
| `.default` | valdiklį, kurio `classes` yra ta klasė |
| `:focused` | valdiklį, kurio to paties pavadinimo atributas yra teisingas (`focused`, `focus_within`, `hovered`, `inert` ar bet kuris jūsų reaktyvusis atributas) |
| `:not(.hidden)` | sudėtinio selektoriaus neiginį |
| `#clock` | valdiklį, kurio `name` yra `clock` |
| `Panel::row` | valdiklio piešiamą *dalį*, o ne valdiklį |
| `Dialog Button`, `Dialog > Button` | palikuonį, vaiką |

Specifiškumas yra kaip CSS: vardai, tada klasės ir būsenos, tada tipai. Esant lygybei laimi vėliau įkeltos taisyklės.
`!important` nėra.

`#name` atitinka reaktyviąją [`Widget.name`](../../reference/navkit/widget.md#widgetname), o ne žymėjimo `id`.
Valdikliui, kurį įvardija taisyklė, žymėjime reikia `name: "clock"`.

## Kaskada

Valdiklio [`style`](../../reference/navkit/widget.md#widgetstyle) yra apskaičiuojamoji reikšmė, sudaroma šia tvarka:

1. tėvo stilius (paveldimas kiekvienas `Style` laukas),
2. atitinkančios taisyklės,
3. paties valdiklio [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Valdiklis, apie kurį lapas nieko nesako, atrodo kaip jo konteineris. `style` priskirti negalima; vieno valdiklio
stilių keiskite per jo įterptinį stilių arba pažymėdami jį klase:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stilių iš naujo keičia tik reaktyvieji atributai: `:state`, skaitantis paprastą atributą, suveikia vieną kartą ir
daugiau niekada.

## Dalys

Tai, ką valdiklis piešia, bet kas nėra atskiras valdiklis -- sąrašo eilutės, rėmelio pavadinimas, -- yra dalis.
Valdiklis aprašo savo dalis ir piešdamas perduoda jų būsenas.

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

- `part_style(part, *, classes=(), **states)` priima dalies klases ir būsenas; skaičiuojamos tik teisingos būsenos.
- Dalis paveldi iš paties valdiklio stiliaus; paties valdiklio būsena ar klasė gali susiaurinti dalį:
  `Panel:active::row`, `EditWindow.modified::title`.
- Dalies pavadinimas, kurio valdiklis neišvardija `parts`, iškelia išimtį per pirmąjį piešimą.
- Dalį nustatykite kartą eilutei ar kadrui, o ne kiekvienam langeliui.

## Stiliaus savybės

Nustatymas, kuris nėra spalva -- rėmelis, simbolių rinkinys, -- yra
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), aprašyta valdiklyje, kuris ją skaito.
Numatytoji reikšmė nurodo tipą; `values` apriboja raktinį žodį žodynu. Šios savybės nepaveldimos.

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

Stiliaus savybės skaitymas grąžina kaskados atsakymą; priskyrimas iškelia išimtį. Lapas, įvardijantis savybę, kurios
neaprašo joks importuotas valdiklis, atmetamas, todėl **lapas analizuojamas tik importavus valdiklius, kuriuos jis
stilizuoja**. `Widget.border` (`single`, `double`, ...) ir `Widget.caret` (žymeklio forma) aprašytos kiekviename
valdiklyje.

## Žymėjime

Komponento `style:` blokas yra jo įterptinis stilius, užrašytas paties lapo reikšmių gramatika, su kintamaisiais:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Lapų ir temų įkėlimas

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) perskaito vieną lapą;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) ir [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
sujungia kelis iš eilės. Pirmiausia sujungiami visų jų kintamieji, laimi vėlesni, todėl tema yra kintamųjų apibrėžimų
lapas, įkeliamas po taisyklių.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Valdiklis gali turėti savo lapą [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet); tada jis valdo
tą valdiklį ir jo pomedį vietoj programos lapo.

Navigator taisyklės yra `navigator/styles/navigator.nss` (su `attributes.nss`); kiekviena tema kataloge
`navigator/styles/themes/` apibrėžia kintamuosius. `load_scheme(theme)` iš `navigator/lib/appearance/scheme.py`
importuoja valdiklius ir perskaito lapus šia tvarka:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` parenka temą paleidžiant, o `--list-themes` jas išvardija; naudotojo *Parinktys > Spalvos* paletės ir
įrašytos temos laikomos šalia `navigator.ini`.
