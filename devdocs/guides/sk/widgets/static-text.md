<!-- source: ca0c83f4b971 -->
# StaticText

Blok textu, ktorý sa zalamuje a nikdy neprevezme klávesnicu: `TStaticText` z Turbo Vision. Vlastné slová
dialógového okna patria doň. Popis, ktorý patrí k ovládaciemu prvku a dáva mu fokus, je naopak [Label](label.md).

![Statický text v dialógovom okne: zalomený odsek a vycentrovaný riadok](../../en/widgets/shots/static-text.svg)

## V značkovaní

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

`StaticText` je vysoký jeden riadok, ak neuvádza inak: zalomenému textu dajte `height`.

## V Pythone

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

To, čo hovorí, zmeníte priradením `text`; prekreslí sa.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `text` | `""` | Text. Môže obsahovať nové riadky a jeden úsek `~A~` vykreslený farbou klávesovej skratky. |
| `align` | `"left"` | `left`, `center` alebo `right`, pre každý riadok zvlášť. |
| `wrap` | `False` | Riadok dlhší ako widget zalomí na ďalší; ak je vypnuté, riadok sa oreže. |
| `links` | `False` | Adresu `http://` alebo `https://` v texte zapíše ako hypertextový odkaz, ktorý terminál vie otvoriť. |

## Pozri tiež

- [`StaticText` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
