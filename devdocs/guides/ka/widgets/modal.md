<!-- source: a743ccc0260b -->
# Modal

ფიქსირებული, ცენტრში მოთავსებული, ჩარჩოში ჩასმული ყუთი, რომელიც დახურვამდე მთელ შეყვანას იკავებს: ჩარჩო, სათაური და დახურვის ხატულა, რომელიც ყველა [Dialog](dialog.md)-ს აქვს, ღილაკებისა და პასუხის გარეშე. გამოიყენეთ ის ყუთისთვის, რომელიც რაღაცას აჩვენებს და კოდით იხურება, მაგალითად „გთხოვთ, მოიცადოთ“; ყველაფრისთვის, რაც რამეს კითხულობს, გამოიყენეთ `Dialog`.

![მოდალური ყუთი, რომელიც ამბობს, რომ საქაღალდეს კითხულობს](../../en/widgets/shots/modal.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

ზომა მიბმულია `modal_width`-სა და `modal_height`-ზე, და ყუთი ცენტრშია: მიუთითეთ ისინი და არასოდეს `width` და `height`, თორემ ჩვენებისას ყუთი მთელ ეკრანზე გაიწელება.

## Python-ში

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

მოდალურ ყუთს `execute()` არ აქვს: გამოაჩინეთ ის აპლიკაციის `overlay()`-ით და მოხსენით `close()`-ით. სანამ ის ჩანს, მის გარეთ ღილაკები და დაწკაპუნებები ვერაფერს აღწევს, დახურვისას კი ფოკუსი იქ ბრუნდება, სადაც იყო.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `title` | `""` | ზედა კიდეზე ცენტრში, ორივე მხარეს ჰარით. |
| `modal_width`, `modal_height` | `50`, `10` | ზომა, რომელსაც ითხოვს; ის ცენტრშია. |
| `closable` | `True` | იხატება თუ არა კუთხე `[■]` და ხურავს თუ არა ყუთს მასზე დაწკაპუნება. |
| `first_focus` | `None` | მართვის ელემენტი, რომელზეც კლავიატურა პირველად გადადის, ან ტაბულაციის რიგში პირველი. |
| `help_topic` | `""` | რას აჩვენებს F1, სანამ კლავიატურა აქ არის. |

სტილის თვისებები: `border` (ნაგულისხმევად `double`) და ნაწილები `::title` და `::icon`. მოდალური ყუთი ჩრდილს აგდებს.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Alt+ასო | ააქტიურებს მართვის ელემენტს, რომლის წარწერაც ამ ასოს `~`-ით აღნიშნავს |

Tab და Esc [Dialog](dialog.md)-ს ეკუთვნის; შიშველი მოდალური ყუთი მათ თავის მართვის ელემენტებს უტოვებს.

## იხილეთ აგრეთვე

- [`Modal` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
