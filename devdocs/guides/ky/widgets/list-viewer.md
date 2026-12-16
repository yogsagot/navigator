<!-- source: 5b7e60cc24ee -->
# ListViewer

Курсору бар, өз рамкасынын ичиндеги жылдырылуучу тизме: Turbo Vision'дун `TListViewer`. Ал катарларын өзү тартат,
ошондуктан катар — каалаган маани, эч качан виджет эмес; тизме катарларынан узун болгондо оң рамкада жылдыруу тилкеси
пайда болот. [TreeView](tree-view.md), [FileList](file-list.md) жана [HistoryList](history-list.md) — ушундай
тизмелер.

![Диалогдогу түс схемаларынын тизмеси, курсор «nord» үстүндө](../../en/widgets/shots/list-viewer.svg)

## Белгилөөдө

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Диалогдо тизме өз рамкасыз болот (`framed: False`), DOS Navigator'догудай: диалогдун рамкасы жетиштүү, жылдыруу
тилкеси акыркы мамычаны ээлейт. `items` жана `cursor` баштапкы маани менен толтурулат, эч качан байланыштырылбайт:
курсорду тизме өзү жылдырат, ал эми тизме өзгөрдү деп эсептелиши үчүн ордунда өзгөртүлбөй, алмаштырылат
(`schemes.items = [*schemes.items, "ember"]`).

## Python'до

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` — курсор астындагы элемент (`schemes.selected == "nord"`), же бош тизмеде `None`.

Катар эмне деп жазары, рамканын аталыштары жана Enter эмнени билдирери — кайра аныктала турган методдор:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Эмне тизмеленет. Баштапкы маани менен толтурулат, эч качан байланыштырылбайт; өзгөртүү үчүн аны алмаштырыңыз. |
| `cursor` | `0` | Курсор турган катар. Баштапкы маани менен толтурулат, эч качан байланыштырылбайт. |
| `scroll` | `0` | Көрсөтүлгөн биринчи катар; ал курсорду өзү ээрчийт. |
| `header` | `0` | Мамычалардын аталыштары үчүн жогорку рамканын астында калтырылган саптар. |
| `framed` | `True` | Тизме өз рамкасын тартабы; өчүк болсо, жылдыруу тилкеси акыркы мамычаны ээлейт. |
| `tooltips` | `[]` | Ар бир элементке бир кеңеш, элементтердин тартибинде. |
| `page_keys` | `True` | PgUp жана PgDn тизмени барак-барак жылдырабы; өчүк болсо, алар сыртка өтөт (өтмөктөр көрүнүшүнө). |
| `error` | `None` | Катарлардын ордуна көрсөтүлгөн билдирүү. |

Курсор катары тизмеде клавиатура болгондо гана көрүнөт.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down | Мурунку же кийинки катар |
| PgUp, PgDn | Бир барак өйдө же ылдый |
| Home, End | Биринчи же акыркы катар |
| Enter | `choose()`: туунду класс аныктамайынча эч нерсе кылбайт |

Чыкылдатуу курсорду жылдырат, басылып турган баскыч аны сүйрөйт жана четтерден ары жылдырат; кош чыкылдатуу —
`choose()`; чычкандын дөңгөлөгү үч катар жылдырат.

## Ошондой эле караңыз

- [`ListViewer` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
