<!-- source: ea6e78e6edaf -->
# DropDown

Kutia që një buton e hap poshtë mbi një rresht të kutisë së dialogut: me kornizë, me hije, e vendosur mbi kutinë e
dialogut si modale dhe e mbyllur përsëri nga Esc, nga një zgjedhje ose nga një klikim jashtë saj. Nuk është një widget
që e vendosni, por baza që ndajnë tri listat rënëse të bibliotekës -- [HistoryList](history-list.md) (një listë),
`Calendar` i [DateButton](date-button.md) (një muaj) dhe `TimePicker` i [TimeButton](time-button.md) (një fushë
ore) --, si dhe baza e një liste rënëse që e shkruani vetë.

![Një fushë zgjedhjeje me listën e saj të përdoruesve të hapur mbi kutinë e dialogut](../../en/widgets/shots/drop-down.svg)

## Në shënjim

Një listë rënëse nuk deklarohet kurrë: deklarohet butoni që e hap. Këtu `▐↓▌` i një [ChoiceField](choice-field.md)
hap një `HistoryList` me `choices` e tij:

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

## Në Python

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

`dialog.owner.entry.drop()` e hap atë nga kodi, siç bën një tast ose një klikim mbi rresht.

## Një listë rënëse e juaja

Përzieni `DropDown` pas pamjes që është, vendoseni me `pin_rect` në koordinatat e ekranit dhe ia jepni `overlay`-t të
aplikacionit. `close()` e mbyll:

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `close_on_outside_click` | `True` | Nëse një klikim jashtë e mbyll, siç bën Esc. |
| `shadow` | `True` | Hedh hijen e një dritareje (një atribut klase). |

Është modale që në fillim: tastiera mbetet në të derisa të mbyllet.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Esc | E mbyll pa zgjedhur asgjë |
| Enter, klikim i dyfishtë | Zgjedh (vetë `choose()` i pamjes) |

Tastet e vetë pamjes vijnë të parat: një `HistoryList` lëviz me shigjetat dhe kërkon ndërsa shkruani.

## Shihni edhe

- [`DropDown` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
