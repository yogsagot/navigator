<!-- source: a743ccc0260b -->
# Modal

Fikseeritud, keskele paigutatud raamitud kast, mis hoiab kogu sisendit endas, kuni see sulgub: raam, pealkiri ja
sulgemisikoon, mis on igal [Dialog](dialog.md)-il, ilma nuppude ja vastuseta. Kasutage seda kasti jaoks, mis näitab
midagi ja mille kood maha võtab, näiteks „palun oodake“; kasutage `Dialog`-i kõige jaoks, mis küsib.

![Modaalne kast, mis ütleb, et loeb kataloogi](../../en/widgets/shots/modal.svg)

## Märgistuses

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

Suurus on seotud omadustega `modal_width` ja `modal_height`, ja kast on keskel: määrake need, mitte kunagi `width` ja
`height`, muidu venitatakse kast näitamisel üle kogu ekraani.

## Pythonis

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modaalsel kastil pole meetodit `execute()`: pange see ekraanile rakenduse meetodiga `overlay()` ja võtke maha
meetodiga `close()`. Klahvid ja klõpsud väljaspool seda ei jõua kuhugi, kuni see on ees, ja sulgumisel läheb fookus
tagasi sinna, kus see oli.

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `title` | `""` | Ülemise serva keskel, tühik kummalgi pool. |
| `modal_width`, `modal_height` | `50`, `10` | Suurus, mida see küsib; see paigutatakse keskele. |
| `closable` | `True` | Kas nurk `[■]` joonistatakse ja klõps sellel sulgeb kasti. |
| `first_focus` | `None` | Juhtelement, kuhu klaviatuur läheb esimesena, või esimene tabulatsioonijärjestuses. |
| `help_topic` | `""` | Mida F1 näitab, kui klaviatuur on siin. |

Stiiliomadused: `border` (vaikimisi `double`) ja osad `::title` ja `::icon`. Modaalne kast heidab varju.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Alt+täht | Aktiveerib juhtelemendi, mille pealdis märgib selle tähe märgiga `~` |

Tab ja Esc kuuluvad [Dialog](dialog.md)-ile; paljas modaalne kast jätab need oma juhtelementidele.

## Vaata ka

- [`Modal` teegi teatmikus](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
