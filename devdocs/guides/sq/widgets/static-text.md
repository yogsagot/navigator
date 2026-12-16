<!-- source: ca0c83f4b971 -->
# StaticText

Një bllok teksti që mbështillet dhe kurrë nuk merr tastierën: `TStaticText` i Turbo Vision. Fjalët e vetë kutisë së
dialogut vendosen në një të tillë. Një titull që i përket një kontrolli dhe i jep atij fokusin është në vend të kësaj
një [Label](label.md).

![Tekst statik në një kuti dialogu: një paragraf i mbështjellë dhe një rresht në qendër](../../en/widgets/shots/static-text.svg)

## Në shënjim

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

`StaticText` është një rresht i lartë, përveç nëse thotë ndryshe: jepini një `height` për tekst të mbështjellë.

## Në Python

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

Ndryshoni atë që thotë duke i caktuar `text`; ai rivizatohet.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `text` | `""` | Teksti. Mund të mbartë rreshta të rinj dhe një pjesë `~A~`, të vizatuar me ngjyrën e shkurtores. |
| `align` | `"left"` | `left`, `center` ose `right`, për secilin rresht veçmas. |
| `wrap` | `False` | Ndan një rresht më të gjatë se widget-i në rreshtin pasardhës; kur është fikur, rreshti pritet. |
| `links` | `False` | Shkruan një adresë `http://` ose `https://` në tekst si një lidhje që terminali mund ta hapë. |

## Shihni edhe

- [`StaticText` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
