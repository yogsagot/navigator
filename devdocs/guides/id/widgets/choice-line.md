<!-- source: ff1567019586 -->
# ChoiceLine

Baris yang isinya dipilih, tidak pernah diketik: teksnya hanya dapat berasal dari daftar tetap, yang diturunkan oleh
tombol `▐↓▌` di sebelahnya. Tampilan dan cara menerima fokusnya seperti [InputLine](input-line.md), sehingga salah
ketik tidak mungkin terjadi. Sebagian besar kotak dialog memakainya melalui [ChoiceField](choice-field.md), yang
menambahkan keterangan dan tombolnya.

![Baris pilihan berisi "root", dengan tombol untuk menurunkan daftarnya](../../en/widgets/shots/choice-line.svg)

## Dalam markup

Daftarnya milik tombol, yaitu sebuah `History` yang diberi `choices` dan ditautkan ke baris itu:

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

`owner.drop()` menurunkan daftar dari kode; `owner.value` adalah pilihannya.

## Properti

`ChoiceLine` tidak menambahkan properti apa pun pada properti [InputLine](input-line.md): `value` adalah teksnya,
salah satu `choices` milik tombol atau nilai awal yang diberikan. Daftarnya adalah `choices` dari `History` yang
ditautkan.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Tombol apa pun selain yang di bawah ini, termasuk Enter | Menurunkan daftar; tombol karakter yang dapat dicetak juga memulai pencariannya, sehingga `ro` mendarat di `root` |
| Tab, Shift+Tab, Esc, Alt+huruf | Diserahkan kepada kotak dialog |
| Up, Down | Diserahkan kepada kotak dialog |

Klik juga menurunkan daftar; tempelan ditolak. Di dalam daftar yang diturunkan, Enter atau klik ganda mengambil
entrinya dan Esc membiarkan baris seperti semula.

## Lihat juga

- [`ChoiceLine` di referensi pustaka](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
