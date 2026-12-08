<!-- source: 315cf2589486 -->
# Fogli di stile

I colori non si scrivono mai nel codice. Un widget disegna con `self.style` o `self.part_style(...)`, e un foglio di
stile `.nss` dice che cosa sono. Il linguaggio ha la forma del CSS: selettori, parentesi graffe, una cascata per
specificità.

## Un foglio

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

Le dichiarazioni sono i campi di [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- oppure una proprietà che un widget dichiara (più avanti). I valori sono
letterali:

| Tipo | Scrittura |
|---|---|
| colore con nome | `black` ... `light_gray`, `dark_gray` ... `white` (i sedici nomi VGA) |
| indice della tavolozza | da `0` a `255` |
| true color | `#0088ff`, `rgb(0, 136, 255)` |
| quello del terminale | `default` (su `fg` e `bg`) |
| flag | `true`, `false` |
| variabile | `$name` |

Una proprietà sconosciuta, un valore illeggibile o una variabile non definita sono un errore che indica la riga.

## Selettori

| Selettore | Corrisponde a |
|---|---|
| `Panel` | un widget la cui classe, o una classe base, si chiama `Panel` |
| `.default` | un widget che ha quella classe in `classes` |
| `:focused` | un widget il cui attributo con quel nome è vero (`focused`, `focus_within`, `hovered`, `inert` o un qualsiasi tuo attributo reattivo) |
| `:not(.hidden)` | la negazione di un selettore composto |
| `#clock` | un widget il cui `name` è `clock` |
| `Panel::row` | una *parte* che il widget disegna, non un widget |
| `Dialog Button`, `Dialog > Button` | discendente, figlio |

La specificità è quella del CSS: nomi, poi classi e stati, poi tipi. A parità vince la regola caricata più tardi. Non
esiste `!important`.

`#name` corrisponde al [`Widget.name`](../../reference/navkit/widget.md#widgetname) reattivo, non a un `id` del markup.
Un widget nominato da una regola ha bisogno di `name: "clock"` nel suo markup.

## La cascata

Lo [`style`](../../reference/navkit/widget.md#widgetstyle) di un widget è calcolato, in quest'ordine:

1. lo stile del genitore (ogni campo di `Style` si eredita),
2. le regole che corrispondono,
3. lo [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) del widget stesso.

Un widget di cui il foglio non dice nulla ha l'aspetto del suo contenitore. `style` non si può assegnare; per cambiare
lo stile di un singolo widget usa il suo stile inline, oppure assegnagli una classe:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Solo gli attributi reattivi aggiornano lo stile: uno `:state` che legge un attributo semplice corrisponde una volta e
mai più.

## Parti

Ciò che un widget disegna e che non è un widget a sé -- le righe di un elenco, il titolo di una cornice -- è una parte.
Il widget dichiara le sue parti e ne passa gli stati quando disegna.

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

- `part_style(part, *, classes=(), **states)` riceve le classi e gli stati della parte; contano solo gli stati veri.
- Una parte eredita dallo stile del widget stesso; uno stato o una classe del widget possono restringere una parte:
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nome di parte che il widget non elenca in `parts` solleva un'eccezione al primo disegno.
- Risolvi una parte una volta per riga o per frame, non per cella.

## Proprietà di stile

Un'impostazione che non è un colore -- un bordo, un insieme di caratteri -- è una
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) dichiarata sul widget che la legge. Il valore
predefinito ne dà il tipo; `values` limita una parola chiave a un vocabolario. Queste proprietà non si ereditano.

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

Leggere una proprietà di stile dà la risposta della cascata; assegnarne una solleva un'eccezione. Un foglio che nomina
una proprietà che nessun widget importato dichiara viene rifiutato, quindi **un foglio si analizza dopo aver importato
i widget a cui dà lo stile**. `Widget.border` (`single`, `double`, ...) e `Widget.caret` (la forma del cursore) sono
dichiarate su ogni widget.

## Nel markup

Il blocco `style:` di un componente è il suo stile inline, nella grammatica dei valori del foglio stesso, variabili
comprese:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Caricare fogli e temi

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) legge un foglio;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) e [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
ne fondono diversi in ordine. Le variabili di tutti vengono fuse per prime, e vincono quelle successive, quindi un tema
è un foglio di definizioni di variabili caricato dopo le regole.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un widget può portare un proprio foglio in [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), che allora
governa lui e il suo sottoalbero al posto di quello dell'applicazione.

Le regole di Navigator sono `navigator/styles/navigator.nss` (con `attributes.nss`); ogni tema in
`navigator/styles/themes/` definisce le variabili. `load_scheme(theme)` in `navigator/lib/appearance/scheme.py` importa
i widget e li legge in ordine:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` ne sceglie uno all'avvio e `--list-themes` li elenca; le tavolozze di Opzioni > Colori dell'utente e i temi
salvati stanno accanto a `navigator.ini`.
