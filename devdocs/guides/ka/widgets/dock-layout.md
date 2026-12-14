<!-- source: c47ab470ac06 -->
# DockLayout

კიდეებზე მიმაგრებული შვილები, ხოლო რაც შუაში რჩება, ივსება. ყოველი შვილი თავისი სტილის მინიშნებით `dock` ამბობს,
სად, და თავისი `basis`-ით, რა სისქით. თავად არაფერს ხატავს; აქ ის დიალოგში ორ სიას და ტექსტის ორ ხაზს შეიცავს.

![დიალოგი, რომელშიც ერთი ხაზი ზემოთაა მიმაგრებული, მეორე ქვემოთ, ერთი სია მარცხნივ, ხოლო მეორე სია დანარჩენს ავსებს](../../en/widgets/shots/dock-layout.svg)

## მარკირებაში

მინიშნებები შვილის ბლოკში `style:` იწერება. კიდის შვილები თავიანთ ზოლებს დარჩენილი ადგილიდან იმ რიგით იჭრიან,
რომლითაც მოდიან, ამიტომ პირველი `top` ყველაზე ზემოთაა, ხოლო მის შემდეგ მოსული `left` მის ქვემოთ იწყება.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python-ში

იგივე მინიშნებები `merge_style`-ით მიეცემა, ასახვით (mapping) ან დეკლარაციების სტრიქონით:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## მინიშნებები, ყოველი შვილიდან წაკითხული

| მინიშნება | ნაგულისხმევი | რა არის |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ან `none`. |
| `basis` | `0` | შვილის სისქე თავისი კიდის მიმართ: სტრიქონები `top`-ისა და `bottom`-ისთვის, სვეტები `left`-ისა და `right`-ისთვის. |

- ყოველი `fill` შვილი **ერთსა და იმავე** დარჩენილ მართკუთხედს იღებს, ამიტომ რამდენიმე ასეთი შვილი ფენებია, და
  გვიანდელი ადრინდელს ზემოდან ეხატება; ისინი ყველა კიდის შემდეგ თავსდება, შვილებს შორის სადაც არ უნდა იყვნენ.
- `none` შვილის გეომეტრიას ხელს არ ახლებს: რაიმესთვის, რაც დანარჩენის ზემოთ ტივტივებს.
- დამალული შვილი ზოლს არ იღებს, და მის ადგილს სხვები იკავებენ.

განლაგებას საკუთარი თვისებები არ აქვს.

## იხილეთ აგრეთვე

- [`DockLayout` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md#განლაგებები)
