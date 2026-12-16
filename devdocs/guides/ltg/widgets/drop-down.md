<!-- source: ea6e78e6edaf -->
# DropDown

Lūdzeņš, kū poga izmat viersā dialoga rindai: ar rūmeiti, ar ēnu, nūlikts viersā dialogam kai modals lūgreiks i atkon nūjimts ar Esc, ar izvieli voi ar klikšķi uorpus juo. Tys nav lūgreiks, kū jius nūlīkat, a pamats, kū dola bibliotekys treis nūlaižamī saroksti -- [HistoryList](history-list.md) (saroksts), [DateButton](date-button.md) `Calendar` (mieness) i [TimeButton](time-button.md) `TimePicker` (pulksteņa ciparneica) --, i pamats ari jiusu pošu nūlaižamajam sarokstam.

![Izvielis lauks ar lītuotuoju sarokstu, izmastu viersā dialogam](../../en/widgets/shots/drop-down.svg)

## Īzeimēšonā

Nūlaižamū sarokstu nikod nadeklarej: deklarej pogu, kura jū izmat. Te [ChoiceField](choice-field.md) `▐↓▌` izmat `HistoryList` ar juo `choices`:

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

`dialog.owner.entry.drop()` jū izmat nu koda, taipat kai tū dora tausteņs voi klikšķs iz rindys.

## Sovs nūlaižamais saroksts

Pīmaisit `DropDown` aiz tuo skota, kas jis ir, nūvītojit jū ar `pin_rect` ekrana koordinatuos i nūdūdit lītuotnis `overlay`. `close()` jū nūjem:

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `close_on_outside_click` | `True` | Voi klikšķs uorpusē jū aiztaisa, kai tū dora Esc. |
| `shadow` | `True` | Met lūga ēnu (klasis atributs). |

Jis ir modals nu poša suoku: tastatura palīk jamā, cikom jis aiztaisuos.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Esc | Aiztaiseit jū, nikuo naizavielejūt |
| Enter, dubultklikšķs | Izavieleit (skota poša `choose()`) |

Skota pošys tausteni īt pyrmī: `HistoryList` puorsavītoj ar bultom i meklej, kamār jius rokstat.

## Verīs ari

- [`DropDown` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
