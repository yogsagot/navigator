<!-- source: 3fe14bd186e9 -->
# TabView

Kurasa nyuma ya safu ya vichupo, ukurasa mmoja ukionyeshwa kwa wakati mmoja: kisanduku cha mazungumzo kinachoshikilia makundi kadhaa ya mipangilio. Kila mtoto ni ukurasa, na kichupo chake kina maelezo ya `title` ya ukurasa huo. `TabPage` ni ukurasa usio kitu zaidi: kontena lenye kichwa ambalo vidhibiti vyake huhifadhi id za kisanduku.

![Kisanduku cha mazungumzo chenye vichupo vitatu, ukurasa wake wa General ukionyeshwa](../../en/widgets/shots/tab-view.svg)

## Katika markup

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

Safu ya kwanza ya ukurasa ni mstari wa msingi wa vichupo: panga vidhibiti vyake kuanzia `y: 1` au chini zaidi, kama katika kisanduku ambacho safu yake ya kwanza ni fremu yake. Kila id ni ya kisanduku cha mazungumzo bila kujali iko kwenye ukurasa upi (`dialog.temp.value`).

## Katika Python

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

Wijeti yoyote inaweza kuwa ukurasa: kijenzi chako mwenyewe chenye sifa ya `title` hufanya kazi sawa na `TabPage`. Badilisha kurasa kwa `tabs.select(index)`, kamwe si kwa kuipa `current` thamani: `select` pia huficha kurasa nyingine na kusogeza kibodi.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `current` | `0` | Faharasa ya ukurasa unaoonyeshwa. Ibadilishe kwa `select()`. |
| `side` | `"top"` | `top`: vichupo vyenye visanduku juu ya ukurasa; `left`: safu wima ya vichupo kando yake; `simple`: maelezo matupu juu ya mstari. |
| `tooltips` | `[]` | Kidokezo cha kila kichupo, sambamba na kurasa. |
| `joins_frame` | `False` | Ikiwa ncha za utepe zinalala kwenye fremu ya mzazi, zikikutana nayo kwa maumbo ya T. |
| `TabPage.title` | `""` | Maelezo kwenye kichupo cha ukurasa. |

Sifa za mtindo: `border` (`single`) kwa vichupo na mstari wa msingi; sehemu `::tab`, `::selected`, `::arrow` na `::current`.

| Mbinu | Hufanya nini |
|---|---|
| `select(index)` | Huonyesha ukurasa *index* peke yake na kuupa kibodi |
| `pages` | Kurasa, kwa mpangilio wa vichupo |
| `page_of(widget)` | Ukurasa ambao wijeti iko juu yake |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Ukurasa unaofuata au uliotangulia, kutoka popote kwenye ukurasa (pia Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Vivyo hivyo, isipokuwa kidhibiti chenye kibodi kiyachukue |
| Left, Right, Home, End | Kibodi ikiwa kwenye utepe: kichupo kingine |
| Tab | Kutoka utepe kuingia ukurasani, mahali kibodi ilikuwa mara ya mwisho ndani yake |

Utepe huja mwisho katika mpangilio wa Tab wa kisanduku, baada ya vitufe vyake. Kubofya kichupo hukichagua; vichupo visivyotoshea husogezwa kati ya `←` na `→`.

## Tazama pia

- [`TabView` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
