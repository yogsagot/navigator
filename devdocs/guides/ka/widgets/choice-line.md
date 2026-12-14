<!-- source: ff1567019586 -->
# ChoiceLine

ხაზი, რომელშიც მნიშვნელობა აირჩევა და არასოდეს იკრიფება: მისი ტექსტი მხოლოდ ფიქსირებული სიიდან შეიძლება მოვიდეს,
რომელსაც გვერდით მდგარი ღილაკი `▐↓▌` ჩამოშლის. ის [InputLine](input-line.md)-ს ჰგავს და ფოკუსსაც ისე იღებს, ასე
რომ შეცდომით აკრეფა შეუძლებელია. დიალოგების უმეტესობა მას [ChoiceField](choice-field.md)-ის მეშვეობით იყენებს,
რომელიც წარწერასა და ღილაკს უმატებს.

![არჩევანის ხაზი მნიშვნელობით „root“ და მისი ჩამოშლის ღილაკი](../../en/widgets/shots/choice-line.svg)

## მარკირებაში

სია ღილაკს ეკუთვნის: ეს არის `History`, რომელსაც `choices` აქვს მიცემული და ხაზთან არის დაკავშირებული:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python-ში

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` სიას კოდიდან ჩამოშლის; `owner.value` არჩეული მნიშვნელობაა.

## თვისებები

`ChoiceLine` [InputLine](input-line.md)-ის თვისებებს არცერთს არ უმატებს: `value` ტექსტია, ღილაკის `choices`-იდან
ერთ-ერთი, ან ის, რაც საწყის მნიშვნელობად მიენიჭა. სია დაკავშირებული `History`-ის `choices`-ია.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| ნებისმიერი ღილაკი, გარდა ქვემოთ ჩამოთვლილებისა, Enter-ის ჩათვლით | სიის ჩამოშლა; ასაბეჭდი ღილაკი მასში ძებნასაც იწყებს, ასე რომ `ro` მიდის `root`-ზე |
| Tab, Shift+Tab, Esc, Alt+ასო | დიალოგს გადაეცემა |
| Up, Down | დიალოგს გადაეცემა |

დაწკაპუნებაც სიას ჩამოშლის; ჩასმა უარყოფილია. ჩამოშლილ სიაში Enter ან ორმაგი დაწკაპუნება ჩანაწერს იღებს, Esc კი
ხაზს ისე ტოვებს, როგორიც იყო.

## იხილეთ აგრეთვე

- [`ChoiceLine` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
