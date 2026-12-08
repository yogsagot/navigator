<!-- source: 315cf2589486 -->
# Ոճերի աղյուսակներ

Գույները երբեք չեն գրվում կոդում։ Վիջեթը նկարում է `self.style` կամ `self.part_style(...)` ոճով, իսկ `.nss` ոճերի աղյուսակն ասում է, թե դրանք ինչ են։ Լեզուն ձևով CSS է. սելեկտորներ, ձևավոր փակագծեր, կասկադ ըստ սպեցիֆիկության։

## Ոճերի աղյուսակ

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

Հայտարարությունները [`Style`](../../reference/navkit/style.md#style) դասի դաշտերն են՝ `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike`, կամ վիջեթի հայտարարած հատկություն (տե՛ս ստորև)։ Արժեքները լիտերալներ են.

| Տեսակ | Գրելաձև |
|---|---|
| անվանված գույն | `black` ... `light_gray`, `dark_gray` ... `white` (VGA-ի տասնվեց անունները) |
| պալիտրայի ինդեքս | `0` մինչև `255` |
| իսկական գույն (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| տերմինալի սեփականը | `default` (`fg` և `bg` հատկություններում) |
| դրոշակ | `true`, `false` |
| փոփոխական | `$name` |

Անհայտ հատկությունը, չկարդացվող արժեքը կամ չսահմանված փոփոխականը սխալ են, որոնց հաղորդագրությունը նշում է տողը։

## Սելեկտորներ

| Սելեկտոր | Համընկնում է |
|---|---|
| `Panel` | վիջեթի հետ, որի դասը կամ բազային դասը կոչվում է `Panel` |
| `.default` | վիջեթի հետ, որի `classes` ցուցակում կա այդ դասը |
| `:focused` | վիջեթի հետ, որի համանուն ատրիբուտը ճշմարիտ է (`focused`, `focus_within`, `hovered`, `inert` կամ ձեր ցանկացած ռեակտիվ ատրիբուտ) |
| `:not(.hidden)` | բաղադրյալ սելեկտորի ժխտման հետ |
| `#clock` | վիջեթի հետ, որի `name` հատկությունը `clock` է |
| `Panel::row` | վիջեթի նկարած *մասի* հետ, որը վիջեթ չէ |
| `Dialog Button`, `Dialog > Button` | հետնորդի, երեխայի հետ |

Սպեցիֆիկությունը CSS-ի նման է. նախ անունները, ապա դասերն ու վիճակները, ապա տիպերը։ Հավասարության դեպքում հաղթում է ավելի ուշ բեռնված կանոնը։ `!important` չկա։

`#name` սելեկտորը համընկնում է ռեակտիվ [`Widget.name`](../../reference/navkit/widget.md#widgetname) հատկության, ոչ թե նշագրման `id` նույնացուցիչի հետ։ Վիջեթը, որը կանոնն անվանում է, իր նշագրման մեջ պետք է ունենա `name: "clock"`։

## Կասկադը

Վիջեթի [`style`](../../reference/navkit/widget.md#widgetstyle) ոճը հաշվարկվող է՝ հետևյալ հերթականությամբ.

1. ծնողի ոճը (`Style` դասի յուրաքանչյուր դաշտ ժառանգվում է),
2. համընկնող կանոնները,
3. վիջեթի սեփական [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) ոճը։

Վիջեթը, որի մասին աղյուսակը ոչինչ չի ասում, իր կոնտեյների տեսքն ունի։ `style` հատկությանը չի կարելի արժեք վերագրել. առանձին վիջեթի ոճը փոխեք նրա ներտող (inline) ոճով կամ նրան դաս նշանակելով.

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Ոճը թարմացնում են միայն ռեակտիվ ատրիբուտները. սովորական ատրիբուտ կարդացող `:state` սելեկտորը համընկնում է մեկ անգամ և այլևս երբեք։

## Մասեր

Այն, ինչ վիջեթը նկարում է, բայց առանձին վիջեթ չէ՝ ցուցակի տողերը, շրջանակի վերնագիրը, մաս է։ Վիջեթը հայտարարում է իր մասերը և նկարելիս փոխանցում դրանց վիճակները։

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

- `part_style(part, *, classes=(), **states)` մեթոդն ընդունում է մասի դասերն ու վիճակները. հաշվի են առնվում միայն ճշմարիտ վիճակները։
- Մասը ժառանգում է վիջեթի սեփական ոճից. վիջեթի սեփական վիճակը կամ դասը կարող է նեղացնել մասը՝ `Panel:active::row`, `EditWindow.modified::title`։
- Մասի անունը, որը վիջեթը չի նշում `parts` ցուցակում, առաջին նկարման ժամանակ բացառություն է նետում։
- Մասի ոճը որոշեք մեկ անգամ յուրաքանչյուր տողի կամ կադրի համար, ոչ թե յուրաքանչյուր բջջի։

## Ոճի հատկություններ

Կարգավորումը, որը գույն չէ՝ եզրագիծ, նիշերի հավաքածու, [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) է, որը հայտարարվում է այն կարդացող վիջեթի վրա։ Լռելյայն արժեքը որոշում է տիպը, իսկ `values` պարամետրը բանալի բառը սահմանափակում է թույլատրված բառերով։ Դրանք չեն ժառանգվում։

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

Ոճի հատկությունը կարդալիս ստացվում է կասկադի պատասխանը. դրան արժեք վերագրելը բացառություն է նետում։ Աղյուսակը, որն անվանում է հատկություն, որը ոչ մի ներմուծված վիջեթ չի հայտարարում, մերժվում է, ուստի **աղյուսակը վերլուծվում է այն վիջեթները ներմուծելուց հետո, որոնց այն ոճավորում է**։ `Widget.border` (`single`, `double`, ...) և `Widget.caret` (կուրսորի ձևը) հատկությունները հայտարարված են յուրաքանչյուր վիջեթի վրա։

## Նշագրման մեջ

Բաղադրիչի `style:` բլոկը նրա ներտող ոճն է՝ գրված աղյուսակի արժեքների նույն քերականությամբ, փոփոխականները ներառյալ.

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Աղյուսակների և թեմաների բեռնում

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) ֆունկցիան կարդում է մեկ աղյուսակ, իսկ [`read(*paths)`](../../reference/navkit/stylesheet.md#read) և [`load(pairs)`](../../reference/navkit/stylesheet.md#load) ֆունկցիաները հերթով միաձուլում են մի քանիսը։ Բոլորի փոփոխականները միաձուլվում են առաջինը, և ավելի ուշերը հաղթում են, ուստի թեման փոփոխականների սահմանումների աղյուսակ է, որը բեռնվում է կանոններից հետո։

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Վիջեթը կարող է բերել իր սեփական աղյուսակը [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) հատկության մեջ, որն այդ դեպքում կառավարում է նրան և նրա ենթածառը՝ հավելվածի աղյուսակի փոխարեն։

Navigator-ի կանոնները գտնվում են `navigator/styles/navigator.nss` ֆայլում (և `attributes.nss` ֆայլում). `navigator/styles/themes/` թղթապանակի յուրաքանչյուր թեմա սահմանում է փոփոխականները։ `navigator/lib/appearance/scheme.py` մոդուլի `load_scheme(theme)` ֆունկցիան ներմուծում է վիջեթները և հերթով կարդում դրանք.

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` դրոշակն ընտրում է թեման մեկնարկի ժամանակ, իսկ `--list-themes` դրոշակը թվարկում է դրանք. *Ընտրանքներ > Գույներ* մենյուի օգտատիրոջ պալիտրաներն ու պահված թեմաները գտնվում են `navigator.ini` ֆայլի կողքին։
