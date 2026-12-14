<!-- source: a743ccc0260b -->
# Modal

Kiinteä, keskitetty, kehystetty ruutu, joka pitää kaiken syötteen itsellään, kunnes se sulkeutuu: kehys, otsikko ja
sulkemiskuvake, jotka jokaisella [Dialog](dialog.md)-valintaikkunalla on, ilman painikkeita ja vastausta. Käytä sitä
ruudulle, joka näyttää jotakin ja jonka koodi poistaa, kuten "odota hetki" -ruudulle; käytä `Dialog`-luokkaa kaikkeen,
mikä kysyy.

![Modaalinen ruutu, joka kertoo lukevansa hakemistoa](../../en/widgets/shots/modal.svg)

## Merkintäkielellä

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

Koko on sidottu ominaisuuksiin `modal_width` ja `modal_height`, ja ruutu keskitetään: aseta ne, älä koskaan `width`-
ja `height`-ominaisuuksia, tai ruutu venytetään koko näytön kokoiseksi, kun se näytetään.

## Pythonilla

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modaalisella ruudulla ei ole metodia `execute()`: tuo se näkyviin sovelluksen metodilla `overlay()` ja poista se
metodilla `close()`. Sen ulkopuoliset näppäimet ja napsautukset eivät tavoita mitään, kun se on näkyvissä, ja kohdistus
palaa sinne, missä se oli, kun ruutu sulkeutuu.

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

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `title` | `""` | Keskitettynä yläreunaan, välilyönti kummallakin puolella. |
| `modal_width`, `modal_height` | `50`, `10` | Koko, jota se pyytää; se keskitetään. |
| `closable` | `True` | Piirretäänkö `[■]`-kulma ja sulkeeko napsautus siihen ruudun. |
| `first_focus` | `None` | Ohjausobjekti, johon näppäimistö siirtyy ensin, tai ensimmäinen sarkainjärjestyksessä. |
| `help_topic` | `""` | Mitä F1 näyttää, kun näppäimistö on täällä. |

Tyyliominaisuudet: `border` (oletuksena `double`) ja osat `::title` ja `::icon`. Modaalinen ruutu luo varjon.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Alt+kirjain | Aktivoi ohjausobjektin, jonka teksti merkitsee kyseisen kirjaimen `~`-merkillä |

Tab ja Esc kuuluvat [Dialog](dialog.md)-valintaikkunalle; pelkkä modaalinen ruutu jättää ne ohjausobjekteilleen.

## Katso myös

- [`Modal` kirjastoviitteessä](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
