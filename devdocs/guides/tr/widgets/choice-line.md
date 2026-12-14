<!-- source: ff1567019586 -->
# ChoiceLine

İçine yazılmayan, yalnızca seçilen bir satır: metni ancak sabit bir listeden gelebilir; bu listeyi yanındaki `▐↓▌` düğmesi açar. Bir [InputLine](input-line.md) gibi görünür ve odağı onun gibi alır; böylece yazım hatası olamaz. İletişim kutularının çoğu onu, başlığı ve düğmeyi ekleyen [ChoiceField](choice-field.md) aracılığıyla kullanır.

!["root" değerini tutan bir seçim satırı ve açma düğmesi](../../en/widgets/shots/choice-line.svg)

## İşaretleme dilinde

Liste düğmeye aittir: `choices` verilmiş ve satıra bağlanmış bir `History`:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python'da

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` listeyi koddan açar; `owner.value` seçimdir.

## Özellikler

`ChoiceLine`, [InputLine](input-line.md)'ın özelliklerine hiçbir özellik eklemez: `value` metindir; düğmenin `choices` değerlerinden biri ya da satırın başlangıçta aldığı değer. Liste, bağlı `History`'nin `choices` değeridir.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Aşağıdakiler dışında her tuş, Enter dahil | Listeyi açar; yazdırılabilir bir tuş ayrıca listede aramayı başlatır, böylece `ro` sizi `root`'a götürür |
| Tab, Shift+Tab, Esc, Alt+harf | İletişim kutusuna bırakılır |
| Up, Down | İletişim kutusuna bırakılır |

Bir tıklama da listeyi açar; yapıştırma reddedilir. Açılmış listede Enter ya da çift tıklama girdiyi alır, Esc ise satırı olduğu gibi bırakır.

## Ayrıca bakınız

- [`ChoiceLine`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
