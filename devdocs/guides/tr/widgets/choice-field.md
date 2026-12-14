<!-- source: 5cc31465d886 -->
# ChoiceField

Bir başlık, bir [ChoiceLine](choice-line.md) ve seçimlerini açan `▐↓▌` düğmesi, tek satırda: değeri ancak sabit bir listedeki değerlerden biri olabilen bir [Field](field.md). Yalnızca işaretlemeden oluşur; üç öğeli bir `HorizontalLayout`.

![Bir iletişim kutusunda iki seçim alanı: sahip "root" ve grup "staff"](../../en/widgets/shots/choice-field.svg)

## İşaretleme dilinde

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

## Python'da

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

`value` ve `choices`, satırın ve düğmenin özelliklerinin takma adlarıdır; böylece çağıran hiçbir zaman içeriye uzanmaz: `dialog.owner.value`. Bir takma ad hedefine ancak alan alt öğelerini kurduktan sonra ulaşır; bu yüzden onları kurucu anahtar sözcükleri olarak değil, alanı oluşturduktan sonra atayın.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `label_text` | `""` | Başlık; satıra odağı veren tek bir `~A~` harfiyle. |
| `label_width` | `12` | Başlığın satırdan önce kapladığı sütun sayısı. |
| `value` | `""` | Satırdaki metin: `choices`'tan biri ya da başlangıçta verilen değer. |
| `choices` | `[]` | Düğmenin açtığı liste. |
| `key` | `""` | Alanlarını dolduran ve toplayan bir sayfa için, neyi düzenlediği (adıyla). |

Bir satır yüksekliğindedir; altına `height: 1` yazmayın. Alt öğeleri `caption`, `entry` ve `history`'dir.

## Tuşlar

[ChoiceLine](choice-line.md)'ınkiler gibi: Tab, Shift+Tab, Esc, Up, Down ve Alt+harf dışındaki her tuş listeyi açar; yazdırılabilir bir tuş listede arama yapar. Alt ile başlığın harfi klavyeyi satıra taşır.

## Ayrıca bakınız

- [`ChoiceField`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
