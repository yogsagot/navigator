<!-- source: 3fe14bd186e9 -->
# TabView

Stránky za radom kariet, naraz zobrazená jedna stránka: dialógové okno, ktoré drží niekoľko skupín nastavení. Každý
potomok je stránka a jeho karta má ako popis `title` stránky. `TabPage` je stránka, ktorá nie je ničím viac:
kontajner s titulkom, ktorého ovládacie prvky si ponechávajú id dialógového okna.

![Dialógové okno s tromi kartami, zobrazená stránka General](../../en/widgets/shots/tab-view.svg)

## V značkovaní

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Prvý riadok stránky je základná čiara kariet: ovládacie prvky rozložte od `y: 1` nižšie, ako v dialógovom okne,
ktorého prvým riadkom je jeho rámček. Každé id patrí dialógovému oknu bez ohľadu na to, na ktorej stránke je
(`dialog.temp.value`).

## V Pythone

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Stránkou môže byť ľubovoľný widget: vlastný komponent s vlastnosťou `title` funguje rovnako dobre ako `TabPage`.
Stránky meňte pomocou `tabs.select(index)`, nikdy priradením do `current`: `select` zároveň skryje ostatné a presunie
klávesnicu.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `current` | `0` | Index zobrazenej stránky. Meňte ho pomocou `select()`. |
| `side` | `"top"` | `top`: orámované karty nad stránkou; `left`: stĺpec kariet vedľa nej; `simple`: holé popisy nad čiarou. |
| `tooltips` | `[]` | Bublinová nápoveda každej karty, v súlade so stránkami. |
| `joins_frame` | `False` | Či konce pásu ležia na rámčeku rodiča a stretávajú sa s ním v odbočkách. |
| `TabPage.title` | `""` | Popis na karte stránky. |

Vlastnosti štýlu: `border` (`single`) pre karty a základnú čiaru; časti `::tab`, `::selected`, `::arrow` a
`::current`.

| Metóda | Čo robí |
|---|---|
| `select(index)` | Zobrazí iba stránku *index* a dá jej klávesnicu |
| `pages` | Stránky v poradí kariet |
| `page_of(widget)` | Stránka, na ktorej je widget |

## Klávesy

| Kláves | Čo robí |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Ďalšia alebo predchádzajúca stránka, odkiaľkoľvek na stránke (aj Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | To isté, pokiaľ si ich nevezme ovládací prvok s klávesnicou |
| Left, Right, Home, End | S klávesnicou na páse: iná karta |
| Tab | Z pásu do stránky, tam, kde na nej klávesnica bola naposledy |

Pás je v poradí klávesu Tab v dialógovom okne posledný, za jeho tlačidlami. Kliknutie na kartu ju vyberie; karty,
ktoré sa nezmestia, sa rolujú medzi `←` a `→`.

## Pozri tiež

- [`TabView` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
