<!-- source: 9e5d10a7bc22 -->
# GroupBox

Pojedyncza ramka z tytułem wokół powiązanych kontrolek, tak jak DOS Navigator rysował ramki w *Informacjach o
systemie*: widok w ramce z Turbo Vision z etykietą w górnym wierszu. Nigdy nie przejmuje klawiatury; przejmują ją
kontrolki w jego wnętrzu.

![Ramka grupy z tytułem Options wokół dwóch pól wyboru](../../en/widgets/shots/group-box.svg)

## W znacznikach

Dzieci umieszcza się we współrzędnych samej ramki; ramka zajmuje zewnętrzny wiersz i kolumnę z każdej strony, więc
pierwsza wolna komórka to `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## W Pythonie

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `title` | `""` | Podpis na górnej krawędzi, dwie komórki od rogu, z odstępem po obu stronach; fragment `~A~` jest rysowany kolorem skrótu. Pusty: brak podpisu. |

| Właściwość stylu | Domyślnie | Co to jest |
|---|---|---|
| `border` | `single` | Znaki ramki: jeden z zestawów znaków ramek (`single`, `double`...). |

Jego części to `title` i `shortcut`, aby arkusz stylów mógł pokolorować podpis i jego wyróżnioną literę.

## Zobacz też

- [`GroupBox` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Arkusze stylów](../06-stylesheets.md)
