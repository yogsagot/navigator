<!-- source: 1cf80c3f3072 -->
# Dialog

Çərçivəli, mərkəzə düzülmüş, düymələr sırası və cavabı olan modal qutu: Turbo Vision-un `TDialog`-u. Bu vitrindəki
digər idarəetmə elementləri adətən onun içində yaşayır. Dialoq düymələri olan [Modal](modal.md)-dır.

![Faylın silinib-silinməyəcəyini soruşan, Yes və No düymələri olan dialoq](../../en/widgets/shots/dialog.svg)

## Nişanlamada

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

## Python-da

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

## İşə salmaq və cavabı oxumaq

`execute(app)` dialoqu göstərir və o bağlananda cavab qaytarır. Emaledici onu heç vaxt gözləmir (await etmir): onu
gözləyən tapşırığı başladır, əks halda kadr dövrü kilidlənir (deadlock).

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

Nə cavab verəcəyi düymələr sırasından asılıdır; OK `accept()`-in qaytardığını cavab verir:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `title` | `""` | Yuxarı kənardakı başlıq. |
| `buttons` | `"ok-cancel"` | Sıra: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` və ya `none`. |
| `prompt` | `""` | Düymələrin üstündə bir sətir mətn. |
| `modal_width`, `modal_height` | `50`, `10` | İstədiyi ölçü; mərkəzə düzülür. |
| `first_focus` | `None` | Klaviaturanın əvvəlcə getdiyi idarəetmə elementi. |
| `help_topic` | `""` | Klaviatura burada olarkən F1-in göstərdiyi. |
| `closable` | `True` | `[■]` küncünün çəkilib-çəkilməməsi və onu bağlayıb-bağlamaması. |
| `close_on_outside_click` | `False` | Kənarda klikin onu Esc kimi ləğv edib-etməməsi. |
| `buttons_row` | özününkü | Dialoqun öz düymələri, keçid sırasında sonuncu; özünüzünküləri `buttons: "none"` ilə sadalayın. |

| Cavab | Sıra |
|---|---|
| `accept()` / `None` | OK / Ləğv et və ya Esc |
| `True` / `False` / `None` | Bəli / Xeyr / Ləğv et və ya Esc |

## Düymələr

| Düymə | Nə edir |
|---|---|
| Tab, Shift+Tab | Növbəti və ya əvvəlki idarəetmə elementi; dialoqun düymələri sonda gəlir |
| Alt+hərf | Başlığında həmin hərfi `~` ilə işarələyən idarəetmə elementi |
| Enter | Standart düymə (OK, Bəli) |
| Esc | Ləğv: dialoq `None` cavab verir |

## Həmçinin baxın

- [`Dialog` kitabxana arayışında](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
