<!-- source: 420e7b47ef62 -->
# StackLayout

ყოველი შვილი მთელ ფართობზე, ერთი მეორის თავზე. შვილების რიგი განსაზღვრავს, როგორ ლაგდებიან ისინი ერთმანეთზე: პირველი პირველი იხატება. თავად ის არაფერს ხატავს. ერთდროულად ერთი ფენა აჩვენეთ, დანარჩენების `visible`-ის მიბმით; აქ გადამრთველები ირჩევენ, რომელ სიას აჩვენებს სტეკი.

![დიალოგური ფანჯარა ორი გადამრთველით სიის ზემოთ: სტეკი აჩვენებს სიას, რომელსაც პირველი გადამრთველი ირჩევს](../../en/widgets/shots/stack-layout.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Python-ში

`bind` არის ის, რადაც კომპილირდება მარკირების ისეთი სტრიქონი, როგორიცაა `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

დამალული ფენა ხატვის მიღმა და ტაბულაციის რიგის მიღმა რჩება, ასე რომ, კლავიატურა მხოლოდ ნაჩვენებს აღწევს.

## თვისებები

განლაგებას საკუთარი თვისებები არ აქვს, და მისი შვილების მინიშნებები `basis` და `grow` იგნორირდება: ფენას წილი არ აქვს, რომ მოითხოვოს. ყოველ ხილულ შვილს განლაგების მთელი მართკუთხედი ეძლევა.

## იხილეთ აგრეთვე

- [`StackLayout` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), რომელიც ჩანართების მიღმა ერთდროულად ერთ გვერდს აჩვენებს
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [რეაქტიული მნიშვნელობები](../04-reactive.md)
