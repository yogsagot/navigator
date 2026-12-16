<!-- source: 5b7e60cc24ee -->
# ListViewer

Ոլորվող ցուցակ՝ կուրսորով, իր սեփական շրջանակի ներսում. Turbo Vision-ի `TListViewer`-ը։ Այն ինքն է նկարում իր շարքերը, ուստի շարքը ցանկացած արժեք է, երբեք վիջեթ. ոլորման գոտի է հայտնվում աջ շրջանակի վրա, հենց որ ցուցակը երկար է իր շարքերից։ [TreeView](tree-view.md)-ը, [FileList](file-list.md)-ը և [HistoryList](history-list.md)-ը այս տեսակի ցուցակներ են։

![Գունային սխեմաների ցուցակ երկխոսության պատուհանում, կուրսորը «nord»-ի վրա](../../en/widgets/shots/list-viewer.svg)

## Նշագրման մեջ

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

Երկխոսության պատուհանում ցուցակն առանց իր սեփական շրջանակի է (`framed: False`), ինչպես DOS Navigator-ում էր. երկխոսության պատուհանի շրջանակը բավական է, և ոլորման գոտին զբաղեցնում է վերջին սյունակը։ `items`-ը և `cursor`-ը սկզբնավորվում են, երբեք չեն կապվում. ցուցակն ինքն է շարժում կուրսորը, և ցուցակը փոխարինվում է, ոչ թե փոփոխվում տեղում, որպեսզի համարվի փոխված (`schemes.items = [*schemes.items, "ember"]`)։

## Python-ում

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

`selected`-ը կուրսորի տակի տարրն է (`schemes.selected == "nord"`), կամ `None`՝ դատարկ ցուցակում։

Թե ինչ է ասում շարքը, շրջանակի մակագրությունները և ինչ է նշանակում Enter-ը՝ վերասահմանվող մեթոդներ են.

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Ինչ է ցուցակված։ Սկզբնավորվում է, երբեք չի կապվում. փոխելու համար փոխարինեք այն։ |
| `cursor` | `0` | Շարքը, որի վրա է կուրսորը։ Սկզբնավորվում է, երբեք չի կապվում։ |
| `scroll` | `0` | Ցույց տրվող առաջին շարքը. այն ինքնըստինքյան հետևում է կուրսորին։ |
| `header` | `0` | Վերին շրջանակի տակ պահվող տողեր՝ սյունակների վերնագրերի համար։ |
| `framed` | `True` | Արդյոք ցուցակը նկարում է իր սեփական շրջանակը. անջատված լինելիս ոլորման գոտին զբաղեցնում է վերջին սյունակը։ |
| `tooltips` | `[]` | Մեկ հուշում (tooltip) յուրաքանչյուր տարրի համար՝ տարրերի հերթականությամբ։ |
| `page_keys` | `True` | Արդյոք PgUp-ը և PgDn-ը թերթում են ցուցակը. անջատված լինելիս դրանք անցնում են դեպի դուրս (ներդիրների տեսքին)։ |
| `error` | `None` | Հաղորդագրություն, որը ցույց է տրվում շարքերի փոխարեն։ |

Կուրսորի շարքը երևում է միայն այն ժամանակ, երբ ցուցակն ունի ստեղնաշարը։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down | Նախորդ կամ հաջորդ շարքը |
| PgUp, PgDn | Մեկ էջ վեր կամ վար |
| Home, End | Առաջին կամ վերջին շարքը |
| Enter | `choose()`. ոչինչ, քանի դեռ ենթադասը չի ասում |

Սեղմումը շարժում է կուրսորը, իսկ սեղմած պահված կոճակը քաշում է այն՝ ոլորելով եզրերից այն կողմ. կրկնակի սեղմումը `choose()` է. անիվը ոլորում է երեք շարք։

## Տե՛ս նաև

- [`ListViewer` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
