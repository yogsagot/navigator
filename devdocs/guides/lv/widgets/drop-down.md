<!-- source: ea6e78e6edaf -->
# DropDown

Lodziņš, ko poga nolaiž pāri dialoga rindai: ierāmēts, ar ēnu, uzlikts virs dialoga kā modāls un atkal noņemts ar
Esc, ar izvēli vai ar klikšķi ārpus tā. Tas nav logrīks, ko novieto pats, bet pamats, kas kopīgs trim bibliotēkas
nolaižamajiem lodziņiem -- [HistoryList](history-list.md) (saraksts), [DateButton](date-button.md) `Calendar`
(mēnesis) un [TimeButton](time-button.md) `TimePicker` (pulksteņa ciparnīca) --, kā arī jūsu paša lodziņa pamats.

![Izvēles lauks ar lietotāju sarakstu, kas nolaists pāri dialogam](../../en/widgets/shots/drop-down.svg)

## Iezīmēšanā

Nolaižamo lodziņu nekad nedeklarē: deklarē pogu, kas to nolaiž. Šeit [ChoiceField](choice-field.md) `▐↓▌` nolaiž
savu `choices` `HistoryList`:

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

## Python kodā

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

`dialog.owner.entry.drop()` to nolaiž no koda, tāpat kā to dara taustiņš vai klikšķis uz rindas.

## Savs nolaižamais lodziņš

Iejauciet `DropDown` aiz skata, kas tas ir, novietojiet to ar `pin_rect` ekrāna koordinātās un nododiet to
lietotnes `overlay`. `close()` to noņem:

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `close_on_outside_click` | `True` | Vai klikšķis ārpus tā to aizver, kā to dara Esc. |
| `shadow` | `True` | Met loga ēnu (klases atribūts). |

Tas ir modāls jau no sākuma: tastatūra paliek tajā, līdz tas aizveras.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Esc | Aizver to, neko neizvēloties |
| Enter, dubultklikšķis | Izvēlas (skata paša `choose()`) |

Skata paša taustiņi ir pirmie: `HistoryList` pārvietojas ar bultiņām un meklē, kamēr rakstāt.

## Skatīt arī

- [`DropDown` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
