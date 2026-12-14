<!-- source: a743ccc0260b -->
# Modal

Fiksuotas, centruotas, įrėmintas langelis, kuris sulaiko visą įvestį, kol užsidaro: rėmelis, pavadinimas ir
uždarymo ženkliukas, kuriuos turi kiekvienas [Dialog](dialog.md), tik be mygtukų ir atsakymo. Naudokite jį
langeliui, kuris kažką rodo ir kurį nuima kodas, pavyzdžiui, „palaukite“; viskam, kas klausia, naudokite `Dialog`.

![Modalinis langelis, pranešantis, kad skaitomas katalogas](../../en/widgets/shots/modal.svg)

## Žymėjime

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

Dydis susietas su `modal_width` ir `modal_height`, o langelis centruojamas: nustatykite šias savybes, niekada ne
`width` ir `height`, kitaip parodytas langelis bus ištemptas per visą ekraną.

## Python kalba

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalinis langelis neturi `execute()`: parodykite jį programos `overlay()` ir nuimkite su `close()`. Kol jis rodomas,
klavišai ir spustelėjimai už jo ribų nieko nepasiekia, o jam užsidarius fokusas grįžta ten, kur buvo.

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `title` | `""` | Centruotas viršutiniame krašte, su tarpu iš abiejų pusių. |
| `modal_width`, `modal_height` | `50`, `10` | Prašomas dydis; langelis centruojamas. |
| `closable` | `True` | Ar piešiamas kampas `[■]` ir ar spustelėjimas ant jo uždaro langelį. |
| `first_focus` | `None` | Valdymo elementas, į kurį pirmiausia patenka klaviatūra, arba pirmasis tabuliavimo tvarka. |
| `help_topic` | `""` | Ką rodo F1, kol klaviatūra yra čia. |

Stiliaus savybės: `border` (pagal numatymą `double`) ir dalys `::title` bei `::icon`. Modalinis langelis meta šešėlį.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Alt+raidė | Aktyvina valdymo elementą, kurio antraštė tą raidę žymi `~` |

Tab ir Esc priklauso [Dialog](dialog.md); plikas modalinis langelis palieka juos savo valdymo elementams.

## Taip pat žr.

- [`Modal` bibliotekos žinyne](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
