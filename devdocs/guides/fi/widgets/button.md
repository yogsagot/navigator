<!-- source: c05477d6bb32 -->
# Button

Painettava ruutu, jossa on keskitetty teksti ja puolikkaista lohkoista piirretty varjo: Turbo Visionin `TButton`
sellaisena kuin DOS Navigator sen piirtää. `►` ja `◄` merkitsevät painikkeen, jonka Enter painaisi. Painettuna se
pyytää komentoaan `command` tai lähettää napsautuksen.

![Valintaikkuna, jossa on Browse-painike kentän vieressä, OK- ja Cancel-painikkeiden yläpuolella](../../en/widgets/shots/button.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Painike on kaksi riviä korkea (sen pinta ja varjo) ja saraketta pintaansa leveämpi. `on_click:` on yhden rivin
käsittelijä; ilman riviä napsautus lapsessa, jolla on `id`, saapuu Python-puoliskoon nimellä `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Pythonilla

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Painike, joka napsautuksen lähettämisen sijaan suorittaa komennon, saa sen argumenttina `command=`:
komentoluokka tai -instanssi, jota pyydetään samoin kuin näppäin tai valikon kohta sitä pyytäisi.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `text` | `""` | Teksti, jossa yksi `~A~`-jakso merkitsee kirjaimen, joka painaa painiketta. |
| `default` | `False` | Painaako Enter tätä painiketta mistä tahansa valintaikkunan kohdasta. Yksi valintaikkunaa kohden. |
| `command` | `None` | Komentoluokka tai -instanssi, jota pyydetään painettaessa; `None` lähettää sen sijaan napsautuksen. |
| `flat` | `False` | Piirretään ilman varjoa, pinta koko suorakulmion kokoisena: pieni yksirivinen painike rivin vieressä. |
| `down` | `False` | Piirretäänkö se painettuna: hiiren tai välilyönnin alla pidettynä. |

## Tapahtumat ja näppäimet

| Tapahtuma | Milloin |
|---|---|
| `ClickEvent` (`on_click`) | Kun sitä painetaan Enterillä, välilyönnillä, sen Alt+kirjaimella tai napsautuksella, eikä sillä ole `command`-komentoa |

| Näppäin | Mitä se tekee |
|---|---|
| Enter, Space | Painaa sitä; välilyönti napsauttaa, kun se päästetään irti |
| Alt+kirjain | Siirtää näppäimistön siihen ja painaa, mistä tahansa valintaikkunan kohdasta |
| Left, Up, Right, Down | Siirtää näppäimistön rivin viereiseen painikkeeseen |

Napsautus tulee, kun hiiren painike vapautetaan sen päällä. Sen työkaluvihje nimeää näppäimet, jotka painavat sitä.

## Katso myös

- [`Button` kirjastoviitteessä](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md), [Tapahtumat, komennot ja näppäimet](../05-events-commands-keys.md)
