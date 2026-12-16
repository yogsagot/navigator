<!-- source: ea6e78e6edaf -->
# DropDown

Տուփը, որը կոճակը բացում է երկխոսության պատուհանի տողի վրա. շրջանակով, ստվեր գցող, երկխոսության պատուհանի վրա դրված որպես մոդալ և նորից հեռացվող Esc-ով, ընտրությամբ կամ դրանից դուրս սեղմումով։ Դա վիջեթ չէ, որ դուք տեղադրում եք, այլ գրադարանի երեք բացվող ցուցակների ընդհանուր հիմքը՝ [HistoryList](history-list.md) (ցուցակ), [DateButton](date-button.md)-ի `Calendar`-ը (ամիս) և [TimeButton](time-button.md)-ի `TimePicker`-ը (ժամացույցի թվատախտակ), և ձեր սեփականի հիմքը։

![Ընտրության դաշտ՝ օգտատերերի իր ցուցակը բացված երկխոսության պատուհանի վրա](../../en/widgets/shots/drop-down.svg)

## Նշագրման մեջ

Բացվող ցուցակը երբեք չի հայտարարվում. հայտարարվում է այն բացող կոճակը։ Այստեղ [ChoiceField](choice-field.md)-ի `▐↓▌`-ը բացում է իր `choices`-ի `HistoryList`-ը.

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

## Python-ում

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

`dialog.owner.entry.drop()`-ը բացում է այն կոդից, ինչպես դա անում է ստեղնը կամ տողի վրա սեղմումը։

## Սեփական բացվող ցուցակ

Խառնեք `DropDown`-ը այն տեսքից հետո, որն այն է, տեղադրեք այն `pin_rect`-ով էկրանի կոորդինատներով և հանձնեք հավելվածի `overlay`-ին։ `close()`-ը հեռացնում է այն.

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `close_on_outside_click` | `True` | Արդյոք դրսում սեղմումը փակում է այն, ինչպես Esc-ը։ |
| `shadow` | `True` | Գցում է պատուհանի ստվեր (դասի ատրիբուտ)։ |

Այն մոդալ է հենց սկզբից. ստեղնաշարը մնում է դրանում, մինչև այն փակվի։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Esc | Փակել այն՝ ոչինչ չընտրելով |
| Enter, կրկնակի սեղմում | Ընտրել (տեսքի սեփական `choose()`-ը) |

Տեսքի սեփական ստեղներն առաջինն են. `HistoryList`-ը շարժվում է սլաքներով և որոնում, երբ մուտքագրում եք։

## Տե՛ս նաև

- [`DropDown` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
