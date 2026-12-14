<!-- source: ea6e78e6edaf -->
# DropDown

Langelis, kurį mygtukas išskleidžia virš dialogo lango eilutės: su rėmeliu, metantis šešėlį, uždėtas ant dialogo
lango kaip modalinis ir vėl nuimamas paspaudus Esc, pasirinkus arba spustelėjus už jo ribų. Tai ne valdiklis, kurį
dedate patys, o bazė, bendra trims bibliotekos išskleidžiamiesiems sąrašams – [HistoryList](history-list.md)
(sąrašas), [DateButton](date-button.md) `Calendar` (mėnuo) ir [TimeButton](time-button.md) `TimePicker`
(laikrodžio ciferblatas), – ir jūsų paties išskleidžiamojo sąrašo bazė.

![Pasirinkimo laukas su virš dialogo lango išskleistu naudotojų sąrašu](../../en/widgets/shots/drop-down.svg)

## Žymėjime

Išskleidžiamasis sąrašas niekada nedeklaruojamas: deklaruojamas jį išskleidžiantis mygtukas. Čia
[ChoiceField](choice-field.md) `▐↓▌` išskleidžia savo `choices` `HistoryList`:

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

## Python kalba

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

`dialog.owner.entry.drop()` išskleidžia jį iš kodo, kaip tai daro klavišas ar spustelėjimas eilutėje.

## Savas išskleidžiamasis sąrašas

Įmaišykite `DropDown` po rodinio, kuriuo jis yra, padėkite jį su `pin_rect` ekrano koordinatėmis ir perduokite
programos `overlay`. `close()` jį nuima:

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `close_on_outside_click` | `True` | Ar spustelėjimas už jo ribų jį uždaro, kaip Esc. |
| `shadow` | `True` | Meta lango šešėlį (klasės atributas). |

Jis modalinis nuo pat pradžių: klaviatūra lieka jame, kol jis užsidaro.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Esc | Uždaro jį nieko nepasirinkus |
| Enter, dvigubas spustelėjimas | Pasirenka (paties rodinio `choose()`) |

Pirmiausia veikia paties rodinio klavišai: `HistoryList` juda rodyklėmis ir ieško rašant.

## Taip pat žr.

- [`DropDown` bibliotekos žinyne](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
