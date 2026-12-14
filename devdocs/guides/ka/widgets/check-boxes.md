<!-- source: ab11515117ab -->
# CheckBoxes

ერთმანეთისგან დამოუკიდებელი ჩართვა/გამორთვის ალმების სვეტი: Turbo Vision-ის `TCheckBoxes`. მისი `value` ერთი რიცხვია,
თითო ბიტი თითო პუნქტზე, ასე რომ სამი ალამი, რომელთაგან პირველი და ბოლოა მონიშნული, იკითხება როგორც `0b101`. ეს არის
[Cluster](cluster.md), ისევე როგორც [RadioButtons](radio-buttons.md).

![სამი ალამი დიალოგში: პირველი და ბოლო მონიშნულია, შუა — შერეულ მდგომარეობაში](../../en/widgets/shots/check-boxes.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

მონიშვნები Python-იდან, რიცხვის სახით მიეცით: `dialog.options.value = 0b101`.

## Python-ში

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

უკან წაიკითხეთ ბიტით ან წარწერით:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` ალამს `[?]`-ად აჩვენებს, არც ჩართულად და არც გამორთულად: ერთი დიალოგი რამდენიმე ობიექტზე, რომლებიც
ერთმანეთს არ ემთხვევა. ასეთი ბიტი `value`-ში გამორთულია. დაჭერა მას ჩართულზე გადაიყვანს; `tristate`-ის ბიტი კი
კვლავ შეიძლება დაბრუნდეს `[?]`-ზე.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `[]` | წარწერები, თითოეული არასავალდებულო `~A~` ასოთი. |
| `value` | `0` | მონიშნული ალმები, ბიტი *i* პუნქტისთვის *i*. |
| `mixed` | `0` | ალმები, რომლებიც `[?]`-ად ჩანს. |
| `tristate` | `0` | ალმები, რომლებსაც დაჭერა შეიძლება დააბრუნოს `[?]`-ზე. |
| `sel` | `0` | პუნქტი, რომელზეც კლავიატურაა; მისი გადაადგილება არაფერს მონიშნავს. |
| `enable_mask` | `-1` | პუნქტები, რომელთა შეცვლაც შეიძლება, თითო ბიტი; მოხსნილი ბიტი პუნქტს ნაცრისფერს ხდის. |
| `tooltips` | `[]` | თითოეული პუნქტის მინიშნება (tooltip), `items`-თან თანმიმდევრობით. |
| `checked` | | მონიშნული წარწერები `~` ნიშნების გარეშე (მხოლოდ წასაკითხად). |

`height`-ზე მეტი სტრიქონი შემდეგ სვეტში გრძელდება. ნიშნები აპლიკაციის `--marks`-ს მიჰყვება (`[X]`, `[■]`...), ან
სტილის თვისებას `look`.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down, Home, End | პუნქტებს შორის გადაადგილება |
| Left, Right | შემდეგი სვეტი, როცა რამდენიმეა |
| Space | პუნქტის მონიშვნა ან მონიშვნის მოხსნა |
| Alt+ასო, ასო | იმ პუნქტის მონიშვნა ან მოხსნა, რომლის წარწერაშიც ეს ასოა გამოყოფილი |

დაწკაპუნება მაჩვენებლის ქვეშ მყოფ პუნქტს მონიშნავს.

## იხილეთ აგრეთვე

- [`CheckBoxes` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
