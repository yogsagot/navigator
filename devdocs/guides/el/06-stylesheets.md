<!-- source: 315cf2589486 -->
# Φύλλα στυλ

Τα χρώματα δεν γράφονται ποτέ στον κώδικα. Ένα widget σχεδιάζει με το `self.style` ή το `self.part_style(...)`, και ένα φύλλο στυλ `.nss` λέει τι είναι αυτά. Η γλώσσα έχει τη μορφή της CSS: επιλογείς (selectors), άγκιστρα, διαδοχή (cascade) κατά εξειδίκευση (specificity).

## Ένα φύλλο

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

Οι δηλώσεις είναι τα πεδία του [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- ή μια ιδιότητα που δηλώνει ένα widget (βλ. παρακάτω). Οι τιμές είναι κυριολεκτικές:

| Είδος | Γραφή |
|---|---|
| χρώμα με όνομα | `black` ... `light_gray`, `dark_gray` ... `white` (τα δεκαέξι ονόματα της VGA) |
| δείκτης παλέτας | `0` έως `255` |
| πραγματικό χρώμα (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| του ίδιου του τερματικού | `default` (στα `fg` και `bg`) |
| σημαία | `true`, `false` |
| μεταβλητή | `$name` |

Μια άγνωστη ιδιότητα, μια τιμή που δεν διαβάζεται ή μια μη ορισμένη μεταβλητή είναι σφάλμα που αναφέρει τη γραμμή.

## Επιλογείς

| Επιλογέας | Ταιριάζει με |
|---|---|
| `Panel` | ένα widget του οποίου η κλάση, ή μια βασική κλάση, ονομάζεται `Panel` |
| `.default` | ένα widget με αυτή την κλάση στο `classes` |
| `:focused` | ένα widget του οποίου το χαρακτηριστικό με αυτό το όνομα είναι αληθές (`focused`, `focus_within`, `hovered`, `inert`, ή οποιοδήποτε δικό σας αντιδραστικό χαρακτηριστικό) |
| `:not(.hidden)` | η άρνηση ενός σύνθετου επιλογέα |
| `#clock` | ένα widget του οποίου το `name` είναι `clock` |
| `Panel::row` | ένα *τμήμα* που σχεδιάζει το widget, όχι widget |
| `Dialog Button`, `Dialog > Button` | απόγονος, άμεσο παιδί |

Η εξειδίκευση είναι αυτή της CSS: ονόματα, έπειτα κλάσεις και καταστάσεις, έπειτα τύποι. Σε ισοπαλία υπερισχύει ο κανόνας που φορτώθηκε αργότερα. Δεν υπάρχει `!important`.

Το `#name` ταιριάζει με το αντιδραστικό [`Widget.name`](../../reference/navkit/widget.md#widgetname), όχι με ένα `id` της σήμανσης. Ένα widget που το ονομάζει κάποιος κανόνας χρειάζεται `name: "clock"` στη σήμανσή του.

## Η διαδοχή

Το [`style`](../../reference/navkit/widget.md#widgetstyle) ενός widget είναι υπολογιζόμενη τιμή, με αυτή τη σειρά:

1. το στυλ του γονέα (κάθε πεδίο του `Style` κληρονομείται),
2. οι κανόνες που ταιριάζουν,
3. το [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) του ίδιου του widget.

Ένα widget για το οποίο το φύλλο δεν λέει τίποτα μοιάζει με τον περιέκτη του. Στο `style` δεν γίνεται ανάθεση· αλλάξτε το στυλ ενός μεμονωμένου widget μέσω του ενσωματωμένου στυλ του ή δίνοντάς του μια κλάση:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Μόνο τα αντιδραστικά χαρακτηριστικά αλλάζουν το στυλ: ένα `:state` που διαβάζει απλό χαρακτηριστικό ταιριάζει μία φορά και ποτέ ξανά.

## Τμήματα

Ό,τι σχεδιάζει ένα widget και δεν είναι δικό του widget -- οι γραμμές μιας λίστας, ο τίτλος ενός περιγράμματος -- είναι τμήμα (part). Το widget δηλώνει τα τμήματά του και περνά τις καταστάσεις τους όταν σχεδιάζει.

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

- Το `part_style(part, *, classes=(), **states)` δέχεται τις κλάσεις και τις καταστάσεις του τμήματος· μετρούν μόνο οι αληθείς καταστάσεις.
- Ένα τμήμα κληρονομεί από το στυλ του ίδιου του widget· μια κατάσταση ή κλάση του widget μπορεί να περιορίσει ένα τμήμα: `Panel:active::row`, `EditWindow.modified::title`.
- Ένα όνομα τμήματος που το widget δεν απαριθμεί στο `parts` εγείρει εξαίρεση στην πρώτη σχεδίαση.
- Υπολογίστε ένα τμήμα μία φορά ανά γραμμή ή καρέ, όχι ανά κελί.

## Ιδιότητες στυλ

Μια ρύθμιση που δεν είναι χρώμα -- ένα περίγραμμα, ένα σύνολο χαρακτήρων -- είναι μια [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) που δηλώνεται στο widget που τη διαβάζει. Η προεπιλογή δίνει τον τύπο· το `values` περιορίζει μια λέξη-κλειδί σε ένα λεξιλόγιο. Αυτές δεν κληρονομούνται.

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

Η ανάγνωση μιας ιδιότητας στυλ δίνει την απάντηση της διαδοχής· η ανάθεση σε μία εγείρει εξαίρεση. Ένα φύλλο που ονομάζει ιδιότητα την οποία δεν δηλώνει κανένα εισαγμένο widget απορρίπτεται, οπότε **ένα φύλλο αναλύεται αφού εισαχθούν τα widget που μορφοποιεί**. Τα `Widget.border` (`single`, `double`, ...) και `Widget.caret` (το σχήμα του δρομέα) δηλώνονται σε κάθε widget.

## Στη σήμανση

Το μπλοκ `style:` ενός συστατικού είναι το ενσωματωμένο στυλ του, στη γραμματική τιμών του ίδιου του φύλλου, μαζί με τις μεταβλητές:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Φόρτωση φύλλων και θεμάτων

Το [`parse(text)`](../../reference/navkit/stylesheet.md#parse) διαβάζει ένα φύλλο· τα [`read(*paths)`](../../reference/navkit/stylesheet.md#read) και [`load(pairs)`](../../reference/navkit/stylesheet.md#load) συγχωνεύουν πολλά με τη σειρά. Οι μεταβλητές όλων τους συγχωνεύονται πρώτες, με τις μεταγενέστερες να υπερισχύουν, οπότε ένα θέμα είναι ένα φύλλο ορισμών μεταβλητών που φορτώνεται μετά τους κανόνες.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Ένα widget μπορεί να φέρει το δικό του φύλλο στο [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), το οποίο τότε διέπει το ίδιο και το υποδέντρο του αντί για εκείνο της εφαρμογής.

Οι κανόνες του Navigator είναι το `navigator/styles/navigator.nss` (μαζί με το `attributes.nss`)· κάθε θέμα στο `navigator/styles/themes/` ορίζει τις μεταβλητές. Το `load_scheme(theme)` στο `navigator/lib/appearance/scheme.py` εισάγει τα widget και τα διαβάζει με τη σειρά:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

Το `--theme NAME` επιλέγει ένα κατά την εκκίνηση και το `--list-themes` τα απαριθμεί· οι παλέτες του χρήστη από Επιλογές > Χρώματα και τα αποθηκευμένα θέματα βρίσκονται δίπλα στο `navigator.ini`.
