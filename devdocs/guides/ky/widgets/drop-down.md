<!-- source: ea6e78e6edaf -->
# DropDown

Баскыч диалогдун сабынын үстүнө ачкан кутуча: рамкалуу, көлөкө түшүргөн, диалогдун үстүнө модалдык катары коюлган
жана Esc, тандоо же анын сыртына чыкылдатуу менен кайра жабылган. Бул сиз жайгаштыра турган виджет эмес, китепкананын
үч ачылма тизмесинин ортоктош негизи — [HistoryList](history-list.md) (тизме), [DateButton](date-button.md)
элементинин `Calendar` (ай) жана [TimeButton](time-button.md) элементинин `TimePicker` (саат бети) — ошондой эле
өзүңүздүн ачылма тизмеңиздин негизи.

![Колдонуучулар тизмеси диалогдун үстүнө ачылган тандоо талаасы](../../en/widgets/shots/drop-down.svg)

## Белгилөөдө

Ачылма тизме эч качан жарыяланбайт: аны ачкан баскыч жарыяланат. Бул жерде [ChoiceField](choice-field.md)
элементинин `▐↓▌` баскычы анын `choices` маанилеринен турган `HistoryList` тизмесин ачат:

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

## Python'до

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

`dialog.owner.entry.drop()` аны коддон ачат, баскыч же сапка чыкылдатуу ачкандай эле.

## Өз ачылма тизмеңиз

`DropDown` классын көрүнүштүн өз классынан кийин аралашма катары кошуңуз, аны `pin_rect` менен экран координаттарында
жайгаштырыңыз жана тиркеменин `overlay` методуна бериңиз. `close()` аны жабат:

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `close_on_outside_click` | `True` | Сыртына чыкылдатуу аны Esc сыяктуу жабабы. |
| `shadow` | `True` | Терезенин көлөкөсүн түшүрөт (класс атрибуту). |

Ал башынан эле модалдык: клавиатура ал жабылганга чейин анда калат.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Esc | Эч нерсе тандабай жабуу |
| Enter, кош чыкылдатуу | Тандоо (көрүнүштүн өз `choose()` методу) |

Көрүнүштүн өз баскычтары биринчи иштейт: `HistoryList` жебелер менен жылат жана терген сайын издейт.

## Ошондой эле караңыз

- [`DropDown` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
