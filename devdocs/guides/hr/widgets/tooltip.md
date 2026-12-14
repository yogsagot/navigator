<!-- source: 9c2100ae9b4a -->
# Tooltip

Okvir u kojem se prikazuje `tooltip` widgeta: navkit ga postavlja pokraj pokazivača miša kad miš miruje na widgetu koji
ga ima, a uklanja ga pri sljedećem unosu. Shift+F11 prikazuje savjet (tooltip) mjesta na kojem je tipkovnica, za
terminal koji ne javlja miran pokazivač miša i za onoga tko ne poseže za mišem. Vi dajete tekst; aplikacija izrađuje
okvir.

![Dijaloški okvir s fokusom na drugom potvrdnom okviru i njegovim savjetom prikazanim ispod](../../en/widgets/shots/tooltip.svg)

## U označavanju

`tooltip` je svojstvo svakog widgeta, pa je to jedan redak gdje god je widget deklariran:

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

Grupa (cluster) prima po jedan savjet za svaku stavku (`tooltips`); stavka bez njega prikazuje vlastiti `tooltip`
grupe. Widget bez savjeta prikazuje ono što kaže najbliži predak koji ga ima.

## U Pythonu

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

Slika prikazuje Shift+F11 pritisnut na drugom potvrdnom okviru: `app.show_focus_tooltip()` čini isto iz koda.
Widget koji iscrtava nekoliko stvari odgovara prema mjestu, nadjačavajući `tooltip_at(x, y)`, a s
`tooltip_anchor()` kaže gdje je među njima tipkovnica:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tipke u savjetu

Običan niz prikazuje se kakav jest, s tildama i svime, pa putanju nikad ne treba posebno označavati. Da biste tipku
istaknuli bojom `key` savjeta, izgradite tekst s `with_keys`, koji od njega čini `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Svojstva

| Na bilo kojem widgetu | Što je |
|---|---|
| `tooltip` | Što prikazuje miš koji miruje na njemu; `""` za ništa. |
| `tooltip_passes` | Pušta li, bez vlastitog savjeta, da odgovore njegovi preci. `False` na traci za pomicanje popisa. |
| `tooltip_at(x, y)` | Savjet na točki u njegovim vlastitim koordinatama: `tooltip`, osim ako je nadjačano. |
| `tooltip_anchor()` | Gdje je u njemu tipkovnica, za Shift+F11: pokazivač teksta, inače kut. |

| Na aplikaciji | Što je |
|---|---|
| `tooltip_delay` | Milisekunde koliko pokazivač miša miruje prije nego što se okvir prikaže. |
| `show_focus_tooltip()` | Odmah prikazuje savjet mjesta na kojem je tipkovnica; `False` ako ga nema. |

Sam widget `Tooltip` ima `text` (redak po `\n`) i `anchor`, ćeliju pokazivača miša. Postavlja se ćeliju ispod i
desno od sidra, ili lijevo ili iznad njega ondje gdje bi prešao rub, a retke šire od zaslona prelama. Njegov dio
`::key` boji tipke navedene u `Markup`.

## Vidi također

- [`Tooltip` u referentnom priručniku knjižnice](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), okvir koji odlazi sam
- [Widget](widget.md), gdje je `tooltip` deklariran
