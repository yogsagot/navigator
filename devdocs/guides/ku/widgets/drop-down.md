<!-- source: ea6e78e6edaf -->
# DropDown

Qutiya ku bişkojkek li ser rêzeke diyalogê dadixe: bi çarçove, siya diavêje, wekî modal li ser diyalogê tê danîn, û
bi Esc, bi hilbijartinekê an bi tikandinekê li derveyî wê dîsa tê rakirin. Ew ne widgetek e ku tu datînî, lê bingeha
ku sê lîsteyên daketî yên pirtûkxaneyê parve dikin e -- [HistoryList](history-list.md) (lîsteyek), `Calendar`-a
[DateButton](date-button.md)-ê (mehek) û `TimePicker`-a [TimeButton](time-button.md)-ê (rûyê saetê) -- û bingeha
yeke ya te ya xwe.

![Qadeke hilbijartinê ku lîsteya wê ya bikarhêneran li ser diyalogê daketî ye](../../en/widgets/shots/drop-down.svg)

## Di nîşankirinê de

Lîsteya daketî qet nayê danezandin: bişkojka ku wê dadixe tê danezandin. Li vir `▐↓▌`-a
[ChoiceField](choice-field.md)-ekê `HistoryList`-eke `choices`-ên xwe dadixe:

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

## Di Python-ê de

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

`dialog.owner.entry.drop()` wê ji kodê dadixe, wekî bişkojkek an tikandinek li ser rêzê dike.

## Lîsteya daketî ya xwe

`DropDown`-ê li dû view-a ku ew e tê de bike (mix in), bi `pin_rect` di koordînatên ekranê de bi cih bike û radestî
`overlay`-a sepanê bike. `close()` wê radike:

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `close_on_outside_click` | `True` | Gelo tikandinek li derve wê digire, wekî Esc. |
| `shadow` | `True` | Siya paceyê diavêje (atrîbuteke class-ê). |

Ew ji destpêkê ve modal e: klavye di wê de dimîne heta ku bigire.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Esc | Wê digire, tiştekî hilnabijêre |
| Enter, du tikandin | Hildibijêre (`choose()`-a view-ê bi xwe) |

Bişkojkên view-ê bi xwe pêşî tên: `HistoryList` bi tîran diçe û dema tu dinivîsî lê digere.

## Binêre jî

- [`DropDown` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
