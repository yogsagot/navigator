<!-- source: c5561b764015 -->
# HorizontalLayout

Даччыныя віджэты побач, злева направа, кожны вышынёй з кампаноўку. Кампаноўка сама вылічае шырыню кожнага даччынага віджэта, таму яны не атрымліваюць `x`, `width` або `anchors`: кожны просіць месца падказкамі стылю `basis` і `grow`. Кампаноўка сама нічога не малюе.

![Радок пошуку: подпіс, радок уводу, які займае астатняе, і кнопка](../../en/widgets/shots/horizontal-layout.svg)

## У разметцы

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Расцягніце дыялог, і расце толькі радок уводу. Даччыны віджэт, які нічога не кажа, мае `grow: 1` і дзеліць астатняе пароўну з суседзямі. Правіла табліцы стыляў кажа гэта адразу для цэлага класа: `Dialog Button { basis: 10; grow: 0 }`.

Кожны даччыны віджэт вышынёй з кампаноўку. Радок вышынёй у адзін, таму кнопка `flat`: цені кнопкі патрэбны другі радок.

## У Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

На ўжо створаным віджэце `merge_style({"basis": 10, "grow": 0})` дадае падказкі да таго, што ў яго ёсць.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `spacing` | `0` | Пустыя клеткі паміж двума бачнымі даччынымі віджэтамі. |
| `justify` | `"start"` | `start`, `center` або `end`: дзе стаяць даччыныя віджэты, калі ніводзін з іх не расце і яны не запаўняюць радок. |

Кожны даччыны віджэт нясе дзве падказкі стылю, якія чытае кампаноўка:

| Падказка | Па змаўчанні | Што гэта |
|---|---|---|
| `basis` | `0` | Клеткі, якія просіць даччыны віджэт; выдзяляюцца першымі, па парадку. |
| `grow` | `1` | Яго вага ў тым, што застаецца пасля выдзялення ўсіх `basis`; `0` пакідае яго памерам з `basis`. |

Схаваны даччыны віджэт не атрымлівае ні месца, ні прамежку. Змена стылю або хаванне даччынага віджэта зноў размяшчае астатнія.

## Глядзіце таксама

- [`HorizontalLayout` у даведніку па бібліятэцы](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md#кампаноўкі)
