<!-- source: ced21dbcbf18 -->
# ScrollBar

Upau wenye mshale kila mwisho na kitelezi kinachoonyesha mahali mwonekano ulipo ndani ya kitu kirefu kuliko wenyewe: `TScrollBar` ya Turbo Vision. Ni kitu cha kutumiwa kwa kipanya na kamwe haichukui kibodi; mwonekano ulio kando yake ndio wenye vitufe. [ListViewer](list-viewer.md) tayari ina mmoja; ukurasa huu ni kwa mwonekano wako mwenyewe.

![Upau wa kusogeza wima na mlalo katika kisanduku cha mazungumzo](../../en/widgets/shots/scroll-bar.svg)

## Katika markup

**Upau wa kusogeza hutoa tukio badala ya kujisogeza wenyewe.** Mbofyo, kuburuta au gurudumu huibua `ScrollEvent` inayobeba thamani iliyoombwa; mmiliki huamua, na husogeza upau (na mwonekano wake) kwa kuweka `value`:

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

`value` iliyofungwa (`value: parent.top`) ndiyo umbo la kawaida: kishughulikiaji husogeza kile ambacho imefungwa kwake badala yake.

## Katika Python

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

`await bar.scroll_to(value)` huomba vilevile kutoka kwa msimbo: hutoa tukio, na haisogezi chochote.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` au `horizontal`. |
| `value` | `0` | Mahali mwonekano unapoanzia, kutoka 0 hadi `maximum`. |
| `maximum` | `0` | `value` kubwa zaidi. Sifuri: hakuna cha kusogeza, njia nzima na hakuna kitelezi. |
| `page` | `1` | Umbali ambao mbofyo kwenye njia husogeza, na urefu ambao kitelezi huchorwa. |
| `step` | `1` | Umbali ambao mbofyo kwenye mshale husogeza. |

| Sifa ya mtindo | Chaguomsingi | Ni nini |
|---|---|---|
| `chars` | za terminal | Herufi ambazo mishale, njia na kitelezi huchorwa kutoka kwazo. |

Sehemu zake ni `arrow` na `thumb`, ili laha ya mitindo iweze kuzipaka rangi tofauti na njia.

## Matukio na kipanya

| Tukio | Hubeba | Lini |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: mahali mtumiaji alipoomba kwenda | Mbofyo, kuburuta kitelezi, gurudumu |

- Kubonyeza mshale husogeza kwa `step`, kwenye njia kwa `page`, na vyote hurudiwa wakati vinashikiliwa juu ya sehemu iliyobonyezwa.
- Kubonyeza kitelezi hukiburuta: upau huchukua kipanya hadi kiachiliwe.
- Gurudumu husogeza hatua tatu kwa kila mzunguko.

## Tazama pia

- [`ScrollBar` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Matukio, amri na vitufe](../05-events-commands-keys.md)
