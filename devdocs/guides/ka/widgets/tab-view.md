<!-- source: 3fe14bd186e9 -->
# TabView

გვერდები ჩანართების რიგის უკან, ერთდროულად ერთი გვერდი ჩანს: დიალოგი, რომელიც პარამეტრების რამდენიმე ჯგუფს შეიცავს. ყოველი შვილი გვერდია და მისი ჩანართის წარწერა გვერდის `title`-ია. `TabPage` ის გვერდია, რომელიც მეტი არაფერია: სათაურიანი კონტეინერი, რომლის მართვის ელემენტები დიალოგის id-ებს ინარჩუნებენ.

![დიალოგი სამი ჩანართით, ჩანს მისი გვერდი General](../../en/widgets/shots/tab-view.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

გვერდის პირველი სტრიქონი ჩანართების საბაზისო ხაზია: მისი მართვის ელემენტები `y: 1`-დან ან ქვემოთ განალაგეთ, როგორც დიალოგში, რომლის პირველი სტრიქონიც მისი ჩარჩოა. ყოველი id დიალოგისაა, რომელ გვერდზეც არ უნდა იყოს (`dialog.temp.value`).

## Python-ში

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

ნებისმიერი ვიჯეტი შეიძლება იყოს გვერდი: საკუთარი კომპონენტი `title` თვისებით ისევე კარგად მუშაობს, როგორც `TabPage`. გვერდები `tabs.select(index)`-ით შეცვალეთ და არასოდეს `current`-ის მინიჭებით: `select` დანარჩენებსაც მალავს და კლავიატურასაც გადააქვს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `current` | `0` | ნაჩვენები გვერდის ინდექსი. შეცვალეთ `select()`-ით. |
| `side` | `"top"` | `top`: ჩარჩოიანი ჩანართები გვერდის ზემოთ; `left`: ჩანართების სვეტი მის გვერდით; `simple`: შიშველი წარწერები ხაზის ზემოთ. |
| `tooltips` | `[]` | ყოველი ჩანართის მინიშნება (tooltip), გვერდებთან თანმიმდევრულად. |
| `joins_frame` | `False` | დევს თუ არა ზოლის ბოლოები მშობლის ჩარჩოზე და ხვდება მას T-ს ფორმის შეერთებებით. |
| `TabPage.title` | `""` | წარწერა გვერდის ჩანართზე. |

სტილის თვისებები: `border` (`single`) ჩანართებისა და საბაზისო ხაზისთვის; ნაწილები `::tab`, `::selected`, `::arrow` და `::current`.

| მეთოდი | რას აკეთებს |
|---|---|
| `select(index)` | აჩვენებს მხოლოდ *index* გვერდს და კლავიატურას მას აძლევს |
| `pages` | გვერდები, ჩანართების რიგით |
| `page_of(widget)` | გვერდი, რომელზეც ვიჯეტია |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | შემდეგი ან წინა გვერდი, გვერდის ნებისმიერი ადგილიდან (აგრეთვე Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | იგივე, თუ ისინი კლავიატურის მქონე მართვის ელემენტს არ სჭირდება |
| Left, Right, Home, End | როცა კლავიატურა ზოლზეა: სხვა ჩანართი |
| Tab | ზოლიდან გვერდზე, იქ, სადაც კლავიატურა მასზე ბოლოს იყო |

ზოლი დიალოგის Tab-ის რიგში ბოლოა, მისი ღილაკების შემდეგ. ჩანართზე დაწკაპუნება მას ირჩევს; ჩანართები, რომლებიც არ ეტევა, `←`-სა და `→`-ს შორის გადაიხვევა.

## იხილეთ აგრეთვე

- [`TabView` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
