<!-- source: a743ccc0260b -->
# Modal

Koadro finko, erdiratu eta markoduna, itxi arte sarrera guztia hartzen duena: [Dialog](dialog.md) orok duen markoa, izenburua eta ixteko ikonoa, botoirik eta erantzunik gabe. Erabili zerbait erakutsi eta kodeak kentzen duen koadro baterako, "itxaron, mesedez" bat adibidez; erabili `Dialog` bat zerbait galdetzen duen edozertarako.

![Koadro modal bat, direktorio bat irakurtzen ari dela dioena](../../en/widgets/shots/modal.svg)

## Markaketan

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

Tamaina `modal_width` eta `modal_height` propietateei lotuta dago, eta koadroa erdiratuta dago: ezarri horiek, inoiz ez `width` eta `height`, bestela koadroa pantaila osora luzatzen da erakusten denean.

## Pythonen

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modal batek ez du `execute()` metodorik: jarri aplikazioaren `overlay()` metodoarekin eta kendu `close()` metodoarekin. Haren kanpoko teklak eta klikak ez dira inora iristen hura agerian dagoen bitartean, eta fokua zegoen lekura itzultzen da ixten denean.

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `title` | `""` | Goiko ertzean erdiratua, alde bakoitzean zuriune batekin. |
| `modal_width`, `modal_height` | `50`, `10` | Eskatzen duen tamaina; erdiratuta dago. |
| `closable` | `True` | `[■]` izkina margotzen den eta haren gaineko klik batek koadroa ixten duen ala ez. |
| `first_focus` | `None` | Teklatua lehenik joaten den kontrola, edo tabulazio-ordenako lehena. |
| `help_topic` | `""` | F1-ek zer erakusten duen teklatua hemen dagoen bitartean. |

Estilo-propietateak: `border` (`double` lehenespenez) eta `::title` eta `::icon` zatiak. Modal batek itzala botatzen du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Alt+letra | Etiketak letra hori `~` ikurrarekin markatzen duen kontrola aktibatzen du |

Tab eta Esc [Dialog](dialog.md) batenak dira; modal soil batek bere kontrolei uzten dizkie.

## Ikusi hauek ere

- [`Modal` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
