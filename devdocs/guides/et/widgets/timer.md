<!-- source: 2693d2f09389 -->
# Timer

Nähtamatu vidin, mis tekitab iga `interval` millisekundi järel sündmuse `TimerEvent`, et see, milles taimer asub,
saaks seda käsitleda kui `on_timer`. See ei joonista midagi ega võta ruumi: pange see puusse ja see tiksub, kuni on
paigaldatud.

![Dialoogiaken, mis ütleb, et sulgub 10 sekundi pärast; selle teksti hoiab ajakohasena taimer](../../en/widgets/shots/timer.svg)

## Märgistuses

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Taimer muudab omadust ja sellega seotud tekst järgib. Märgistuse rida `on_timer:` on lause, mis käivitatakse igal
tiksul; et nimetada selle asemel meetod, andke taimerile `id` ja kirjutage käsitsi kirjutatud poolde `on_<id>_timer`.

## Pythonis

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` liigub taimerist väljapoole nagu iga saadetud sündmus, nii et selle saab lähim vidin, millel on
`on_timer`; tagastage `True`, et öelda, et see on käsitletud. Tiks toimetatakse kohale sündmustejärjekorra kaudu, nii et
käsitleja töötab partiis nagu klahvivajutuse oma, ja see, mida ta muudab, joonistatakse järgmises kaadris.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `interval` | `1000` | Millisekundid sündmuste vahel. `0` või vähem peatab selle; muutmine alustab loendamist uuesti. |

| Sündmus | Käsitleja | Kannab |
|---|---|---|
| `TimerEvent` | `on_timer` | Mitte midagi. |

See loendab ainult paigaldatuna: alates sellest, kui see elavasse puusse liitub, või enne paigaldatud puu puhul
alates rakenduse käivitumisest, kuni selle eemaldamiseni. Tagasi panemine alustab uut loendamist. Selle kell on
rakenduse `call_every`; kasutage seda otse korduse jaoks, mis vidinat ei vaja.

## Vaata ka

- [`Timer` teegi teatmikus](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), mis pöörleb sama kella järgi
- [Sündmused, käsud ja klahvid](../05-events-commands-keys.md) selle kohta, kuidas saadetud sündmus liigub
