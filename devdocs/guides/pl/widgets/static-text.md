<!-- source: ca0c83f4b971 -->
# StaticText

Blok tekstu, który się zawija i nigdy nie przejmuje klawiatury: `TStaticText` z Turbo Vision. Trafiają do niego
własne słowa okna dialogowego. Podpis, który należy do kontrolki i przenosi na nią fokus, to zamiast tego
[Label](label.md).

![Tekst statyczny w oknie dialogowym: zawinięty akapit i wyśrodkowany wiersz](../../en/widgets/shots/static-text.svg)

## W znacznikach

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

`StaticText` ma jeden wiersz wysokości, chyba że powie inaczej: dla zawijanego tekstu należy podać mu `height`.

## W Pythonie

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

To, co mówi, zmienia się przypisaniem `text`; przerysowuje się.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `text` | `""` | Tekst. Może zawierać znaki nowego wiersza i jeden fragment `~A~`, rysowany kolorem skrótu. |
| `align` | `"left"` | `left`, `center` lub `right`, dla każdego wiersza osobno. |
| `wrap` | `False` | Przenosi wiersz dłuższy niż widżet do następnego; wyłączone obcina wiersz. |
| `links` | `False` | Zapisuje adres `http://` lub `https://` w tekście jako hiperłącze, które terminal może otworzyć. |

## Zobacz też

- [`StaticText` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
