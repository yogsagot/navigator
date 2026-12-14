<!-- source: 42c4982f6bf9 -->
# Field

Maelezo na mstari ambao maelezo hayo huutaja, kando kwa kando, pamoja na kitufe cha hiari cha `▐↓▌` kinachokunjua mistari iliyoandikwa awali: [Label](label.md), [InputLine](input-line.md) na kitufe cha [History](history-list.md) katika safu moja. Ndiyo njia ambayo visanduku vingi vya mazungumzo huomba mstari mmoja wa maandishi.

![Sehemu mbili katika kisanduku cha mazungumzo, ya kwanza ikiwa na kitufe cha historia](../../en/widgets/shots/field.svg)

## Katika markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Sehemu ina urefu wa safu moja; usiandike `height: 1`. Mistari iliyoandikwa katika sehemu zenye `history_id` moja hutolewa na zote; *Sawa* huhifadhi mstari, *Ghairi* haihifadhi.

## Katika Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` hufikia mstari ulio ndani (`field.entry.value`) pande zote mbili; isome kutoka `accept()`.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `value` | `""` | Maandishi yaliyo katika mstari (jina mbadala la `entry.value`). |
| `label_text` | `""` | Maelezo, yenye mfuatano mmoja wa `~A~`. |
| `label_width` | `12` | Safuwima ambazo maelezo huchukua kabla mstari haujaanza. |
| `history_id` | `""` | Historia ambamo mstari hukumbuka; kuitaja moja huonyesha kitufe cha `▐↓▌`, kinachochukua safuwima tatu. |
| `choices` | `[]` | Orodha isiyobadilika ambayo kitufe hukunjua badala ya historia. |
| `key` | `""` | Kile ambacho sehemu huhariri, kwa jina, kwa ukurasa unaojaza na kukusanya sehemu zake. |

Sehemu zake za ndani zina vitambulisho: `caption` (`Label`), `entry` (`InputLine`) na `history` (kitufe).

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Alt+herufi | Huweka kibodi katika mstari, herufi ikiwa ile ambayo maelezo huiwekea alama |
| Down | Hukunjua historia au machaguo |

Kila kitufe kingine ni cha [InputLine](input-line.md).

## Tazama pia

- [`Field` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
