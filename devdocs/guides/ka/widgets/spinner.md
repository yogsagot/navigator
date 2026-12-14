<!-- source: b45439e2b546 -->
# Spinner

ერთი უჯრა, რომელიც ბრუნავს, სანამ მუშაობა მიმდინარეობს: იმ მუშაობისთვის, რომლის დასასრულის თქმაც შეუძლებელია, რომ ყუთი წარწერით *Reading file* გაჭედილ პროგრამას არ ჰგავდეს. ის თავისით მიიწევს წინ, ყოველ `interval` მილიწამში, სანამ ეკრანზეა.

![ყუთი, რომელიც ფაილს კითხულობს, შეტყობინების გვერდით მბრუნავი სპინერით](../../en/widgets/shots/spinner.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python-ში

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

ის ბრუნვას იწყებს, როცა მიმაგრდება, და ჩერდება, როცა მოიხსნება: ხელით არაფრის დაწყება ან შეჩერება არ არის საჭირო. დააყენეთ `interval` `0`-ზე, რომ გააჩეროთ, ან დამალეთ (`visible`), როცა მუშაობა დასრულდება.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `interval` | `100` | მილიწამები კადრებს შორის; `0` ან ნაკლები მას აჩერებს. |
| `frame` | `0` | რომელი კადრი ჩანს; ის უსასრულოდ იზრდება, უჯრა კი მას ნაკრების სიგრძის მოდულით აჩვენებს. |

| სტილის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `frames` | `auto` | სიმბოლოები, რომლებშიც ის ბრუნავს: `auto` და `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ან `ascii`. |

მისი საკუთარი მნიშვნელობები შექმნის შემდეგ ენიჭება (`spinner.interval = 0`) და საკვანძო არგუმენტებად არ გადაეცემა.

## იხილეთ აგრეთვე

- [`Spinner` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) მუშაობისთვის, რომლის ხანგრძლივობაც ცნობილია
- [Timer](timer.md), რომელიც იმავე საათზე მუშაობს
