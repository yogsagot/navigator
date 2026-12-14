<!-- source: c05477d6bb32 -->
# Button

დაჭერადი ყუთი ცენტრში მოთავსებული წარწერით და ნახევარბლოკიანი ჩრდილით: Turbo Vision-ის `TButton`, ისე, როგორც მას DOS Navigator ხატავს. `►` და `◄` აღნიშნავს ღილაკს, რომელსაც Enter დააჭერდა. დაჭერისას ის ითხოვს თავის ბრძანებას, `command`, ან დაწკაპუნების მოვლენას აგზავნის.

![დიალოგური ფანჯარა, რომელშიც ველის გვერდით ღილაკი Browse დგას, ღილაკების OK და Cancel ზემოთ](../../en/widgets/shots/button.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

ღილაკი ორი სტრიქონის სიმაღლისაა (მისი ზედაპირი და მისი ჩრდილი) და თავის ზედაპირზე ერთი სვეტით უფრო განიერია. `on_click:` ერთსტრიქონიანი დამმუშავებელია; ასეთი სტრიქონის გარეშე დაწკაპუნება შვილზე, რომელსაც `id` აქვს, Python-ის ნახევარს აღწევს, როგორც `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-ში

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

ღილაკი, რომელიც დაწკაპუნების მოვლენის გაგზავნის ნაცვლად ბრძანებას უშვებს, მას იღებს როგორც `command=`: ბრძანების კლასს ან ეგზემპლარს, რომელსაც ის ისევე ითხოვს, როგორც კლავიატურის ღილაკი ან მენიუს პუნქტი ითხოვდა.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით, რომელიც აღნიშნავს ასოს, რომლითაც ღილაკი ეჭირება. |
| `default` | `False` | აჭერს თუ არა Enter ამ ღილაკს დიალოგის ნებისმიერი ადგილიდან. თითო დიალოგში ერთი. |
| `command` | `None` | ბრძანების კლასი ან ეგზემპლარი, რომელსაც დაჭერისას ითხოვს; `None` ნიშნავს, რომ ამის ნაცვლად დაწკაპუნების მოვლენა იგზავნება. |
| `flat` | `False` | იხატება ჩრდილის გარეშე, ზედაპირი მთელ მართკუთხედს ავსებს: პატარა ერთსტრიქონიანი ღილაკი ხაზის გვერდით. |
| `down` | `False` | იხატება თუ არა დაჭერილად: როცა მასზე მაუსის ღილაკი ან Space არის დაჭერილი. |

## მოვლენები და ღილაკები

| მოვლენა | როდის |
|---|---|
| `ClickEvent` (`on_click`) | დაჭერილია ღილაკით Enter ან Space, თავისი Alt+ასოთი ან დაწკაპუნებით, და `command` არ აქვს |

| ღილაკი | რას აკეთებს |
|---|---|
| Enter, Space | აჭერს მას; Space დაწკაპუნებს, როცა მას აუშვებენ |
| Alt+ასო | კლავიატურას იღებს და აჭერს, დიალოგის ნებისმიერი ადგილიდან |
| Left, Up, Right, Down | კლავიატურა რიგის მეზობელ ღილაკზე გადადის |

დაწკაპუნება ხდება, როცა მაუსის ღილაკს მის თავზე აუშვებენ. მისი მინიშნება (tooltip) ასახელებს ღილაკებს, რომლებიც მას აჭერს.

## იხილეთ აგრეთვე

- [`Button` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md), [მოვლენები, ბრძანებები და ღილაკები](../05-events-commands-keys.md)
