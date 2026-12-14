<!-- source: ca0c83f4b971 -->
# StaticText

Tekstiplokk, mis murdub ridadeks ega võta kunagi klaviatuuri: Turbo Visioni `TStaticText`. Dialoogiakna enda sõnad
käivad sellesse. Pealdis, mis kuulub juhtelemendile ja viib sellele fookuse, on hoopis [Label](label.md).

![Staatiline tekst dialoogiaknas: ridadeks murtud lõik ja keskele joondatud rida](../../en/widgets/shots/static-text.svg)

## Märgistuses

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

`StaticText` on ühe rea kõrgune, kui ei ole teisiti öeldud: andke ridadeks murtud tekstile `height`.

## Pythonis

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

Selle sisu muutmiseks omistage `text`; see joonistatakse uuesti.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `text` | `""` | Tekst. See võib sisaldada reavahetusi ja ühe `~A~`-lõigu, mis joonistatakse kiirklahvi värviga. |
| `align` | `"left"` | `left`, `center` või `right`, iga rea jaoks eraldi. |
| `wrap` | `False` | Murrab vidinast pikema rea järgmisele reale; väljas olles lõigatakse rida ära. |
| `links` | `False` | Kirjutab tekstis oleva `http://` või `https://` aadressi hüperlingina, mida terminal saab avada. |

## Vaata ka

- [`StaticText` teegi teatmikus](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
