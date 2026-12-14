<!-- source: 5cc31465d886 -->
# ChoiceField

Bitta qatorda sarlavha, [ChoiceLine](choice-line.md) va uning tanlovlarini ochadigan `▐↓▌` tugmasi: qiymati faqat
qatʼiy roʻyxatdagi bittasi boʻlishi mumkin boʻlgan [Field](field.md). Faqat belgilashda yozilgan, uchtadan iborat
`HorizontalLayout`.

![Muloqot oynasidagi ikki tanlov maydoni, egasi "root" va guruhi "staff"](../../en/widgets/shots/choice-field.svg)

## Belgilashda

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python da

<!-- shot: 50x12 -->
<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` va `choices` satr va tugmaning xususiyatlariga taxalluslar, shuning uchun chaqiruvchi ichkariga kirmaydi:
`dialog.owner.value`. Taxallus oʻz nishoniga faqat maydon bola vidjetlarini qurgandan keyin yetadi, shuning uchun
ularni konstruktorning kalit soʻzli argumentlari sifatida emas, maydonni yaratgandan keyin bering.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `label_text` | `""` | Sarlavha; bitta `~A~` harfi satrga fokus beradi. |
| `label_width` | `12` | Sarlavha satrdan oldin egallaydigan ustunlar. |
| `value` | `""` | Satrdagi matn: `choices` dan biri yoki boshlangʻich qiymati. |
| `choices` | `[]` | Tugma ochadigan roʻyxat. |
| `key` | `""` | U nimani tahrirlaydi, nomi bilan: maydonlarini toʻldiradigan va yigʻadigan sahifa uchun. |

Uning balandligi bir qator; uning ostiga `height: 1` yozmang. Bola vidjetlari -- `caption`, `entry` va `history`.

## Tugmalar

[ChoiceLine](choice-line.md) nikidek: Tab, Shift+Tab, Esc, Up, Down va Alt+harf dan boshqa har bir tugma roʻyxatni
ochadi, bosma belgi tugmasi esa unda qidiradi. Alt va sarlavha harfi klaviaturani satrga oʻtkazadi.

## Shuningdek qarang

- [`ChoiceField` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
