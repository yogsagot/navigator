<!-- source: ea6e78e6edaf -->
# DropDown

Kotak yang dilungsurkan oleh butang di atas baris kotak dialog: berbingkai, berbayang, diletakkan di atas kotak dialog sebagai modal, dan diturunkan semula oleh Esc, oleh satu pilihan atau oleh klik di luarnya. Ia bukan widget yang anda letakkan tetapi asas yang dikongsi oleh tiga senarai lungsur (drop-down) pustaka -- [HistoryList](history-list.md) (sebuah senarai), `Calendar` milik [DateButton](date-button.md) (sebulan) dan `TimePicker` milik [TimeButton](time-button.md) (muka jam) -- serta asas bagi senarai lungsur anda sendiri.

![Medan pilihan dengan senarai penggunanya dilungsurkan di atas kotak dialog](../../en/widgets/shots/drop-down.svg)

## Dalam penanda

Senarai lungsur tidak pernah diisytiharkan: butang yang melungsurkannya yang diisytiharkan. Di sini `▐↓▌` sebuah [ChoiceField](choice-field.md) melungsurkan `HistoryList` bagi `choices`nya:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Dalam Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` melungsurkannya daripada kod, sebagaimana kekunci atau klik pada baris itu.

## Senarai lungsur anda sendiri

Campurkan `DropDown` selepas paparan yang menjadi dirinya, letakkannya dengan `pin_rect` dalam koordinat skrin dan serahkannya kepada `overlay` aplikasi. `close()` menurunkannya:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `close_on_outside_click` | `True` | Sama ada klik di luarnya menutupnya, seperti Esc. |
| `shadow` | `True` | Menghasilkan bayang tetingkap (atribut kelas). |

Ia modal sejak awal: papan kekunci kekal di dalamnya sehingga ia ditutup.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Esc | Menutupnya tanpa memilih apa-apa |
| Enter, klik dua kali | Memilih (`choose()` paparan itu sendiri) |

Kekunci paparan itu sendiri didahulukan: `HistoryList` bergerak dengan anak panah dan mencari sambil anda menaip.

## Lihat juga

- [`DropDown` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
