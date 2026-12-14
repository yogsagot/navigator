<!-- source: ab11515117ab -->
# CheckBoxes

Safu ya visanduku huru vya kuwasha/kuzima: `TCheckBoxes` ya Turbo Vision. `value` yake ni nambari moja, biti moja kwa kila kipengee, kwa hiyo visanduku vitatu ambavyo cha kwanza na cha mwisho vimeteuliwa husomeka `0b101`. Ni [Cluster](cluster.md), kama [RadioButtons](radio-buttons.md) zilivyo.

![Visanduku vitatu vya kuteua katika kisanduku cha mazungumzo, cha kwanza na cha mwisho vimeteuliwa, cha katikati kimechanganyika](../../en/widgets/shots/check-boxes.svg)

## Katika markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Weka alama za awali kutoka Python, kama nambari: `dialog.options.value = 0b101`.

## Katika Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Isome tena kwa biti au kwa maelezo:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` huonyesha kisanduku kama `[?]`, si kimewashwa wala kimezimwa: kisanduku kimoja cha mazungumzo juu ya vitu kadhaa visivyokubaliana. Biti kama hiyo imezimwa katika `value`. Kubonyeza huiwasha; biti iliyo katika `tristate` inaweza kurudi tena kwenye `[?]`.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | Maelezo, kila moja na herufi ya hiari ya `~A~`. |
| `value` | `0` | Visanduku vilivyoteuliwa, biti *i* kwa kipengee *i*. |
| `mixed` | `0` | Visanduku vinavyoonyeshwa `[?]`. |
| `tristate` | `0` | Visanduku ambavyo kubonyeza kunaweza kuvirudisha kwenye `[?]`. |
| `sel` | `0` | Kipengee ambacho kibodi iko juu yake; kukisogeza hakuteui chochote. |
| `enable_mask` | `-1` | Vipengee vinavyoweza kubadilishwa, biti moja kila kimoja; biti iliyofutwa hufifisha kipengee. |
| `tooltips` | `[]` | Kidokezo cha kila kipengee, sambamba na `items`. |
| `checked` | | Maelezo yaliyoteuliwa bila alama zao za `~` (ya kusoma tu). |

Safu nyingi kuliko zinazotoshea katika `height` huendelea katika safu wima nyingine. Alama hufuata `--marks` ya programu (`[X]`, `[■]`...), au sifa ya mtindo `look`.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down, Home, End | Husogea kati ya vipengee |
| Left, Right | Safu wima inayofuata, zinapokuwa kadhaa |
| Space | Huteua au huondoa uteuzi wa kipengee |
| Alt+herufi, herufi | Huteua au huondoa uteuzi wa kipengee ambacho maelezo yake yanaiwekea alama |

Kubofya huteua kipengee kilicho chini ya kielekezi cha kipanya.

## Tazama pia

- [`CheckBoxes` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
