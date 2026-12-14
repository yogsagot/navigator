<!-- source: 6d035ea79436 -->
# RadioButtons

Seçimlər sütunu, onlardan düz biri götürülür: Turbo Vision-un `TRadioButtons`-u. Onun `value`-su götürülənin
indeksidir. [Cluster](cluster.md)-dir, [CheckBoxes](check-boxes.md) kimi.

![Dialoqda üç radio düyməsi, ikincisi seçilmiş](../../en/widgets/shots/radio-buttons.svg)

## Nişanlamada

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

## Python-da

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

Cavabı indeks kimi və ya onun başlığı kimi oxuyun:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Başlıqlar, hər biri istəyə görə `~A~` hərfi ilə. |
| `value` | `0` | Götürülmüş elementin indeksi. |
| `sel` | `0` | Klaviaturanın olduğu element; burada onu hərəkət etdirmək elementi də götürür. |
| `enable_mask` | `-1` | Götürülə bilən elementlər, hər biri üçün bir bit; təmizlənmiş bit elementi boz edir. |
| `tooltips` | `[]` | Hər elementin ipucu, `items` ilə uyğun sırada. |
| `choice` | | Götürülmüş başlıq, `~` işarəsi olmadan (yalnız oxumaq üçün). |

`height`-in sığdırdığından çox sətir başqa sütunda davam edir.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down, Home, End | Hərəkət etmək və keçilən elementi götürmək |
| Left, Right | Bir neçə sütun olduqda növbəti sütun |
| Space | Elementi götürmək |
| Alt+hərf, hərf | Başlığında həmin hərf işarələnmiş elementi götürmək |

Klik göstəricinin altındakı elementi götürür.

## Həmçinin baxın

- [`RadioButtons` kitabxana arayışında](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
