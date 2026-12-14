<!-- source: ced21dbcbf18 -->
# ScrollBar

ზოლი ისრით თითოეულ ბოლოში და სლაიდერით (thumb), რომელიც აჩვენებს, სად დგას ხედი რაღაც თავისზე გრძელში: Turbo
Vision-ის `TScrollBar`. ის მაუსისთვისაა და კლავიატურას არასოდეს იღებს; ღილაკები მის გვერდით მდგომ ხედს ეკუთვნის.
[ListViewer](list-viewer.md)-ს ის უკვე აქვს; ეს გვერდი საკუთარი ხედისთვისაა.

![ვერტიკალური და ჰორიზონტალური გადახვევის ზოლი დიალოგში](../../en/widgets/shots/scroll-bar.svg)

## მარკირებაში

**გადახვევის ზოლი მოვლენას აგზავნის და თავად არ მოძრაობს.** დაწკაპუნება, გადათრევა ან მაუსის ბორბალი წარმოქმნის
`ScrollEvent`-ს, რომელსაც მოთხოვნილი მნიშვნელობა მოაქვს; მფლობელი წყვეტს და ზოლს (და მის ხედს) `value`-ს მინიჭებით
გადააადგილებს:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

მიბმული `value` (`value: parent.top`) ჩვეულებრივი ფორმაა: ამ შემთხვევაში დამმუშავებელი იმას გადააადგილებს, რაზეც
ის მიბმულია.

## Python-ში

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` იმავეს კოდიდან ითხოვს: მოვლენას აგზავნის და არაფერს გადააადგილებს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` ან `horizontal`. |
| `value` | `0` | სად იწყება ხედი, 0-დან `maximum`-მდე. |
| `maximum` | `0` | უდიდესი `value`. ნული: გადასახვევი არაფერია, სრული ღარი და სლაიდერის გარეშე. |
| `page` | `1` | რამდენით გადაადგილდება ღარზე დაწკაპუნებისას, და რა სიგრძით იხატება სლაიდერი. |
| `step` | `1` | რამდენით გადაადგილდება ისარზე დაწკაპუნებისას. |

| სტილის თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `chars` | ტერმინალისა | რომელი სიმბოლოებით იხატება ისრები, ღარი და სლაიდერი. |

მისი ნაწილებია `arrow` და `thumb`, რომ სტილების ცხრილმა ისინი ღარისგან განსხვავებულად შეღებოს.

## მოვლენები და მაუსი

| მოვლენა | რას ატარებს | როდის |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: სად ითხოვა მომხმარებელმა გადასვლა | დაწკაპუნება, სლაიდერის გადათრევა, მაუსის ბორბალი |

- ისარზე დაჭერა `step`-ით გადაადგილებს, ღარზე — `page`-ით, და ორივე მეორდება, სანამ მაუსის ღილაკი დაჭერილ ნაწილზე
  დაჭერილი რჩება.
- სლაიდერზე დაჭერა მას გადაათრევს: ზოლი მაუსს ღილაკის აშვებამდე იკავებს.
- მაუსის ბორბალი ყოველ ჩხაკუნზე სამი ბიჯით გადაადგილებს.

## იხილეთ აგრეთვე

- [`ScrollBar` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [მოვლენები, ბრძანებები და ღილაკები](../05-events-commands-keys.md)
