<!-- source: ea6e78e6edaf -->
# DropDown

Rámeček, který tlačítko rozbalí přes řádek dialogového okna: orámovaný, vrhající stín, položený přes dialogové okno
jako modální a znovu odstraněný klávesou Esc, volbou nebo kliknutím mimo něj. Není to widget, který byste umisťovali,
ale základ, který sdílejí tři rozbalovací seznamy knihovny -- [HistoryList](history-list.md) (seznam), `Calendar`
tlačítka [DateButton](date-button.md) (měsíc) a `TimePicker` tlačítka [TimeButton](time-button.md) (ciferník) -- a
základ i pro váš vlastní.

![Pole s volbou a jeho seznamem uživatelů rozbaleným přes dialogové okno](../../en/widgets/shots/drop-down.svg)

## Ve značkování

Rozbalovací seznam se nikdy nedeklaruje: deklaruje se tlačítko, které jej rozbalí. Zde `▐↓▌` pole
[ChoiceField](choice-field.md) rozbalí `HistoryList` jeho `choices`:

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

## V Pythonu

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

`dialog.owner.entry.drop()` jej rozbalí z kódu, stejně jako klávesa nebo kliknutí na řádek.

## Vlastní rozbalovací seznam

Přimíchejte `DropDown` za pohled, kterým je, umístěte jej pomocí `pin_rect` v souřadnicích obrazovky a předejte jej
metodě `overlay` aplikace. `close()` jej odstraní:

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `close_on_outside_click` | `True` | Zda jej kliknutí mimo zavře, stejně jako Esc. |
| `shadow` | `True` | Vrhá stín okna (atribut třídy). |

Je modální od začátku: klávesnice v něm zůstává, dokud se nezavře.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Esc | Zavře jej, aniž by něco zvolil |
| Enter, dvojklik | Zvolí (vlastní `choose()` pohledu) |

Vlastní klávesy pohledu mají přednost: `HistoryList` se pohybuje šipkami a při psaní vyhledává.

## Viz také

- [`DropDown` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
