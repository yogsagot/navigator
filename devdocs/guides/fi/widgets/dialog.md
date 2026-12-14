<!-- source: 1cf80c3f3072 -->
# Dialog

Kehystetty, keskitetty, modaalinen ruutu, jossa on painikerivi ja vastaus: Turbo Visionin `TDialog`. Kaikki muut
tämän esittelyn ohjausobjektit asuvat yleensä sellaisessa. Valintaikkuna on [Modal](modal.md), jossa on painikkeet.

![Valintaikkuna, joka kysyy, poistetaanko tiedosto, painikkeina Yes ja No](../../en/widgets/shots/dialog.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Pythonilla

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Suorittaminen ja vastauksen lukeminen

`execute(app)` näyttää valintaikkunan ja vastaa, kun se sulkeutuu. Käsittelijä ei koskaan odota sitä (await): se
käynnistää tehtävän, joka odottaa, tai ruutusilmukka lukkiutuu.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Vastaus riippuu painikerivistä; OK vastaa sen, minkä `accept()` palauttaa:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `title` | `""` | Yläreunan teksti. |
| `buttons` | `"ok-cancel"` | Rivi: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` tai `none`. |
| `prompt` | `""` | Tekstirivi painikkeiden yläpuolella. |
| `modal_width`, `modal_height` | `50`, `10` | Koko, jota se pyytää; se keskitetään. |
| `first_focus` | `None` | Ohjausobjekti, johon näppäimistö siirtyy ensin. |
| `help_topic` | `""` | Mitä F1 näyttää, kun näppäimistö on täällä. |
| `closable` | `True` | Piirretäänkö `[■]`-kulma ja sulkeeko se ikkunan. |
| `close_on_outside_click` | `False` | Peruuttaako napsautus ikkunan ulkopuolella sen, kuten Esc. |
| `buttons_row` | sen oma | Valintaikkunan omat painikkeet, viimeisinä sarkainjärjestyksessä; luettele omasi, kun `buttons: "none"`. |

| Vastaus | Rivi |
|---|---|
| `accept()` / `None` | OK / Cancel tai Esc |
| `True` / `False` / `None` | Yes / No / Cancel tai Esc |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Tab, Shift+Tab | Seuraava tai edellinen ohjausobjekti; valintaikkunan painikkeet tulevat viimeisinä |
| Alt+kirjain | Ohjausobjekti, jonka tekstissä tämä kirjain on merkitty `~`-merkillä |
| Enter | Oletuspainike (OK, Yes) |
| Esc | Peruuta: valintaikkuna vastaa `None` |

## Katso myös

- [`Dialog` kirjastoviitteessä](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
