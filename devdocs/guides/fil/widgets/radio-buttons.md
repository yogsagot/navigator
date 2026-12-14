<!-- source: 6d035ea79436 -->
# RadioButtons

Isang column ng mga pagpipilian na eksaktong isa ang kinukuha: ang `TRadioButtons` ng Turbo Vision. Ang `value` nito
ay ang index ng kinuha. Isang [Cluster](cluster.md), gaya ng [CheckBoxes](check-boxes.md).

![Tatlong radio button sa isang dialog box, kinuha ang ikalawa](../../en/widgets/shots/radio-buttons.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Sa Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Basahin ang sagot bilang index o bilang caption nito:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang mga caption, bawat isa ay may opsyonal na titik na `~A~`. |
| `value` | `0` | Ang index ng item na kinuha. |
| `sel` | `0` | Ang item na kinaroroonan ng keyboard; dito, kinukuha rin ang item kapag inilipat ito. |
| `enable_mask` | `-1` | Ang mga item na makukuha, isang bit bawat isa; nagiging kulay-abo ang item kapag naka-clear ang bit. |
| `tooltips` | `[]` | Ang tooltip ng bawat item, kaagapay ng `items`. |
| `choice` | | Ang kinuhang caption, nang walang markang `~` (read only). |

Ang mga hilerang higit sa kayang hawakan ng `height` ay nagpapatuloy sa isa pang column.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Up, Down, Home, End | Gumalaw, at kunin ang item na nilipatan |
| Left, Right | Ang susunod na column, kapag marami |
| Space | Kunin ang item |
| Alt+titik, titik | Kunin ang item na ang caption ay nagmamarka nito |

Kinukuha ng pag-click ang item sa ilalim ng pointer ng mouse.

## Tingnan din

- [`RadioButtons` sa sanggunian ng library](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
