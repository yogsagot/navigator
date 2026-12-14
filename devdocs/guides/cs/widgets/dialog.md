<!-- source: 1cf80c3f3072 -->
# Dialog

Modální okno v rámečku, vystředěné, s řadou tlačítek a s odpovědí: `TDialog` z Turbo Vision. Každý další ovládací
prvek z této přehlídky obvykle žije v něm. Dialogové okno je [Modal](modal.md) s tlačítky.

![Dialogové okno, které se ptá, zda smazat soubor, s tlačítky Yes a No](../../en/widgets/shots/dialog.svg)

## Ve značkování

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

## V Pythonu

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

## Spuštění a přečtení odpovědi

`execute(app)` zobrazí dialogové okno a odpoví, když se zavře. Obsluha na něj nikdy nečeká (await): spustí úlohu,
která čeká, jinak se smyčka snímků zablokuje (deadlock).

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

Co odpoví, závisí na řadě tlačítek; OK odpoví tím, co vrátí `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `title` | `""` | Titulek na horním okraji. |
| `buttons` | `"ok-cancel"` | Řada: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` nebo `none`. |
| `prompt` | `""` | Řádek textu nad tlačítky. |
| `modal_width`, `modal_height` | `50`, `10` | Velikost, o kterou žádá; je vystředěné. |
| `first_focus` | `None` | Ovládací prvek, na který jde klávesnice nejdřív. |
| `help_topic` | `""` | Co ukáže F1, dokud je klávesnice zde. |
| `closable` | `True` | Zda se vykreslí roh `[■]` a zda okno zavírá. |
| `close_on_outside_click` | `False` | Zda ho kliknutí mimo zruší, stejně jako Esc. |
| `buttons_row` | vlastní | Vlastní tlačítka dialogového okna, poslední v pořadí tabulátoru; vlastní tlačítka uveďte s `buttons: "none"`. |

| Odpověď | Řádek |
|---|---|
| `accept()` / `None` | OK / Cancel nebo Esc |
| `True` / `False` / `None` | Yes / No / Cancel nebo Esc |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Tab, Shift+Tab | Další nebo předchozí ovládací prvek; tlačítka dialogového okna přicházejí na řadu poslední |
| Alt+písmeno | Ovládací prvek, jehož popisek označuje toto písmeno pomocí `~` |
| Enter | Výchozí tlačítko (OK, Yes) |
| Esc | Zrušit: dialogové okno odpoví `None` |

## Viz také

- [`Dialog` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
