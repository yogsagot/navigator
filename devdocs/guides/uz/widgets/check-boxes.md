<!-- source: ab11515117ab -->
# CheckBoxes

Bir-biriga bogʻliq boʻlmagan yoqish/oʻchirish bayroqchalari ustuni: Turbo Vision dagi `TCheckBoxes`. Uning `value`
qiymati bitta son, har bir band uchun bitta bit, shuning uchun uchta bayroqchadan birinchisi va oxirgisi belgilangan
boʻlsa, qiymat `0b101` boʻladi. Bu [RadioButtons](radio-buttons.md) kabi [Cluster](cluster.md) dir.

![Muloqot oynasidagi uchta bayroqcha: birinchisi va oxirgisi belgilangan, oʻrtadagisi aralash](../../en/widgets/shots/check-boxes.svg)

## Belgilashda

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

Belgilarni Python dan son sifatida bering: `dialog.options.value = 0b101`.

## Python da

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

Uni bit yoki sarlavha boʻyicha qayta oʻqing:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` bayroqchani `[?]` koʻrinishida, na yoqilgan, na oʻchirilgan holda koʻrsatadi: bir-biriga mos kelmaydigan bir
nechta narsa ustidagi bitta muloqot oynasi uchun. Bunday bit `value` da oʻchirilgan boʻladi. Bosish uni yoqilgan
holatga oʻtkazadi; `tristate` dagi bit yana `[?]` ga qaytishi mumkin.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Sarlavhalar, har birida ixtiyoriy `~A~` harfi bilan. |
| `value` | `0` | Belgilangan bayroqchalar, *i* bandi uchun *i* biti. |
| `mixed` | `0` | `[?]` koʻrinishida koʻrsatiladigan bayroqchalar. |
| `tristate` | `0` | Bosish yana `[?]` ga qaytarishi mumkin boʻlgan bayroqchalar. |
| `sel` | `0` | Klaviatura turgan band; uni siljitish hech narsani belgilamaydi. |
| `enable_mask` | `-1` | Oʻzgartirish mumkin boʻlgan bandlar, har biri uchun bitta bit; tozalangan bit bandni kulrang qiladi. |
| `tooltips` | `[]` | Har bir bandning maslahati, `items` bilan bir tartibda. |
| `checked` | | Belgilangan sarlavhalar, `~` belgilarisiz (faqat oʻqish uchun). |

`height` sigʻdirganidan ortiq qatorlar keyingi ustunda davom etadi. Belgilar ilovaning `--marks` parametriga (`[X]`,
`[■]`...) yoki `look` uslub xususiyatiga amal qiladi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down, Home, End | Bandlar orasida harakatlanish |
| Left, Right | Bir nechta ustun boʻlsa, keyingi ustun |
| Space | Bandni belgilash yoki belgini olib tashlash |
| Alt+harf, harf | Sarlavhasi shu harf bilan belgilangan bandni belgilash yoki belgini olib tashlash |

Bosish koʻrsatkich ostidagi bandni belgilaydi.

## Shuningdek qarang

- [`CheckBoxes` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
