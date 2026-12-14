<!-- source: ced21dbcbf18 -->
# ScrollBar

Josla ar bultiņu katrā galā un slīdni, kas rāda, kur skats atrodas kaut kur garākā par sevi: Turbo Vision
`TScrollBar`. Tā ir peles palīglīdzeklis un nekad nesaņem tastatūru; taustiņi ir skatam blakus tai.
[ListViewer](list-viewer.md) tāda jau ir; šī lapa ir jūsu paša skatam.

![Vertikāla un horizontāla ritjosla dialogā](../../en/widgets/shots/scroll-bar.svg)

## Iezīmēšanā

**Ritjosla izsūta notikumu, nevis pārvietojas pati.** Klikšķis, vilkšana vai ritenītis izraisa `ScrollEvent` ar
pieprasīto vērtību; īpašnieks izlemj un pārvieto joslu (un tās skatu), iestatot `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Piesaistīts `value` (`value: parent.top`) ir ierastā forma: apstrādātājs tā vietā pārvieto to, kam tas piesaistīts.

## Python kodā

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` to pašu prasa no koda: izsūta notikumu un neko nepārvieto.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` vai `horizontal`. |
| `value` | `0` | Kur sākas skats, no 0 līdz `maximum`. |
| `maximum` | `0` | Lielākā `value`. Nulle: nav ko ritināt, pilns celiņš un nav slīdņa. |
| `page` | `1` | Cik tālu pārvieto klikšķis uz celiņa un cik garš tiek zīmēts slīdnis. |
| `step` | `1` | Cik tālu pārvieto klikšķis uz bultiņas. |

| Stila īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `chars` | termināļa | No kurām rakstzīmēm zīmē bultiņas, celiņu un slīdni. |

Tās daļas ir `arrow` un `thumb`, lai stila lapa tās iekrāsotu atšķirīgi no celiņa.

## Notikumi un pele

| Notikums | Nes | Kad |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: kurp lietotājs prasīja doties | Klikšķis, slīdņa vilkšana, ritenītis |

- Nospiešana uz bultiņas pārvieto par `step`, uz celiņa par `page`, un abas atkārtojas, kamēr tās tur virs nospiestās
  daļas.
- Nospiešana uz slīdņa to velk: josla tur peli līdz atlaišanai.
- Ritenītis pārvieto par trim soļiem katrā iedobē.

## Skatīt arī

- [`ScrollBar` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Notikumi, komandas un taustiņi](../05-events-commands-keys.md)
