<!-- source: 78e589ee2582 -->
# ProgressBar

Upau unaojaa kadiri kazi inavyofanyika: `value` kati ya `total`, uliochorwa kwa herufi za kipimo za DOS Navigator, `█` kwa sehemu iliyokamilika na `▒` kwa iliyobaki. Urefu wake ni ule unaosemwa na anayeuweka; asilimia au hesabu iliyo kando yake ni yako kuiandika.

![Kisanduku cha mazungumzo kinachonakili faili, upau wake umejaa sehemu mbili za tano na 40% chini yake](../../en/widgets/shots/progress-bar.svg)

## Katika markup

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

Funga (bind) `value` na `total` kwa chochote kinachohesabu kazi; upau huchorwa upya kila mojawapo inapobadilika.

## Katika Python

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

Kazi inayofanywa kwenye uzi huripoti katika sehemu za kawaida; zinakili katika `value` kwenye kitanzi (kipima muda, au tukio lililotumwa), kamwe si kutoka kwenye uzi wenyewe.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `value` | `0` | Kazi imefika umbali gani. |
| `total` | `0` | Inakwenda umbali gani. `0` au chini ni kazi isiyo na kitu ndani yake, huonyeshwa kama imekamilika. |
| `fraction` | iliyokokotolewa | Kiasi kilichokamilika, kutoka 0 hadi 1. |
| `percent` | iliyokokotolewa | Asilimia kamili, iliyokadiriwa kwenda chini: 100 tu ikiwa imekamilika. |

| Sifa ya mtindo | Chaguomsingi | Ni nini |
|---|---|---|
| `chars` | `dos` | Herufi: `dos` (`█▒`) au `ascii` (`#.`). |
| Sehemu `::done` | mtindo wa wijeti | Sehemu iliyokamilika, ili laha iipake rangi tofauti na iliyobaki. |

Urefu wake kwa chaguomsingi ni safu moja. Bila `tooltip` yake yenyewe, kipanya kikitulia juu yake huonyesha hasa kiasi kilichokamilika, kati ya kiasi gani, na kilichobaki.

## Tazama pia

- [`ProgressBar` katika marejeo ya maktaba](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) kwa kazi ambayo mwisho wake hauwezi kujulikana
- [Kitanzi cha matukio](../02-event-loop.md) kwa kuripoti kutoka kwenye uzi
