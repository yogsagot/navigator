<!-- source: ca0c83f4b971 -->
# StaticText

Setirden setire geçirilýän we hiç haçan klawiaturany almaýan tekst bölegi: Turbo Vision-yň `TStaticText`-i. Dialog penjiresiniň öz sözleri şoňa ýazylýar. Dolandyryş elementine degişli bolan we ony fokuslaýan ýazgy bolsa onuň ýerine [Label](label.md)-dyr.

![Dialog penjiresindäki statik tekst: setirden setire geçirilen abzas we ortada duran setir](../../en/widgets/shots/static-text.svg)

## Belgilemede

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

`StaticText` başgaça aýdylmasa bir setir beýiklikde: setirden setire geçirilýän tekst üçin oňa `height` beriň.

## Python-da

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

Onuň aýdýanyny `text`-e baha bermek bilen üýtgediň; ol täzeden çyzylýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `text` | `""` | Tekst. Onda täze setir nyşanlary we gysga ýol reňkinde çyzylýan bir `~A~` bölegi bolup biler. |
| `align` | `"left"` | `left`, `center` ýa-da `right`, her setir üçin aýratyn. |
| `wrap` | `False` | Widjetden uzyn setiri indikisine geçirýär; öçük bolsa, setir kesilýär. |
| `links` | `False` | Tekstdäki `http://` ýa-da `https://` salgysyny terminalyň açyp biljek giperbaglanyşygy hökmünde ýazýar. |

## Şeýle hem serediň

- [`StaticText` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
