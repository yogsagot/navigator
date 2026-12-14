<!-- source: 9c2100ae9b4a -->
# Tooltip

Caseta în care se afișează `tooltip`-ul unui widget, indiciul (tooltip): navkit afișează una lângă indicator când
mouse-ul a stat nemișcat pe un widget care are unul și o ia la următoarea intrare. Shift+F11 afișează indiciul
locului unde se află tastatura, pentru un terminal care nu raportează un indicator nemișcat și pentru cine nu ia
mouse-ul în mână. Dumneavoastră dați textul; aplicația face caseta.

![O casetă de dialog cu a doua casetă de bifare în focus și indiciul ei afișat dedesubt](../../en/widgets/shots/tooltip.svg)

## În marcaj

`tooltip` este o proprietate a fiecărui widget, așa că este o singură linie oriunde este declarat widgetul:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Un cluster primește câte un indiciu pentru fiecare element (`tooltips`); un element fără indiciu afișează `tooltip`-ul
propriu al clusterului. Un widget fără indiciu afișează ce spune cel mai apropiat strămoș care are unul.

## În Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Imaginea arată Shift+F11 apăsat pe a doua casetă de bifare: `app.show_focus_tooltip()` face același lucru din cod. Un
widget care desenează mai multe lucruri răspunde după loc, suprascriind `tooltip_at(x, y)`, și spune unde se află
tastatura între ele cu `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Taste într-un indiciu

Un șir simplu este afișat așa cum este, cu tot cu tilde, astfel că o cale nu are nevoie niciodată de escape. Pentru a
evidenția o tastă în culoarea `key` a indiciului, construiți textul cu `with_keys`, care îl face `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Proprietăți

| Pe orice widget | Ce este |
|---|---|
| `tooltip` | Ce afișează mouse-ul nemișcat pe el; `""` pentru nimic. |
| `tooltip_passes` | Dacă, neavând unul propriu, îi lasă pe strămoși să răspundă. `False` pe bara de derulare a unei liste. |
| `tooltip_at(x, y)` | Indiciul dintr-un punct în coordonatele proprii: `tooltip`, dacă nu este suprascrisă. |
| `tooltip_anchor()` | Unde se află tastatura în el, pentru Shift+F11: cursorul de text, altfel colțul. |

| Pe aplicație | Ce este |
|---|---|
| `tooltip_delay` | Milisecundele cât stă indicatorul nemișcat înainte de afișarea casetei. |
| `show_focus_tooltip()` | Afișează acum indiciul tastaturii; `False` acolo unde nu există niciunul. |

Widgetul `Tooltip` însuși are `text` (o linie pe fiecare `\n`) și `anchor`, celula indicatorului. Se așază la o celulă
sub și la dreapta ancorei, sau la stânga ori deasupra ei acolo unde ar depăși marginea, și împarte pe rânduri liniile
mai late decât ecranul. Partea lui `::key` colorează tastele numite în `Markup`.

## Vedeți și

- [`Tooltip` în referința bibliotecii](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), o casetă care pleacă singură
- [Widget](widget.md), unde este declarat `tooltip`
