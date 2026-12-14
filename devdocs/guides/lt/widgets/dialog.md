<!-- source: 1cf80c3f3072 -->
# Dialog

Įrėmintas, sucentruotas modalinis langas su mygtukų eilute ir atsakymu: Turbo Vision `TDialog`. Kiekvienas kitas
šios vitrinos valdymo elementas paprastai gyvena jame. Dialogo langas yra [Modal](modal.md) su mygtukais.

![Dialogo langas, klausiantis, ar ištrinti failą, su Yes ir No](../../en/widgets/shots/dialog.svg)

## Žymėjime

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python kalba

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Paleidimas ir atsakymo nuskaitymas

`execute(app)` parodo dialogo langą ir atsako, kai jis užsidaro. Apdorojimo funkcija niekada jo nelaukia (`await`):
ji paleidžia užduotį, kuri laukia, kitaip kadrų ciklas užstringa.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Atsakymas priklauso nuo mygtukų eilutės; OK atsako tuo, ką grąžina `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `title` | `""` | Antraštė viršutiniame krašte. |
| `buttons` | `"ok-cancel"` | Eilutė: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` arba `none`. |
| `prompt` | `""` | Teksto eilutė virš mygtukų. |
| `modal_width`, `modal_height` | `50`, `10` | Dydis, kurio jis prašo; jis sucentruojamas. |
| `first_focus` | `None` | Valdymo elementas, į kurį klaviatūra patenka pirmiausia. |
| `help_topic` | `""` | Ką rodo F1, kol klaviatūra yra čia. |
| `closable` | `True` | Ar piešiamas kampas `[■]`, kuris jį uždaro. |
| `close_on_outside_click` | `False` | Ar spustelėjimas už jo ribų jį atšaukia, kaip Esc. |
| `buttons_row` | savas | Paties dialogo lango mygtukai, paskutiniai Tab tvarkoje; savuosius išvardykite su `buttons: "none"`. |

| Atsakymas | Eilutė |
|---|---|
| `accept()` / `None` | OK / Cancel arba Esc |
| `True` / `False` / `None` | Yes / No / Cancel arba Esc |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Tab, Shift+Tab | Kitas arba ankstesnis valdymo elementas; dialogo lango mygtukai eina paskutiniai |
| Alt+raidė | Valdymo elementas, kurio antraštėje ta raidė pažymėta `~` |
| Enter | Numatytasis mygtukas (OK, Yes) |
| Esc | Atšaukimas: dialogo langas atsako `None` |

## Taip pat žr.

- [`Dialog` bibliotekos žinyne](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
