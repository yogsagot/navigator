<!-- source: 9c2100ae9b4a -->
# Tooltip

ყუთი, რომელშიც ვიჯეტის `tooltip` ჩანს: navkit მას მაჩვენებლის გვერდით აჩენს, როცა მაუსი გაჩერდა ვიჯეტზე, რომელსაც
ის აქვს, და მომდევნო შეყვანისას აქრობს. Shift+F11 აჩვენებს იმის მინიშნებას (tooltip), სადაც კლავიატურაა: ტერმინალისთვის,
რომელიც გაჩერებულ მაჩვენებელს არ აცნობებს, და მისთვის, ვინც მაუსს არ წვდება. ტექსტს თქვენ იძლევით; ყუთს
აპლიკაცია ქმნის.

![დიალოგი, რომელშიც მეორე ალამი ფოკუსშია და მისი მინიშნება ქვემოთ ჩანს](../../en/widgets/shots/tooltip.svg)

## მარკირებაში

`tooltip` ყოველი ვიჯეტის თვისებაა, ამიტომ ეს ერთი სტრიქონია ყველგან, სადაც ვიჯეტი გამოცხადებულია:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

კლასტერი თითო პუნქტზე ერთ მინიშნებას იღებს (`tooltips`); პუნქტი, რომელსაც ის არ აქვს, კლასტერის საკუთარ
`tooltip`-ს აჩვენებს. ვიჯეტი მინიშნების გარეშე აჩვენებს იმას, რასაც ამბობს უახლოესი წინაპარი, რომელსაც ის აქვს.

## Python-ში

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

სურათზე Shift+F11-ია დაჭერილი მეორე ალამზე: `app.show_focus_tooltip()` იგივეს კოდიდან აკეთებს. ვიჯეტი, რომელიც
რამდენიმე რამეს ხატავს, ადგილის მიხედვით პასუხობს, `tooltip_at(x, y)`-ს გადაფარვით, და `tooltip_anchor()`-ით
ამბობს, სად არის მათ შორის კლავიატურა:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## ღილაკები მინიშნებაში

ჩვეულებრივი სტრიქონი ისე ჩანს, როგორიც არის, ტილდებიანად, ასე რომ ბილიკს ეკრანირება არასოდეს სჭირდება. ღილაკის
მინიშნების `key` ფერით გამოსაყოფად ტექსტი `with_keys`-ით ააგეთ, რომელიც მას `Markup`-ად აქცევს:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## თვისებები

| ნებისმიერ ვიჯეტზე | რა არის |
|---|---|
| `tooltip` | რას აჩვენებს მასზე გაჩერებული მაუსი; `""` — არაფერს. |
| `tooltip_passes` | საკუთარის არქონისას აძლევს თუ არა წინაპრებს პასუხის უფლებას. სიის გადახვევის ზოლზე `False`. |
| `tooltip_at(x, y)` | მინიშნება წერტილში, მის საკუთარ კოორდინატებში: `tooltip`, თუ გადაფარული არ არის. |
| `tooltip_anchor()` | სად არის მასში კლავიატურა, Shift+F11-ისთვის: ტექსტის კურსორი, სხვა შემთხვევაში კუთხე. |

| აპლიკაციაზე | რა არის |
|---|---|
| `tooltip_delay` | მილიწამები, რამდენ ხანს უნდა გაჩერდეს მაჩვენებელი, სანამ ყუთი გამოჩნდება. |
| `show_focus_tooltip()` | კლავიატურის მინიშნებას ახლავე აჩვენებს; `False`, სადაც ის არ არის. |

თავად ვიჯეტს `Tooltip` აქვს `text` (თითო სტრიქონი `\n`-ით) და `anchor`, მაჩვენებლის უჯრა. ის თავს ათავსებს
anchor-იდან ერთი უჯრით ქვემოთ და მარჯვნივ, ან მისგან მარცხნივ ან ზემოთ, სადაც სხვაგვარად კიდეს გადასცდებოდა, და
ეკრანზე განიერ სტრიქონებს გადაიტანს. მისი ნაწილი `::key` `Markup`-ში დასახელებულ ღილაკებს ღებავს.

## იხილეთ აგრეთვე

- [`Tooltip` ბიბლიოთეკის ცნობარში](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), ყუთი, რომელიც თავისით ქრება
- [Widget](widget.md), სადაც `tooltip` არის გამოცხადებული
