<!-- source: ea6e78e6edaf -->
# DropDown

Kisanduku ambacho kitufe hukikunjua juu ya mstari wa kisanduku cha mazungumzo: chenye fremu, chenye kivuli, kilichowekwa juu ya kisanduku kama modali (modal), na kuondolewa tena kwa Esc, kwa chaguo au kwa kubofya nje yake. Si wijeti unayoiweka bali ni msingi ambao orodha kunjuzi tatu za maktaba zinashiriki -- [HistoryList](history-list.md) (orodha), `Calendar` ya [DateButton](date-button.md) (mwezi) na `TimePicker` ya [TimeButton](time-button.md) (uso wa saa) -- na msingi wa orodha kunjuzi yako mwenyewe.

![Sehemu ya chaguo ikiwa na orodha yake ya watumiaji imekunjuliwa juu ya kisanduku cha mazungumzo](../../en/widgets/shots/drop-down.svg)

## Katika markup

Orodha kunjuzi haitangazwi kamwe: kitufe kinachoikunjua ndicho hutangazwa. Hapa `▐↓▌` ya [ChoiceField](choice-field.md) hukunjua `HistoryList` ya `choices` zake:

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

## Katika Python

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

`dialog.owner.entry.drop()` huikunjua kutoka kwa msimbo, kama kitufe au kubofya kwenye mstari kunavyofanya.

## Orodha kunjuzi yako mwenyewe

Changanya `DropDown` baada ya mwonekano ulio, iweke kwa `pin_rect` katika viwianishi vya skrini na uikabidhi kwa `overlay` ya programu. `close()` huiondoa:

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `close_on_outside_click` | `True` | Ikiwa kubofya nje yake huifunga, kama Esc inavyofanya. |
| `shadow` | `True` | Hutoa kivuli cha dirisha (atribuuti ya darasa). |

Ni modali tangu mwanzo: kibodi hubaki ndani yake hadi ifungwe.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Esc | Huifunga bila kuchagua chochote |
| Enter, kubofya mara mbili | Huchagua (`choose()` ya mwonekano wenyewe) |

Vitufe vya mwonekano wenyewe hutangulia: `HistoryList` husogea kwa mishale na hutafuta unapoandika.

## Tazama pia

- [`DropDown` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
