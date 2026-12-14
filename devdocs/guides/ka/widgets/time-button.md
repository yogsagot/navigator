<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` დროის ხაზის გვერდით და `TimePicker`, რომელსაც ის ჩამოშლის: პატარა საათის ციფერბლატი, სადაც საათები, წუთები და წამები გვერდიგვერდ დგას, თითოეულის ზემოთ და ქვემოთ ისრით. ღილაკი თავის ხაზს `time_format`-ის მიხედვით კითხულობს, იხსნება იმ დროზე (ან ახლანდელზე) და არჩეულ დროს ხაზში იმავე ჩანაწერით წერს. [TimeField](time-field.md) არის წარწერა, ხაზი და ეს ღილაკი ერთად.

![დროის ხაზი ჩამოშლილი ამრჩევით, 09:30:00-ზე](../../en/widgets/shots/time-button.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` ასახელებს ხაზს, რომელსაც ღილაკი კითხულობს და ავსებს. Alt+Down ხაზში ამრჩევს ჩამოშლის, ისევე როგორც დაწკაპუნება ღილაკზე.

## Python-ში

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` ამრჩევს კოდიდან ჩამოშლის; ის აბრუნებს `TimePicker`-ს, ან `None`-ს, როცა ხაზს დროის მიღება არ შეუძლია.

## TimePicker

| `TimePicker`-ის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `values` | `(0, 0, 0)` | საათები, წუთები და წამები, ყოველთვის 24-საათიან ფორმატში. |
| `column` | `0` | რომელს ცვლიან ღილაკები: 0, 1 ან 2. |
| `seconds` | `True` | ჩანს და იცვლება თუ არა წამები. |
| `twelve` | `False` | ნაჩვენებია თუ არა საათი 1-დან 12-მდე, ბოლოს `am`/`pm` სვეტით. |

ღილაკი `seconds`-სა და `twelve`-ს თავისი ფორმატიდან აყენებს: `%S` წამებს აჩვენებს, `%p` — `am`/`pm` სვეტს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `link` | `None` | ხაზი, რომელსაც ღილაკი კითხულობს და ავსებს. |
| `time_format` | `"%H:%M:%S"` | როგორ წერს ხაზი დროს, `strftime`-ის დირექტივებით. |

## ღილაკები

ხაზში:

| ღილაკი | რას აკეთებს |
|---|---|
| Alt+Down | ამრჩევის ჩამოშლა |
| Up, Down | დროის შეცვლა ტექსტის კურსორის ქვეშ მყოფი ნაწილით |

ამრჩევში:

| ღილაკი | რას აკეთებს |
|---|---|
| Left, Right, Tab, Shift+Tab | საათების, წუთების ან წამების არჩევა |
| Up, Down | არჩეულის ერთით შეცვლა, წრიულად |
| PgUp, PgDn | მისი ათით შეცვლა |
| ორი ციფრი | მისი დაყენება და შემდეგზე გადასვლა |
| N | ახლა |
| A, P | დილა ან ნაშუადღევი, 12-საათიან ციფერბლატზე |
| Enter | არჩევა: დრო ხაზში ჩაიწერება |
| Esc | დახურვა, ხაზი ისე რჩება, როგორც იყო |

დაწკაპუნება რიცხვზე მას ირჩევს, დაწკაპუნება `▲`-ზე ან `▼`-ზე მას ცვლის, ხოლო მაუსის ბორბალი რიცხვის თავზე სწორედ იმ რიცხვს ცვლის.

## იხილეთ აგრეთვე

- [`TimeButton` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
