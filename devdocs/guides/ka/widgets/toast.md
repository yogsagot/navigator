<!-- source: 4c2eabd8dc21 -->
# Toast

წამიერი სიტყვა: პატარა ჩარჩოიანი ყუთი, რომელიც გეუბნებათ, რომ რაღაც მოხდა, მაგალითად, ფონზე კოპირება დასრულდა, და
რამდენიმე წამის შემდეგ ან დაწკაპუნებისას თავისით ქრება. ამომხტარი შეტყობინება (toast) არასოდეს იღებს კლავიატურას
და პასუხს არ ელოდება; ამისთვის [Dialog](dialog.md) გამოიყენეთ.

![ამომხტარი შეტყობინება სათაურით Copy და ტექსტით 12 files copied, ეკრანის ქვედა მარჯვენა კუთხეში](../../en/widgets/shots/toast.svg)

## მარკირებაში

ამომხტარი შეტყობინება მაშინ იქმნება, როცა რაღაც ხდება, ამიტომ მას დამმუშავებელი აჩენს და არა გამოცხადება.
ფანჯარას მაინც შეუძლია მისთვის საკუთარი ადგილი გამოყოს:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` გამოცხადებულ ამომხტარ შეტყობინებას სამუდამოდ ინახავს. ის, რომელიც თავისით გაქრებოდა, ხიდან
წაიშლებოდა და მარკირებას შემდეგ ჯერზე საჩვენებელი აღარაფერი დარჩებოდა.

## Python-ში

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

დაამატეთ ის იმ ვიჯეტს, რომლის ზემოთაც ჩანს, ჩვეულებრივ ძირეულს: `app.root.add(toast)`. მისი სიმაღლე და სიგანე
მიბმულია და არა მინიჭებული, თორემ ძირეული ვიჯეტის განლაგება მას ეკრანის ზომისას გახდის; `x` და `y` მიაბით, რომ
ზომის შეცვლისას კუთხეში დარჩეს. ის თავის `seconds`-ს მიმაგრების მომენტიდან ითვლის და თავს შლის, როცა ისინი გავა
ან როცა მასზე დააწკაპუნებენ; ამის შესატყობად `gone`-ს მიეცით გამოძახებადი ობიექტი (callable), მაგალითად, მათი
დასტის შესაკუმშად:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` მას მაშინვე აქრობს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `text` | `""` | რას ამბობს, ერთ სტრიქონზე. |
| `title` | `""` | ზედა კიდეზე, როგორც ფანჯრის სათაური. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | რამდენ ხანს რჩება; `0.0` ან ნაკლები — დაწკაპუნებამდე. float: `seconds=0` უარყოფილია. |
| `natural_width` | გამოთვლადი | რა სიგანისა სურს იყოს: ტექსტი ორივე მხარეს ჰარითა და ჩარჩოთი, ან სათაურისთვის საჭირო ადგილი. |
| `gone` | `None` | გამოიძახება ამომხტარი შეტყობინებით, როცა ის გაქრება. |

მისი სიმაღლე 3 სტრიქონია. მასზე მარცხენა ღილაკით დაწკაპუნება მას აქრობს. მისი ფერები სტილების ცხრილის `Toast` წესისაა,
Navigator-ის თემებში — მინიშნებისა.

## იხილეთ აგრეთვე

- [`Toast` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), მეორე ყუთი, რომელიც თავისით ჩნდება და ქრება
- [Dialog](dialog.md) შეტყობინებისთვის, რომელიც პასუხს ელოდება
