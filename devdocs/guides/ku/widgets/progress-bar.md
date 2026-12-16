<!-- source: 78e589ee2582 -->
# ProgressBar

Barikek ku her ku kar tê kirin tije dibe: `value` ji `total`-ê, bi tîpên pîvanê yên DOS Navigator tê xêz kirin, `█`
ji bo beşa qedandî û `▒` ji bo yê mayî. Ew bi qasî ku kî wê datîne dibêje dirêj e; rêjeya sedî an hejmarek li kêleka
wê ji te re ye ku binivîsî.

![Diyalogek ku pelan kopî dike, barika wê du ji pêncan tije û 40% li bin wê](../../en/widgets/shots/progress-bar.svg)

## Di nîşankirinê de

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` û `total`-ê bi tiştê ku kar dijmêre ve girê bide; dema yek ji wan diguhere barik dîsa tê xêz kirin.

## Di Python-ê de

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Karê ku li ser thread-ekê tê kirin di qadên sade de radigihîne; wan li ser xelekê (bi timer-ekê, an bi bûyereke
şandî) kopî `value`-ê bike, qet ji thread-ê bi xwe ne.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `value` | `0` | Kar heta ku derê gihîştiye. |
| `total` | `0` | Ew heta ku derê diçe. `0` an kêmtir karekî bê naverok e, wek qedandî tê nîşandan. |
| `fraction` | hesabkirî | Çiqas qediyaye, ji 0 heta 1. |
| `percent` | hesabkirî | Sedîyeke tam, ber bi jêr ve girover kirî: 100 tenê dema qediya. |

| Taybetmendiya şêwazê | Pêşdanasîn | Çi ye |
|---|---|---|
| `chars` | `dos` | Tîp: `dos` (`█▒`) an `ascii` (`#.`). |
| beşa `::done` | şêwaza widgetê | Beşa qedandî, da ku pelê şêwazan wê ji yê mayî cuda reng bike. |

Bilindahiya wê bi awayê standard yek rêz e. Heke `tooltip`-a wê ya xwe tune be, dema mişk li ser wê disekine bi
tevahî nîşan dide çiqas qediyaye, ji çiqasî, û çi maye.

## Binêre jî

- [`ProgressBar` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) ji bo karê ku dawiya wê nayê zanîn
- [Xeleka bûyeran](../02-event-loop.md) ji bo ragihandina ji thread-ekê
