<!-- source: ca0c83f4b971 -->
# StaticText

Teksta bloks, kurs puorsavej rindys i nikod napajem tastaturu: Turbo Vision `TStaticText`. Tymā īt paša dialoga vuordi. Paraksts, kurs pīder vadeiklai i nūvierš iz juos fokusu, ir [Label](label.md).

![Statisks teksts dialogā: puorlauzta rindkopa i centrāta rinda](../../en/widgets/shots/static-text.svg)

## Īzeimēšonā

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

`StaticText` ir vīnu rindu augsts, ka jis nasoka cytaiž: puorlauztam tekstam dūdit jam `height`.

## Python kodā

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

Kab maineitu, kū jis soka, pīškierit `text`; jis puorzeimejās.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `text` | `""` | Teksts. Tys var saturēt jaunys rindys zeimis i vīnu `~A~` daļu, zeimātu tausteņa kruosā. |
| `align` | `"left"` | `left`, `center` voi `right`, kotrai rindai atsevišķi. |
| `wrap` | `False` | Puorlauž lūgreika garuoku rindu iz nuokamū; izslāgts, rinda teik apgrīzta. |
| `links` | `False` | Raksta `http://` voi `https://` adresi tekstā kai hipersaiti, kū terminals var attaiseit. |

## Verīs ari

- [`StaticText` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
