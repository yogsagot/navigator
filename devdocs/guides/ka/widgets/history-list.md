<!-- source: 712ab3f62a2c -->
# HistoryList

ადრე აკრეფილი ხაზების სია, რომელსაც შეყვანის ხაზზე მის გვერდით მდგომი ღილაკი `▐↓▌` ჩამოშლის: Turbo Vision-ის
`THistory` და `THistoryWindow`. თქვენ ათავსებთ ღილაკს, `History`-ს; სია, `HistoryList`, არის ის, რასაც ის ხსნის.
ყოველი ღილაკი, რომელიც ერთსა და იმავე `history_id`-ს ასახელებს, ერთ სიას იზიარებს, რომელიც სესიებს შორის მონაცემთა
ბაზაში ინახება.

![დიალოგი „Find“, რომლის ისტორია ხაზზეა ჩამოშლილი, კურსორი მეორე ჩანაწერზე](../../en/widgets/shots/history-list.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

ღილაკი პირდაპირ თავისი ხაზის შემდეგ მოდის და ხაზს `link`-ით ასახელებს. [Field](field.md) არის წარწერა, ხაზი და ეს
ღილაკი ერთად: ველზე `history_id: "find"` სავსებით საკმარისია.

## Python-ში

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` არის საცავი, რომელსაც ყოველი ღილაკი იყენებს: `add(id, text)` ხაზს თავში სვამს (სია ოც ხაზს ინახავს,
უახლესს პირველად), `entries(id)` ერთ სიას უკან კითხულობს, `remove` და `clear` ივიწყებენ. სურათზე სია
`History.open()`-მა ჩამოშალა, ისე, როგორც ამას ხაზში Down აკეთებს. მან ჯერ თავად ხაზის `on_key` დაიმახსოვრა, ამიტომ
სია მეორე ჩანაწერზე იხსნება, წინაზე.

აკრეფილის დასამახსოვრებლად მეტი არაფერია გასაკეთებელი: დიალოგის მიღება ისტორიის მქონე ყოველ ხაზს იმახსოვრებს, მისი
გაუქმება კი არაფერს. ამის თავად გასაკეთებლად გამოიძახეთ `button.record()`.

### ამის ნაცვლად ფიქსირებული სია

ღილაკი, რომელსაც `choices` აქვს მიცემული, ისტორიის ნაცვლად მათ ჩამოშლის: სიას, რომელსაც პროგრამა გადასცემს,
მაგალითად მომხმარებლებს, რომლებსაც ფაილი შეიძლება გადაეცეს. ის არაფერს იმახსოვრებს, იხსნება იმ ჩანაწერზე, რომელიც
ხაზში უკვე წერია, და აკრეფა მასში ეძებს.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## თვისებები

`History`, ღილაკი:

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), რომლის ტექსტსაც ის იმახსოვრებს და ანაცვლებს. |
| `history_id` | `""` | რომელი სია; ყოველი ღილაკი, რომელიც იმავე id-ს ასახელებს, მას იზიარებს. |
| `choices` | `[]` | ფიქსირებული სია, რომელიც ისტორიის ნაცვლად ჩამოიშლება, როცა ცარიელი არ არის. |

`store` არის `HistoryStore`, რომელსაც ის კითხულობს, `HISTORY`, თუ პროგრამა სხვას არ გადასცემს. `HistoryList`, რომელსაც
ის ჩამოშლის, არის [ListViewer](list-viewer.md), ხაზზე თითო სვეტით განიერი ორივე მხარეს და რვა სტრიქონის სიმაღლის,
დიალოგის საზღვრებით მოჭრილი.

## მოვლენები და ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Down ხაზში, ან დაწკაპუნება `▐↓▌`-ზე | ხაზის დამახსოვრება და სიის ჩამოშლა |
| Enter, ორმაგი დაწკაპუნება | ჩანაწერის ხაზში ჩასმა, მთლიანად მონიშნულის, რომ აკრეფამ ის ჩაანაცვლოს |
| Esc | სიის დახურვა; ხაზი ისე რჩება, როგორც იყო |
| Del | კურსორის ქვეშ მყოფი ჩანაწერის დავიწყება (მხოლოდ ისტორიაში) |
| აკრეფა | ძებნა `choices` სიაში: პირველი ჩანაწერი, რომელიც ასე იწყება |

## იხილეთ აგრეთვე

- [`History` და `HistoryList` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [მონაცემთა ბაზა](../12-database.md)
