<!-- source: ca0c83f4b971 -->
# StaticText

Blok textu, který se zalamuje a nikdy nepřebírá klávesnici: `TStaticText` z Turbo Vision. Patří do něj vlastní
slova dialogového okna. Popisek, který patří ovládacímu prvku a předává mu fokus, je místo toho [Label](label.md).

![Statický text v dialogovém okně: zalomený odstavec a vystředěný řádek](../../en/widgets/shots/static-text.svg)

## Ve značkování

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

`StaticText` je vysoký jeden řádek, pokud neřekne jinak: pro zalomený text mu dejte `height`.

## V Pythonu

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

To, co říká, změníte přiřazením do `text`; překreslí se.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `text` | `""` | Text. Může obsahovat konce řádků a jeden úsek `~A~` vykreslený barvou klávesové zkratky. |
| `align` | `"left"` | `left`, `center` nebo `right`, pro každý řádek zvlášť. |
| `wrap` | `False` | Řádek delší než widget zalomí na další; vypnuto, řádek se ořízne. |
| `links` | `False` | Adresu `http://` nebo `https://` v textu zapíše jako hypertextový odkaz, který terminál umí otevřít. |

## Viz také

- [`StaticText` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
