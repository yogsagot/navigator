<!-- source: 78e589ee2582 -->
# ProgressBar

ზოლი, რომელიც სამუშაოს შესრულებასთან ერთად ივსება: `value` `total`-იდან, დახატული DOS Navigator-ის საზომის
სიმბოლოებით, `█` შესრულებული ნაწილისთვის და `▒` დანარჩენისთვის. მისი სიგრძე ისეთია, როგორსაც იტყვის ის, ვინც მას
ათავსებს; პროცენტი ან რაოდენობა მის გვერდით თქვენ დასაწერია.

![ფაილების კოპირების დიალოგი: მისი ზოლი ორი მეხუთედით სავსეა, ქვემოთ 40%](../../en/widgets/shots/progress-bar.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` და `total` მიაბით იმას, რაც სამუშაოს ითვლის; ზოლი ხელახლა იხატება, როცა რომელიმე იცვლება.

## Python-ში

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

ნაკადზე შესრულებული სამუშაო შედეგს ჩვეულებრივ ველებში წერს; ისინი `value`-ში ციკლზე გადაიტანეთ (ტაიმერით ან
გაგზავნილი მოვლენით), არასოდეს თავად ნაკადიდან.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `value` | `0` | რამდენად წაიწია სამუშაომ. |
| `total` | `0` | სადამდე მიდის. `0` ან ნაკლები ნიშნავს სამუშაოს, რომელშიც არაფერია, და შესრულებულად ჩანს. |
| `fraction` | გამოთვლადი | რამდენია შესრულებული, 0-დან 1-მდე. |
| `percent` | გამოთვლადი | მთელი პროცენტი, ქვემოთ დამრგვალებული: 100 მხოლოდ დასრულებისას. |

| სტილის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `chars` | `dos` | სიმბოლოები: `dos` (`█▒`) ან `ascii` (`#.`). |
| ნაწილი `::done` | ვიჯეტის სტილი | შესრულებული ნაწილი, რათა სტილების ცხრილმა ის დანარჩენისგან განსხვავებულად შეღებოს. |

მისი სიმაღლე ნაგულისხმევად ერთი სტრიქონია. საკუთარი `tooltip`-ის გარეშე, მასზე გაჩერებული მაუსი ზუსტად აჩვენებს,
რამდენია შესრულებული, რამდენიდან და რამდენი რჩება.

## იხილეთ აგრეთვე

- [`ProgressBar` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) სამუშაოსთვის, რომლის დასასრულის თქმაც შეუძლებელია
- [მოვლენების ციკლი](../02-event-loop.md) ნაკადიდან შეტყობინებისთვის
