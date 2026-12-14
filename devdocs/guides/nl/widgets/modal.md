<!-- source: a743ccc0260b -->
# Modal

Een vast, gecentreerd, omkaderd venster dat alle invoer vasthoudt totdat het sluit: het kader, de titel en het
sluitpictogram die elke [Dialog](dialog.md) heeft, zonder de knoppen en het antwoord. Gebruik het voor een venster
dat iets toont en door code wordt weggehaald, zoals een "even geduld"; gebruik een `Dialog` voor alles wat iets
vraagt.

![Een modaal venster dat zegt dat het een map leest](../../en/widgets/shots/modal.svg)

## In opmaak

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

De grootte is gebonden aan `modal_width` en `modal_height`, en het venster wordt gecentreerd: stel die in, nooit
`width` en `height`, anders wordt het venster bij het tonen over het hele scherm uitgerekt.

## In Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Een modaal venster heeft geen `execute()`: zet het op het scherm met `overlay()` van de applicatie en haal het weg met
`close()`. Toetsen en klikken erbuiten bereiken niets zolang het er staat, en de focus gaat terug naar waar die was
wanneer het sluit.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `title` | `""` | Gecentreerd op de bovenrand, met een spatie aan weerszijden. |
| `modal_width`, `modal_height` | `50`, `10` | De grootte die het vraagt; het wordt gecentreerd. |
| `closable` | `True` | Of de hoek `[■]` getekend wordt en een klik erop het venster sluit. |
| `first_focus` | `None` | Het besturingselement waar het toetsenbord eerst heen gaat, of het eerste in de tabvolgorde. |
| `help_topic` | `""` | Wat F1 toont zolang het toetsenbord hierin is. |

Stijleigenschappen: `border` (standaard `double`) en de delen `::title` en `::icon`. Een modaal venster werpt een
schaduw.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Alt+letter | Activeert het besturingselement waarvan het opschrift die letter met `~` markeert |

Tab en Esc zijn die van een [Dialog](dialog.md); een kaal modaal venster laat ze aan zijn besturingselementen over.

## Zie ook

- [`Modal` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
