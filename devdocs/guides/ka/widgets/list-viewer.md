<!-- source: 5b7e60cc24ee -->
# ListViewer

გადახვევადი სია კურსორით, საკუთარ ჩარჩოში: Turbo Vision-ის `TListViewer`. ის თავის სტრიქონებს თავად ხატავს, ამიტომ სტრიქონი ნებისმიერი მნიშვნელობაა და არასოდეს ვიჯეტი; როცა სია თავის სტრიქონებზე გრძელია, მარჯვენა ჩარჩოზე გადახვევის ზოლი ჩნდება. [TreeView](tree-view.md), [FileList](file-list.md) და [HistoryList](history-list.md) ამ სახის სიებია.

![ფერთა სქემების სია დიალოგში, კურსორი „nord“-ზე](../../en/widgets/shots/list-viewer.svg)

## მარკირებაში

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

დიალოგში სია საკუთარი ჩარჩოს გარეშეა (`framed: False`), როგორც DOS Navigator-ში: დიალოგის ჩარჩო საკმარისია, ხოლო გადახვევის ზოლი ბოლო სვეტს იკავებს. `items`-სა და `cursor`-ს საწყისი მნიშვნელობა ენიჭება, არასოდეს მიიბმება: სია კურსორს თავად ამოძრავებს, ხოლო სია, რომ შეცვლილად ჩაითვალოს, უნდა ჩანაცვლდეს და არა ადგილზე შეიცვალოს (`schemes.items = [*schemes.items, "ember"]`).

## Python-ში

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

`selected` კურსორის ქვეშ მყოფი ელემენტია (`schemes.selected == "nord"`), ან `None` ცარიელ სიაში.

რას ამბობს სტრიქონი, ჩარჩოს წარწერები და რას ნიშნავს Enter, გადასაფარი მეთოდებია:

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

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | რაც სიაშია. საწყისი მნიშვნელობა ენიჭება, არასოდეს მიიბმება; შესაცვლელად ჩაანაცვლეთ. |
| `cursor` | `0` | სტრიქონი, რომელზეც კურსორია. საწყისი მნიშვნელობა ენიჭება, არასოდეს მიიბმება. |
| `scroll` | `0` | პირველი ნაჩვენები სტრიქონი; ის კურსორს თავისით მიჰყვება. |
| `header` | `0` | ზედა ჩარჩოს ქვეშ დატოვებული ხაზები, სვეტების სათაურებისთვის. |
| `framed` | `True` | ხატავს თუ არა სია საკუთარ ჩარჩოს; გამორთულისას გადახვევის ზოლი ბოლო სვეტს იკავებს. |
| `tooltips` | `[]` | თითო მინიშნება (tooltip) ყოველ ელემენტზე, ელემენტების რიგით. |
| `page_keys` | `True` | ფურცლავს თუ არა PgUp და PgDn სიას; გამორთულისას ისინი გარეთ გადაეცემა (ჩანართების ხედს). |
| `error` | `None` | შეტყობინება, რომელიც სტრიქონების ნაცვლად ჩანს. |

კურსორის სტრიქონი მხოლოდ მაშინ ჩანს, როცა კლავიატურა სიას აქვს.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down | წინა ან შემდეგი სტრიქონი |
| PgUp, PgDn | ერთი გვერდით ზემოთ ან ქვემოთ |
| Home, End | პირველი ან ბოლო სტრიქონი |
| Enter | `choose()`: არაფერს, სანამ ქვეკლასი არ იტყვის |

დაწკაპუნება კურსორს გადაადგილებს, დაჭერილი ღილაკი კი მას მიათრევს და კიდეებს მიღმა გადაახვევს; ორმაგი დაწკაპუნება `choose()`-ია; მაუსის ბორბალი სამ სტრიქონს გადაახვევს.

## იხილეთ აგრეთვე

- [`ListViewer` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
