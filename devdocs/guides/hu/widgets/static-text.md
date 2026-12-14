<!-- source: ca0c83f4b971 -->
# StaticText

Egy tördelődő szövegblokk, amely soha nem kapja meg a billentyűzetet: a Turbo Vision `TStaticText` osztálya. Egy
párbeszédablak saját szavai ebbe kerülnek. Egy vezérlőelemhez tartozó, azt fókuszba hozó felirat ehelyett
[Label](label.md).

![Statikus szöveg egy párbeszédablakban: egy tördelt bekezdés és egy középre igazított sor](../../en/widgets/shots/static-text.svg)

## A jelölőnyelvben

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

A `StaticText` egy sor magas, hacsak mást nem mond: tördelt szöveghez adjon neki `height` értéket.

## Pythonban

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

A szövegét a `text` értékadásával változtassa meg; újrarajzolódik.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `text` | `""` | A szöveg. Tartalmazhat sortöréseket és egy `~A~` szakaszt, amely a gyorsbillentyű színével rajzolódik. |
| `align` | `"left"` | `left`, `center` vagy `right`, minden sorra külön. |
| `wrap` | `False` | A widgetnél hosszabb sort a következőre töri; kikapcsolva a sor levágódik. |
| `links` | `False` | A szövegben lévő `http://` vagy `https://` címet olyan hiperhivatkozásként írja ki, amelyet a terminál megnyithat. |

## Lásd még

- [`StaticText` a könyvtári referenciában](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
