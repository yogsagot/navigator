<!-- source: ab11515117ab -->
# CheckBoxes

Bir-birindən asılı olmayan, açılıb-bağlanan qutular sütunu: Turbo Vision-un `TCheckBoxes`-i. Onun `value`-su bir
ədəddir, hər bənd üçün bir bit, belə ki, birinci və sonuncusu işarələnmiş üç qutu `0b101` kimi oxunur.
Bu, [Cluster](cluster.md)-dir, eynilə [RadioButtons](radio-buttons.md) kimi.

![Dialoqda üç seçim qutusu: birinci və sonuncu işarələnib, ortadakı qarışıqdır](../../en/widgets/shots/check-boxes.svg)

## Nişanlamada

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

İşarələri Python-dan ədəd kimi verin: `dialog.options.value = 0b101`.

## Python-da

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

Onu bit ilə və ya başlıq ilə geri oxuyun:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` qutunu `[?]` kimi, nə açıq, nə bağlı göstərir: bir-biri ilə uyuşmayan bir neçə şey üzərində bir dialoq. Belə
bit `value`-da sönükdür. Basmaq onu açıq vəziyyətə keçirir; `tristate`-dəki bit yenidən `[?]`-ə qayıda bilər.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Başlıqlar, hər birində istəyə bağlı `~A~` hərfi ilə. |
| `value` | `0` | İşarələnmiş qutular, *i* bəndi üçün *i* biti. |
| `mixed` | `0` | `[?]` kimi göstərilən qutular. |
| `tristate` | `0` | Basmağın yenidən `[?]`-ə qaytara bildiyi qutular. |
| `sel` | `0` | Klaviaturanın üzərində durduğu bənd; onu hərəkət etdirmək heç nəyi işarələmir. |
| `enable_mask` | `-1` | Dəyişdirilə bilən bəndlər, hər biri üçün bir bit; sıfırlanmış bit bəndi boz edir. |
| `tooltips` | `[]` | Hər bəndin ipucu, `items` ilə uyğun sırada. |
| `checked` | | `~` işarələri olmadan işarələnmiş başlıqlar (yalnız oxumaq üçün). |

`height`-in sığışdırdığından artıq sətirlər başqa sütunda davam edir. İşarələr tətbiqin `--marks` seçiminə (`[X]`,
`[■]`...) və ya `look` üslub xassəsinə uyğun gəlir.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down, Home, End | Bəndlər arasında hərəkət edir |
| Left, Right | Bir neçə sütun olduqda növbəti sütuna keçir |
| Space | Bəndi işarələyir və ya işarəni götürür |
| Alt+letter, letter | Başlığında həmin hərf işarələnmiş bəndi işarələyir və ya işarəni götürür |

Klik göstəricinin altındakı bəndi işarələyir.

## Həmçinin baxın

- [`CheckBoxes` kitabxana arayışında](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
