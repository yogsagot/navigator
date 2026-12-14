<!-- source: ca0c83f4b971 -->
# StaticText

Un bloc de text care se împarte pe rânduri și nu primește niciodată tastatura: `TStaticText` din Turbo Vision.
Cuvintele proprii ale unei casete de dialog stau într-unul. Un titlu care aparține unui control și îi dă focusul este
în schimb o [Label](label.md).

![Text static într-o casetă de dialog: un paragraf împărțit pe rânduri și o linie centrată](../../en/widgets/shots/static-text.svg)

## În marcaj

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

`StaticText` are înălțimea de un rând dacă nu spune altfel: dați-i un `height` pentru text împărțit pe rânduri.

## În Python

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

Schimbați ce spune atribuind `text`; se redesenează.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `text` | `""` | Textul. Poate conține salturi de rând și o secvență `~A~`, desenată în culoarea scurtăturii. |
| `align` | `"left"` | `left`, `center` sau `right`, pentru fiecare linie separat. |
| `wrap` | `False` | Mută pe rândul următor partea unei linii mai lungi decât widgetul; dezactivată, linia este tăiată. |
| `links` | `False` | Scrie o adresă `http://` sau `https://` din text ca hiperlegătură pe care terminalul o poate deschide. |

## Vedeți și

- [`StaticText` în referința bibliotecii](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
