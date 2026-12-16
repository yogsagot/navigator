<!-- source: a743ccc0260b -->
# Modal

Ýapylýança ähli girizmäni özünde saklaýan, ýerinde berkidilen, ortada duran, çarçuwaly guty: her [Dialog](dialog.md)-yň
çarçuwasy, sözbaşysy we ýapmak nyşany, düwmelersiz we jogapsyz. Ony bir zat görkezýän we kod tarapyndan aýrylýan
guty üçin ulanyň, mysal üçin «garaşyň» habary üçin; sorag berýän islendik zat üçin `Dialog` ulanyň.

![Bukjany okaýandygyny aýdýan modal guty](../../en/widgets/shots/modal.svg)

## Belgilemede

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

Ölçegi `modal_width` we `modal_height`-e baglanan, guty bolsa ortada durýar: olary beriň, hiç haçan `width` we
`height` bermäň, ýogsa guty görkezilende bütin ekrana uzalýar.

## Python-da

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalda `execute()` ýok: ony programmanyň `overlay()`-i bilen görkeziň we `close()` bilen aýyryň. Ol görünýän wagty
onuň daşyndaky düwmeler we basyşlar hiç zada ýetmeýär, ýapylanda bolsa fokus öňki ýerine gaýdýar.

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `title` | `""` | Ýokarky gyrada ortada, iki tarapynda bir boşluk bilen. |
| `modal_width`, `modal_height` | `50`, `10` | Onuň soraýan ölçegi; ol ortada durýar. |
| `closable` | `True` | `[■]` burçunyň çyzylýandygy we oňa basmagyň gutyny ýapýandygy. |
| `first_focus` | `None` | Klawiaturanyň ilki geçýän dolandyryş elementi ýa-da Tab tertibinde birinjisi. |
| `help_topic` | `""` | Klawiatura şu ýerde wagty F1-iň görkezýän zady. |

Stil häsiýetleri: `border` (adaty baha `double`) we `::title` hem-de `::icon` bölekleri. Modal kölege taşlaýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Alt+harp | Ýazgysynda şol harp `~` bilen bellenen dolandyryş elementini işjeňleşdirýär |

Tab we Esc [Dialog](dialog.md)-a degişli; ýönekeý modal olary öz dolandyryş elementlerine goýýar.

## Şeýle hem serediň

- [`Modal` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
