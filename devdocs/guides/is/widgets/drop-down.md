<!-- source: ea6e78e6edaf -->
# DropDown

Kassinn sem hnappur fellir niður yfir línu í svarglugga: með ramma, varpar skugga, lagður yfir svargluggann sem
einráður (modal) gluggi og tekinn niður aftur með Esc, með vali eða með smelli utan við hann. Hann er ekki
viðmótshluti sem þú setur á sinn stað, heldur grunnurinn sem þrír fellilistar forritasafnsins deila --
[HistoryList](history-list.md) (listi), `Calendar` [DateButton](date-button.md) (mánuður) og `TimePicker`
[TimeButton](time-button.md) (klukkuskífa) -- og grunnurinn að þínum eigin.

![Valreitur með notendalistanum felldum niður yfir svargluggann](../../en/widgets/shots/drop-down.svg)

## Í ívafi

Fellilista er aldrei lýst yfir: hnappinum sem fellir hann niður er það. Hér fellir `▐↓▌` [ChoiceField](choice-field.md)
niður `HistoryList` með `choices` hans:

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

## Í Python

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

`dialog.owner.entry.drop()` fellir hann niður úr kóða, eins og lykill eða smellur á línuna gerir.

## Eigin fellilisti

Blandaðu `DropDown` inn á eftir sýninni sem hann er, staðsettu hann með `pin_rect` í skjáhnitum og afhentu hann
`overlay` forritsins. `close()` tekur hann niður:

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `close_on_outside_click` | `True` | Hvort smellur utan við hann lokar honum, eins og Esc gerir. |
| `shadow` | `True` | Varpar skugga glugga (klasaeigind). |

Hann er einráður frá upphafi: lyklaborðið verður í honum þar til hann lokast.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Esc | Lokar honum án þess að velja neitt |
| Enter, tvísmellur | Velur (eigin `choose()` sýnarinnar) |

Eigin lyklar sýnarinnar ganga fyrir: `HistoryList` færist með örvalyklunum og leitar meðan þú slærð inn.

## Sjá einnig

- [`DropDown` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
