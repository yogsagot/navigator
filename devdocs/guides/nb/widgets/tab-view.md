<!-- source: 3fe14bd186e9 -->
# TabView

Sider bak en rad med faner, én side vist om gangen: en dialogboks som inneholder flere grupper med innstillinger. Hvert barn er en side, og fanen dens får sidens `title` som tekst. En `TabPage` er siden som ikke er noe mer: en beholder med tittel der kontrollene beholder dialogboksens id-er.

![En dialogboks med tre faner, der siden General vises](../../en/widgets/shots/tab-view.svg)

## I markering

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

En sides første rad er fanenes grunnlinje: legg ut kontrollene fra `y: 1` eller lavere, som i en dialogboks der den første raden er rammen. Hver id hører til dialogboksen, uansett hvilken side den står på (`dialog.temp.value`).

## I Python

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

Enhver widget kan være en side: en egen komponent med en `title`-egenskap virker like godt som en `TabPage`. Bytt side med `tabs.select(index)`, aldri ved å tilordne `current`: `select` skjuler også de andre og flytter tastaturet.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `current` | `0` | Indeksen til siden som vises. Endre den med `select()`. |
| `side` | `"top"` | `top`: faner i bokser over siden; `left`: en kolonne med faner ved siden av den; `simple`: bare tekster over en linje. |
| `tooltips` | `[]` | Verktøytipset til hver fane, i takt med sidene. |
| `joins_frame` | `False` | Om stripens ender ligger på forelderens ramme og møter den i T-kryss. |
| `TabPage.title` | `""` | Teksten på sidens fane. |

Stilegenskaper: `border` (`single`) for fanene og grunnlinjen; delene `::tab`, `::selected`, `::arrow` og `::current`.

| Metode | Hva den gjør |
|---|---|
| `select(index)` | Vis bare siden *index* og gi den tastaturet |
| `pages` | Sidene, i fanerekkefølge |
| `page_of(widget)` | Siden en widget står på |

## Taster

| Tast | Hva den gjør |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Neste eller forrige side, fra hvor som helst på en side (også Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Det samme, med mindre kontrollen som har tastaturet, tar dem |
| Left, Right, Home, End | Med tastaturet på stripen: en annen fane |
| Tab | Fra stripen inn på siden, dit tastaturet sist var på den |

Stripen kommer sist i dialogboksens Tab-rekkefølge, etter knappene. Et klikk på en fane velger den; faner som ikke får plass, ruller mellom `←` og `→`.

## Se også

- [`TabView` i bibliotekreferansen](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` i bibliotekreferansen](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
