<!-- source: 3fe14bd186e9 -->
# TabView

Stránky za řadou karet, zobrazená je vždy jedna: dialogové okno, které drží několik skupin nastavení. Každý potomek
je stránka a její karta nese popisek z `title` stránky. `TabPage` je stránka, která není ničím víc: kontejner s
titulkem, jehož ovládací prvky si ponechávají id dialogového okna.

![Dialogové okno se třemi kartami, zobrazená je stránka General](../../en/widgets/shots/tab-view.svg)

## Ve značkování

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

První řádek stránky je základní linka karet: rozmístěte její ovládací prvky od `y: 1` níže, jako v dialogovém okně,
jehož první řádek je jeho rámeček. Každé id patří dialogovému oknu, ať je na kterékoli stránce
(`dialog.temp.value`).

## V Pythonu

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

Stránkou může být libovolný widget: vlastní komponenta s vlastností `title` poslouží stejně dobře jako `TabPage`.
Stránky přepínejte pomocí `tabs.select(index)`, nikdy přiřazením do `current`: `select` také skryje ostatní a
přesune klávesnici.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `current` | `0` | Index zobrazené stránky. Měňte jej pomocí `select()`. |
| `side` | `"top"` | `top`: orámované karty nad stránkou; `left`: sloupec karet vedle ní; `simple`: holé popisky nad čarou. |
| `tooltips` | `[]` | Tip (tooltip) každé karty, souběžně se stránkami. |
| `joins_frame` | `False` | Zda konce pruhu leží na rámečku rodiče a napojují se na něj odbočkami. |
| `TabPage.title` | `""` | Popisek na kartě stránky. |

Vlastnosti stylu: `border` (`single`) pro karty a základní linku; části `::tab`, `::selected`, `::arrow` a
`::current`.

| Metoda | Co dělá |
|---|---|
| `select(index)` | Zobrazí samotnou stránku *index* a předá jí klávesnici |
| `pages` | Stránky v pořadí karet |
| `page_of(widget)` | Stránka, na které widget je |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Další nebo předchozí stránka, odkudkoli ze stránky (také Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Totéž, pokud je nepřebírá ovládací prvek, který má klávesnici |
| Left, Right, Home, End | S klávesnicí na pruhu: jiná karta |
| Tab | Z pruhu do stránky, tam, kde na ní byla klávesnice naposledy |

Pruh je v pořadí klávesy Tab dialogového okna poslední, za jeho tlačítky. Kliknutí na kartu ji vybere; karty, které
se nevejdou, se posouvají mezi `←` a `→`.

## Viz také

- [`TabView` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
