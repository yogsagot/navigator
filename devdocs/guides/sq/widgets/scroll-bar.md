<!-- source: ced21dbcbf18 -->
# ScrollBar

Një shirit me një shigjetë në secilin skaj dhe një rrëshqitës që tregon ku ndodhet një pamje brenda diçkaje më të
gjatë se vetja: `TScrollBar` i Turbo Vision. Është një mjet për miun dhe nuk merr kurrë tastierën; tastet i ka pamja
pranë tij. Një [ListViewer](list-viewer.md) ka tashmë një të tillë; kjo faqe është për një pamje tuajën.

![Një shirit lëvizjeje vertikal dhe një horizontal në një kuti dialogu](../../en/widgets/shots/scroll-bar.svg)

## Në shënjim

**Një shirit lëvizjeje lëshon ngjarje në vend që të lëvizë vetë.** Një klikim, një tërheqje ose rrota e miut ngre
një `ScrollEvent` që mbart vlerën e kërkuar; pronari vendos, dhe e lëviz shiritin (dhe pamjen e tij) duke caktuar
`value`:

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

Një `value` i lidhur (`value: parent.top`) është forma e zakonshme: trajtuesi lëviz atë me të cilën është i lidhur.

## Në Python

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

`await bar.scroll_to(value)` kërkon të njëjtën gjë nga kodi: lëshon ngjarjen dhe nuk lëviz asgjë.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ose `horizontal`. |
| `value` | `0` | Ku fillon pamja, nga 0 deri në `maximum`. |
| `maximum` | `0` | `value` më i madh. Zero: asgjë për të lëvizur, shinë e plotë dhe pa rrëshqitës. |
| `page` | `1` | Sa larg lëviz një klikim mbi shinë, dhe sa i gjatë vizatohet rrëshqitësi. |
| `step` | `1` | Sa larg lëviz një klikim mbi një shigjetë. |

| Vetia e stilit | Parazgjedhja | Çfarë është |
|---|---|---|
| `chars` | ato të terminalit | Nga cilat shenja vizatohen shigjetat, shina dhe rrëshqitësi. |

Pjesët e tij janë `arrow` dhe `thumb`, që një fletë stili t'i ngjyrosë ndryshe nga shina.

## Ngjarjet dhe miu

| Ngjarja | Çfarë mbart | Kur |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ku kërkoi të shkonte përdoruesi | Një klikim, një tërheqje e rrëshqitësit, rrota e miut |

- Një shtypje mbi një shigjetë lëviz me `step`, mbi shinë me `page`, dhe të dyja përsëriten sa kohë mbahet shtypur mbi
  pjesën e shtypur.
- Një shtypje mbi rrëshqitësin e tërheq atë: shiriti e merr miun deri sa të lëshohet butoni.
- Rrota e miut lëviz tre hapa për çdo dhëmb.

## Shihni edhe

- [`ScrollBar` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Ngjarjet, komandat dhe tastet](../05-events-commands-keys.md)
