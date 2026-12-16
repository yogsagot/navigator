<!-- source: ab11515117ab -->
# CheckBoxes

Elkarrengandik independenteak diren aktibatu/desaktibatu laukien zutabe bat: Turbo Vision-en `TCheckBoxes`. Haren `value` zenbaki bakarra da, bit bat elementu bakoitzeko; beraz, lehena eta azkena markatuta dituzten hiru laukik `0b101` ematen dute. [Cluster](cluster.md) bat da, [RadioButtons](radio-buttons.md) diren bezala.

![Hiru kontrol-lauki elkarrizketa-koadro batean: lehena eta azkena markatuta, erdikoa nahasia](../../en/widgets/shots/check-boxes.svg)

## Markaketan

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

Eman markei hasierako balioa Pythonetik, zenbaki gisa: `dialog.options.value = 0b101`.

## Pythonen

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

Irakurri berriro bitez bit edo etiketaz etiketa:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` propietateak laukia `[?]` gisa erakusten du, ez aktibatuta ez desaktibatuta: elkarrekin bat ez datozen hainbat gauzaren gaineko elkarrizketa-koadro bakarra. Bit hori desaktibatuta dago `value` balioan. Sakatze batek aktibatu egiten du; `tristate` balioko bit bat berriro `[?]` egoerara itzul daiteke.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Etiketak, bakoitza aukerako `~A~` letra batekin. |
| `value` | `0` | Markatutako laukiak, *i* bita *i* elementuarentzat. |
| `mixed` | `0` | `[?]` gisa erakusten diren laukiak. |
| `tristate` | `0` | Sakatze batek `[?]` egoerara itzul ditzakeen laukiak. |
| `sel` | `0` | Teklatua zein elementutan dagoen; hura mugitzeak ez du ezer markatzen. |
| `enable_mask` | `-1` | Alda daitezkeen elementuak, bit bat bakoitzeko; garbitutako bit batek elementua desgaitzen du (grisez). |
| `tooltips` | `[]` | Elementu bakoitzaren aholkua, `items` zerrendarekin bat. |
| `checked` | | Markatutako etiketak, `~` markarik gabe (irakurtzeko soilik). |

`height` propietateak hartzen dituenak baino errenkada gehiago badaude, beste zutabe batean jarraitzen dute. Markek aplikazioaren `--marks` aukerari jarraitzen diote (`[X]`, `[■]`...), edo `look` estilo-propietateari.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down, Home, End | Elementuen artean mugitzen da |
| Left, Right | Hurrengo zutabera, hainbat daudenean |
| Space | Elementua markatzen edo desmarkatzen du |
| Alt+letra, letra | Etiketak letra hori markatzen duen elementua markatzen edo desmarkatzen du |

Klik batek sagu-erakuslearen azpiko elementua markatzen du.

## Ikusi hauek ere

- [`CheckBoxes` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
