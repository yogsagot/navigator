<!-- source: ea6e78e6edaf -->
# DropDown

ყუთი, რომელსაც ღილაკი დიალოგის ხაზზე ჩამოშლის: ჩარჩოში ჩასმული, ჩრდილის მქონე, დიალოგზე მოდალურად დადებული და ისევ Esc-ით, არჩევანით ან მის გარეთ დაწკაპუნებით მოხსნილი. ეს არ არის ვიჯეტი, რომელსაც თქვენ ათავსებთ, არამედ ბიბლიოთეკის სამი ჩამოსაშლელი სიის საერთო საფუძველი -- [HistoryList](history-list.md) (სია), [DateButton](date-button.md)-ის `Calendar` (თვე) და [TimeButton](time-button.md)-ის `TimePicker` (საათის ციფერბლატი) -- და თქვენი საკუთარის საფუძველიც.

![არჩევის ველი, რომლის მომხმარებლების სია დიალოგზეა ჩამოშლილი](../../en/widgets/shots/drop-down.svg)

## მარკირებაში

ჩამოსაშლელი სია არასოდეს ცხადდება: ცხადდება ღილაკი, რომელიც მას ჩამოშლის. აქ [ChoiceField](choice-field.md)-ის `▐↓▌` ჩამოშლის `HistoryList`-ს მისი `choices`-ით:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python-ში

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` მას კოდიდან ჩამოშლის, როგორც ამას ღილაკი ან ხაზზე დაწკაპუნება აკეთებს.

## საკუთარი ჩამოსაშლელი სია

შეურიეთ `DropDown` იმ ხედის შემდეგ, რომელიც ის არის, მოათავსეთ `pin_rect`-ით ეკრანის კოორდინატებში და გადაეცით აპლიკაციის `overlay`-ს. `close()` მას ხსნის:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `close_on_outside_click` | `True` | ხურავს თუ არა მას გარეთ დაწკაპუნება, როგორც Esc. |
| `shadow` | `True` | აგდებს ფანჯრის ჩრდილს (კლასის ატრიბუტი). |

ის თავიდანვე მოდალურია: კლავიატურა მასში რჩება, სანამ არ დაიხურება.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Esc | დახურვა ისე, რომ არაფერი აირჩიოს |
| Enter, ორმაგი დაწკაპუნება | არჩევა (ხედის საკუთარი `choose()`) |

ხედის საკუთარი ღილაკები პირველია: `HistoryList` ისრებით მოძრაობს და აკრეფისას ეძებს.

## იხილეთ აგრეთვე

- [`DropDown` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
