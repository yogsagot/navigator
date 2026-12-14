<!-- source: ca0c83f4b971 -->
# StaticText

ტექსტის ბლოკი, რომელიც სტრიქონებზე გადაიტანება და არასოდეს იღებს კლავიატურას: Turbo Vision-ის `TStaticText`.
დიალოგის საკუთარი სიტყვები მასში იწერება. წარწერა, რომელიც მართვის ელემენტს ეკუთვნის და მას ფოკუსს აძლევს, ამის
ნაცვლად [Label](label.md)-ია.

![სტატიკური ტექსტი დიალოგში: გადატანილი აბზაცი და ცენტრში მოთავსებული სტრიქონი](../../en/widgets/shots/static-text.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` ერთი სტრიქონის სიმაღლისაა, თუ სხვას არ იტყვის: გადატანილ ტექსტს `height` მიეცით.

## Python-ში

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

ნათქვამი `text`-ის მინიჭებით შეცვალეთ; ის ხელახლა იხატება.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `text` | `""` | ტექსტი. შეიძლება შეიცავდეს ახალ სტრიქონებს და ერთ `~A~` ნაწილს, რომელიც სწრაფი ღილაკის ფერით იხატება. |
| `align` | `"left"` | `left`, `center` ან `right`, თითოეული სტრიქონისთვის ცალ-ცალკე. |
| `wrap` | `False` | ვიჯეტზე გრძელ სტრიქონს შემდეგზე გადაიტანს; გამორთულისას სტრიქონი იჭრება. |
| `links` | `False` | ტექსტში არსებულ `http://` ან `https://` მისამართს წერს ჰიპერბმულად, რომლის გახსნაც ტერმინალს შეუძლია. |

## იხილეთ აგრეთვე

- [`StaticText` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
