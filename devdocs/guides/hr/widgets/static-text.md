<!-- source: ca0c83f4b971 -->
# StaticText

Blok teksta koji se prelama i nikad ne uzima tipkovnicu: `TStaticText` iz Turbo Visiona. U njega idu riječi samog
dijaloškog okvira. Natpis koji pripada kontroli i daje joj fokus umjesto toga je [Label](label.md).

![Statički tekst u dijaloškom okviru: prelomljeni odlomak i centrirani redak](../../en/widgets/shots/static-text.svg)

## U označavanju

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` je visok jedan redak ako ne kaže drukčije: za prelomljeni tekst zadajte mu `height`.

## U Pythonu

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Ono što piše promijenite dodjelom `text`; ponovno se iscrtava.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `text` | `""` | Tekst. Može sadržavati prijelome redaka i jedan niz `~A~`, iscrtan bojom prečaca. |
| `align` | `"left"` | `left`, `center` ili `right`, za svaki redak zasebno. |
| `wrap` | `False` | Prelama redak dulji od widgeta u sljedeći; isključeno, redak se odsijeca. |
| `links` | `False` | Piše adresu `http://` ili `https://` u tekstu kao hipervezu koju terminal može otvoriti. |

## Vidi također

- [`StaticText` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
