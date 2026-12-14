<!-- source: 5b7e60cc24ee -->
# ListViewer

Slenkamas sąrašas su žymekliu, savo paties rėmelyje: Turbo Vision `TListViewer`. Jis pats piešia savo eilutes, todėl
eilutė yra bet kokia reikšmė, niekada ne valdiklis; kai sąrašas ilgesnis už savo eilutes, dešiniajame rėmelyje
atsiranda slinkties juosta. [TreeView](tree-view.md), [FileList](file-list.md) ir [HistoryList](history-list.md) yra
tokios rūšies sąrašai.

![Spalvų schemų sąrašas dialogo lange, žymeklis ties „nord“](../../en/widgets/shots/list-viewer.svg)

## Žymėjime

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

Dialogo lange sąrašas būna be savo rėmelio (`framed: False`), kaip ir DOS Navigator: dialogo lango rėmelio
pakanka, o slinkties juosta užima paskutinį stulpelį. `items` ir `cursor` pradinės reikšmės nurodomos, bet niekada
nesusiejamos: sąrašas pats perkelia žymeklį, o sąrašas, kad būtų laikomas pakeistu, pakeičiamas nauju, o ne keičiamas
vietoje (`schemes.items = [*schemes.items, "ember"]`).

## Python kalba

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

`selected` yra elementas po žymekliu (`schemes.selected == "nord"`) arba `None` tuščiame sąraše.

Ką sako eilutė, rėmelio antraštės ir ką reiškia Enter – tai metodai, kuriuos galima perrašyti:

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Kas rodoma sąraše. Pradinė reikšmė nurodoma, bet niekada nesusiejama; norėdami pakeisti, pakeiskite visą. |
| `cursor` | `0` | Eilutė, ant kurios yra žymeklis. Pradinė reikšmė nurodoma, bet niekada nesusiejama. |
| `scroll` | `0` | Pirmoji rodoma eilutė; ji pati seka žymeklį. |
| `header` | `0` | Eilutės, laikomos po viršutiniu rėmeliu stulpelių antraštėms. |
| `framed` | `True` | Ar sąrašas piešia savo rėmelį; išjungus slinkties juosta užima paskutinį stulpelį. |
| `tooltips` | `[]` | Po patarimą kiekvienam elementui, elementų tvarka. |
| `page_keys` | `True` | Ar PgUp ir PgDn verčia sąrašo puslapius; išjungus jie perduodami toliau į išorę (kortelių rodiniui). |
| `error` | `None` | Pranešimas, rodomas vietoj eilučių. |

Žymeklio eilutė matoma tik tada, kai klaviatūra yra sąraše.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down | Ankstesnė arba kita eilutė |
| PgUp, PgDn | Puslapiu aukštyn arba žemyn |
| Home, End | Pirmoji arba paskutinė eilutė |
| Enter | `choose()`: nieko, kol poklasis nenurodo kitaip |

Spustelėjimas perkelia žymeklį, o laikomas mygtukas jį tempia, slinkdamas už kraštų; dvigubas spustelėjimas yra
`choose()`; ratukas slenka po tris eilutes.

## Taip pat žr.

- [`ListViewer` bibliotekos žinyne](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
