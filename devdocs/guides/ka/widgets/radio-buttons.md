<!-- source: 6d035ea79436 -->
# RadioButtons

არჩევანის სვეტი, რომლიდანაც ზუსტად ერთია არჩეული: Turbo Vision-ის `TRadioButtons`. მისი `value` არჩეულის ინდექსია. [Cluster](cluster.md), ისევე როგორც [CheckBoxes](check-boxes.md).

![სამი გადამრთველი დიალოგში, არჩეულია მეორე](../../en/widgets/shots/radio-buttons.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python-ში

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

წაიკითხეთ პასუხი ინდექსის ან მისი წარწერის სახით:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | წარწერები, თითოეული არასავალდებულო `~A~` ასოთი. |
| `value` | `0` | არჩეული პუნქტის ინდექსი. |
| `sel` | `0` | პუნქტი, რომელზეც კლავიატურაა; აქ მისი გადაადგილება პუნქტსაც ირჩევს. |
| `enable_mask` | `-1` | პუნქტები, რომელთა არჩევაც შეიძლება, თითო ბიტი თითოეულზე; ჩამოყრილი ბიტი პუნქტს ნაცრისფრად აქცევს. |
| `tooltips` | `[]` | ყოველი პუნქტის მინიშნება (tooltip), `items`-თან თანმიმდევრულად. |
| `choice` | | არჩეული წარწერა, `~` ნიშნის გარეშე (მხოლოდ წასაკითხი). |

იმაზე მეტი სტრიქონი, რასაც `height` იტევს, მომდევნო სვეტში გრძელდება.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down, Home, End | გადაადგილება და იმ პუნქტის არჩევა, რომელზეც გადავიდა |
| Left, Right | შემდეგი სვეტი, როცა რამდენიმეა |
| Space | პუნქტის არჩევა |
| Alt+ასო, ასო | იმ პუნქტის არჩევა, რომლის წარწერაც მას გამოყოფს |

დაწკაპუნება მაჩვენებლის ქვეშ მყოფ პუნქტს ირჩევს.

## იხილეთ აგრეთვე

- [`RadioButtons` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
