<!-- source: ff1567019586 -->
# ChoiceLine

Baris yang dipilih ke dalamnya, tidak pernah ditaip ke dalamnya: teksnya hanya boleh datang daripada senarai tetap, yang dilungsurkan oleh butang `▐↓▌` di sebelahnya. Rupanya dan cara ia menerima fokus sama seperti [InputLine](input-line.md), jadi salah taip tidak mungkin berlaku. Kebanyakan kotak dialog menggunakannya melalui [ChoiceField](choice-field.md), yang menambah kapsyen dan butang.

![Baris pilihan yang memegang "root", dengan butang lungsurnya](../../en/widgets/shots/choice-line.svg)

## Dalam penanda

Senarai itu milik butang, iaitu `History` yang diberi `choices` dan dipautkan kepada baris itu:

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

## Dalam Python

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

`owner.drop()` melungsurkan senarai dari kod; `owner.value` ialah pilihannya.

## Sifat

`ChoiceLine` tidak menambah sifat kepada sifat [InputLine](input-line.md): `value` ialah teksnya, salah satu daripada `choices` butang atau nilai yang diberikan sebagai nilai awal. Senarainya ialah `choices` bagi `History` yang dipautkan.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Sebarang kekunci selain yang di bawah, termasuk Enter | Melungsurkan senarai; kekunci boleh cetak juga memulakan carian di dalamnya, jadi `ro` mendarat pada `root` |
| Tab, Shift+Tab, Esc, Alt+huruf | Diserahkan kepada kotak dialog |
| Up, Down | Diserahkan kepada kotak dialog |

Satu klik juga melungsurkan senarai; tampalan ditolak. Dalam senarai yang dilungsurkan, Enter atau klik dua kali mengambil entri itu dan Esc membiarkan baris seperti asalnya.

## Lihat juga

- [`ChoiceLine` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
