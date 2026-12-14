<!-- source: 3fe14bd186e9 -->
# TabView

Puslapiai už kortelių eilutės, rodomas vienas puslapis vienu metu: dialogo langas, laikantis kelias nustatymų grupes.
Kiekvienas vaikas yra puslapis, o jo kortelės antraštė – puslapio `title`. `TabPage` yra puslapis ir nieko daugiau:
konteineris su pavadinimu, kurio valdymo elementai išlaiko dialogo lango id.

![Dialogo langas su trimis kortelėmis, rodomas puslapis General](../../en/widgets/shots/tab-view.svg)

## Žymėjime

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

Pirmoji puslapio eilutė yra kortelių pagrindo linija: jo valdymo elementus išdėstykite nuo `y: 1` ar žemiau, kaip
dialogo lange, kurio pirmoji eilutė yra jo rėmelis. Kiekvienas id priklauso dialogo langui, nesvarbu, kuriame
puslapyje jis yra (`dialog.temp.value`).

## Python kalba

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

Puslapiu gali būti bet kuris valdiklis: savas komponentas su savybe `title` veikia ne prasčiau nei `TabPage`.
Puslapius keiskite su `tabs.select(index)`, niekada nepriskirdami `current`: `select` taip pat paslepia kitus ir
perkelia klaviatūrą.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `current` | `0` | Rodomo puslapio indeksas. Keiskite jį su `select()`. |
| `side` | `"top"` | `top`: kortelės rėmeliuose virš puslapio; `left`: kortelių stulpelis šalia jo; `simple`: vien antraštės virš linijos. |
| `tooltips` | `[]` | Kiekvienos kortelės patarimas, ta pačia tvarka kaip puslapiai. |
| `joins_frame` | `False` | Ar juostos galai remiasi į tėvo rėmelį, susijungdami su juo T formos sandūromis. |
| `TabPage.title` | `""` | Antraštė puslapio kortelėje. |

Stiliaus savybės: `border` (`single`) kortelėms ir pagrindo linijai; dalys `::tab`, `::selected`, `::arrow` ir
`::current`.

| Metodas | Ką jis daro |
|---|---|
| `select(index)` | Rodo vien puslapį *index* ir suteikia jam klaviatūrą |
| `pages` | Puslapiai kortelių tvarka |
| `page_of(widget)` | Puslapis, kuriame yra valdiklis |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Kitas arba ankstesnis puslapis, iš bet kurios puslapio vietos (taip pat Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Tas pats, nebent juos priima valdymo elementas, turintis klaviatūrą |
| Left, Right, Home, End | Kai klaviatūra juostoje: kita kortelė |
| Tab | Iš juostos į puslapį, ten, kur jame paskutinį kartą buvo klaviatūra |

Juosta dialogo lango Tab tvarkoje eina paskutinė, po jo mygtukų. Spustelėjimas kortelėje ją pasirenka; netelpančios
kortelės slenka tarp `←` ir `→`.

## Taip pat žr.

- [`TabView` bibliotekos žinyne](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` bibliotekos žinyne](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
