<!-- source: a743ccc0260b -->
# Modal

Një kuti e fiksuar, në qendër, me kornizë, që mban gjithë hyrjen derisa të mbyllet: korniza, titulli dhe ikona e mbylljes që ka çdo [Dialog](dialog.md), pa butonat dhe pa përgjigjen. Përdoreni për një kuti që tregon diçka dhe hiqet nga kodi, si një «ju lutem prisni»; përdorni një `Dialog` për çdo gjë që pyet.

![Një kuti modale që thotë se po lexon një dosje](../../en/widgets/shots/modal.svg)

## Në shënjim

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

Madhësia është e lidhur me `modal_width` dhe `modal_height`, dhe kutia vendoset në qendër: caktoni ato, kurrë `width` dhe `height`, përndryshe kutia shtrihet në gjithë ekranin kur tregohet.

## Në Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Një kuti modale nuk ka `execute()`: shfaqeni me `overlay()` të aplikacionit dhe hiqeni me `close()`. Tastet dhe klikimet jashtë saj nuk arrijnë askund ndërsa ajo është e hapur, dhe fokusi kthehet aty ku ishte kur ajo mbyllet.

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `title` | `""` | Në qendër të skajit të sipërm, me një hapësirë nga secila anë. |
| `modal_width`, `modal_height` | `50`, `10` | Madhësia që kërkon; vendoset në qendër. |
| `closable` | `True` | Nëse vizatohet këndi `[■]` dhe një klikim mbi të e mbyll kutinë. |
| `first_focus` | `None` | Kontrolli ku shkon i pari tastiera, ose i pari sipas radhës së Tab-it. |
| `help_topic` | `""` | Çfarë tregon F1 ndërsa tastiera është këtu brenda. |

Vetitë e stilit: `border` (`double` si parazgjedhje) dhe pjesët `::title` dhe `::icon`. Një kuti modale hedh hije.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Alt+shkronja | Aktivizon kontrollin titulli i të cilit e shënon atë shkronjë me `~` |

Tab dhe Esc u përkasin një [Dialog](dialog.md)-u; një kuti modale e thjeshtë ua lë ato kontrolleve të saj.

## Shihni edhe

- [`Modal` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
