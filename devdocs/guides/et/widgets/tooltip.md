<!-- source: 9c2100ae9b4a -->
# Tooltip

Kast, milles vidina `tooltip` näidatakse: navkit paneb selle hiirekursori kõrvale üles, kui hiir on peatunud vidinal,
millel see on, ja võtab selle ära järgmise sisendi peale. Shift+F11 näitab selle koha vihjet (tooltip), kus on
klaviatuur — terminali jaoks, mis peatunud hiirekursorist ei teata, ja sellele, kes hiire järele ei haara. Teie annate
teksti; rakendus teeb kasti.

![Dialoogiaken, mille teisel märkeruudul on fookus ja selle all on näha selle vihje](../../en/widgets/shots/tooltip.svg)

## Märgistuses

`tooltip` on iga vidina omadus, seega on see üks rida kõikjal, kus vidin on kirjeldatud:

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

Klaster võtab iga elemendi kohta ühe vihje (`tooltips`); vihjeta element näitab klastri enda `tooltip`-i. Vihjeta
vidin näitab seda, mida ütleb lähim esivanem, millel vihje on.

## Pythonis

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

Pildil on teisel märkeruudul vajutatud Shift+F11: `app.show_focus_tooltip()` teeb koodist sama. Vidin, mis joonistab
mitut asja, vastab koha järgi, kirjutades üle meetodi `tooltip_at(x, y)`, ja ütleb meetodiga `tooltip_anchor()`, kus
nende seas on klaviatuur:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Klahvid vihjes

Tavaline sõne näidatakse sellisena, nagu see on, koos tildedega, nii et teed ei vaja kunagi paojärjestusi. Klahvi
eristamiseks vihje `key`-värviga koostage tekst funktsiooniga `with_keys`, mis teeb sellest `Markup`-i:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Omadused

| Igal vidinal | Mis see on |
|---|---|
| `tooltip` | Mida näitab hiire peatumine selle kohal; `""` tähendab, et vihjet pole. |
| `tooltip_passes` | Kas see laseb oma vihje puudumisel vastata esivanematel. Loendi kerimisribal `False`. |
| `tooltip_at(x, y)` | Vihje punktis selle enda koordinaatides: `tooltip`, kui pole üle kirjutatud. |
| `tooltip_anchor()` | Kus selles on klaviatuur, Shift+F11 jaoks: tekstikursor, muidu nurk. |

| Rakendusel | Mis see on |
|---|---|
| `tooltip_delay` | Millisekundid, mis hiirekursor peab peatuma, enne kui kast ilmub. |
| `show_focus_tooltip()` | Näitab klaviatuuri asukoha vihjet kohe; `False`, kui seda pole. |

Vidinal `Tooltip` endal on `text` (iga rida eraldatud märgiga `\n`) ja `anchor`, hiirekursori lahter. See asetab end
ankrust ühe lahtri võrra alla ja paremale või sellest vasakule või selle kohale, kui see muidu ületaks serva, ning
murrab ekraanist laiemad read. Selle osa `::key` värvib `Markup`-is nimetatud klahve.

## Vaata ka

- [`Tooltip` teegi teatmikus](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kast, mis kaob ise
- [Widget](widget.md), kus `tooltip` on kirjeldatud
