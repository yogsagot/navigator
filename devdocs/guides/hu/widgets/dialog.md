<!-- source: 1cf80c3f3072 -->
# Dialog

Keretes, középre igazított, modális doboz egy gombsorral és egy válasszal: a Turbo Vision `TDialog`-ja. A
widgetbemutató többi vezérlőeleme többnyire egy ilyenben él. A párbeszédablak egy gombokkal ellátott
[Modal](modal.md).

![Párbeszédablak, amely megkérdezi, törölje-e a fájlt, Yes és No gombbal](../../en/widgets/shots/dialog.svg)

## A jelölőnyelvben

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

## Pythonban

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

## Futtatás és a válasz kiolvasása

Az `execute(app)` megjeleníti a párbeszédablakot, és akkor válaszol, amikor az bezárul. Egy kezelő soha nem várja
meg: elindít egy feladatot, amely megvárja, különben a képkockahurok holtpontra jut.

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

Hogy mit válaszol, az a gombsortól függ; az OK azt válaszolja, amit az `accept()` visszaad:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `title` | `""` | A felirat a felső szélen. |
| `buttons` | `"ok-cancel"` | A gombsor: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` vagy `none`. |
| `prompt` | `""` | Egy sor szöveg a gombok fölött. |
| `modal_width`, `modal_height` | `50`, `10` | A kért méret; középre kerül. |
| `first_focus` | `None` | A vezérlőelem, amelyhez a billentyűzet először kerül. |
| `help_topic` | `""` | Amit az F1 mutat, amíg a billentyűzet itt van. |
| `closable` | `True` | Kirajzolódik-e a `[■]` sarok, és bezárja-e a párbeszédablakot. |
| `close_on_outside_click` | `False` | Egy kívül történő kattintás megszakítja-e, ahogy az Esc. |
| `buttons_row` | a sajátja | A párbeszédablak saját gombjai, a tabulálási sorrendben utolsóként; a sajátjait a `buttons: "none"` mellett sorolja fel. |

| Válasz | Sor |
|---|---|
| `accept()` / `None` | OK / Mégse vagy Esc |
| `True` / `False` / `None` | Igen / Nem / Mégse vagy Esc |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Tab, Shift+Tab | A következő vagy előző vezérlőelem; a párbeszédablak gombjai jönnek utoljára |
| Alt+betű | Az a vezérlőelem, amelynek a felirata `~` jellel jelöli azt a betűt |
| Enter | Az alapértelmezett gomb (OK, Igen) |
| Esc | Mégse: a párbeszédablak `None` értéket válaszol |

## Lásd még

- [`Dialog` a könyvtári referenciában](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
