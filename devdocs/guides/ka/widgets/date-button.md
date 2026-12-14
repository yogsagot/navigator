<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` თარიღის ხაზის გვერდით და `Calendar`, რომელსაც ის ჩამოშლის: Turbo Vision-ის `TCalendarView` კურსორით, რომელიც ირჩევს. ღილაკი თავის ხაზს `date_format`-ის მიხედვით კითხულობს, იხსნება იმ დღეზე (ან დღევანდელზე) და არჩეულ დღეს ხაზში იმავე ჩანაწერით წერს. [DateField](date-field.md) არის წარწერა, ხაზი და ეს ღილაკი ერთად.

![თარიღის ხაზი ჩამოშლილი კალენდრით, 2026 წლის მარტზე](../../en/widgets/shots/date-button.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` ასახელებს ხაზს, რომელსაც ღილაკი კითხულობს და ავსებს. Alt+Down ხაზში კალენდარს ჩამოშლის, ისევე როგორც დაწკაპუნება ღილაკზე.

## Python-ში

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` კალენდარს კოდიდან ჩამოშლის; ის აბრუნებს `Calendar`-ს, ან `None`-ს, როცა ხაზს თარიღის მიღება არ შეუძლია.

## Calendar

კალენდარი თვეს აჩვენებს: ზედა სტრიქონზე თვე და წელი ორ ისარს შორის, კვირის დღეების სახელები, ექვსი კვირა და მათ ქვეშ კურსორის ქვეშ მყოფი დღე, `date_format`-ით ჩაწერილი — ის, რასაც არჩევა ჩაწერს. კვირები ორშაბათით იწყება (`first_weekday`, ან `CalendarView.default_first_weekday` ყველა კალენდრისთვის). დაწკაპუნება თვეზე ან წელზე მათ სიას ჩამოშლის. `CalendarView` იგივე ბადეა ჩარჩოს გარეშე, საკუთარი ფანჯრისთვის.

| `CalendarView`-ის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `day` | `2000-01-01` | კურსორის ქვეშ მყოფი დღე; ნაჩვენები თვე მისი თვეა. |
| `first_weekday` | `0` | პირველი სვეტის კვირის დღე: 0 ორშაბათია, 6 — კვირა. |
| `date_format` | `""` | როგორ წერს დღეს სტრიქონი კვირების ქვეშ; თუ ცარიელია, ასეთი სტრიქონი არ არის. |
| `system` | `"gregorian"` | კალენდარი, რომელშიც ბადეა, `navml.calendars.SYSTEMS`-ის გასაღები. |
| `label` | `""` | კალენდარი, რომლითაც სტრიქონი კვირების ქვეშ დღეს წერს. |
| `compact` | `False` | მხოლოდ ის კვირები, რომლებიც თვეს აქვს, ჩაწერილი სტრიქონით უშუალოდ მათ ქვეშ. |

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `link` | `None` | ხაზი, რომელსაც ღილაკი კითხულობს და ავსებს. |
| `date_format` | `"%d-%m-%Y"` | როგორ წერს ხაზი თარიღს, `strftime`-ის დირექტივებით. |

## ღილაკები

ხაზში:

| ღილაკი | რას აკეთებს |
|---|---|
| Alt+Down | კალენდრის ჩამოშლა |
| Up, Down | თარიღის შეცვლა ტექსტის კურსორის ქვეშ მყოფი ნაწილით |

კალენდარში:

| ღილაკი | რას აკეთებს |
|---|---|
| Left, Right, Up, Down | დღე, კვირა |
| PgUp, PgDn | თვე |
| Ctrl+PgUp, Ctrl+PgDn | წელი |
| Home, End | თვის პირველი და ბოლო დღე |
| T | დღეს |
| M, Y | თვეების ან წლების სიის ჩამოშლა |
| Tab, Shift+Tab | დღეებს, თვესა და წელს შორის |
| Enter, Space | დღის არჩევა: ის ხაზში ჩაიწერება |
| Esc | დახურვა, ხაზი ისე რჩება, როგორც იყო |

დაწკაპუნება დღეზე მას ირჩევს; დაწკაპუნება ისარზე ან მაუსის ბორბალი თვეს ცვლის.

## იხილეთ აგრეთვე

- [`DateButton` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
