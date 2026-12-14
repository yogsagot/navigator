<!-- source: 5cc31465d886 -->
# ChoiceField

Egy felirat, egy [ChoiceLine](choice-line.md) és a választásait legördítő `▐↓▌` gomb egy sorban: olyan
[Field](field.md), amelynek értéke csak egy rögzített lista egyik eleme lehet. Csak jelölés, három elemből álló
`HorizontalLayout`.

![Két választómező egy párbeszédablakban, a tulajdonos „root”, a csoport „staff”](../../en/widgets/shots/choice-field.svg)

## A jelölőnyelvben

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Pythonban

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

A `value` és a `choices` a sor, illetve a gomb tulajdonságainak álnevei, így a hívónak soha nem kell belenyúlnia:
`dialog.owner.value`. Egy álnév csak azután éri el a célját, hogy a mező felépítette a gyermekeit, ezért a létrehozás
után állítsa be őket, ne konstruktor-kulcsszóargumentumként.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `label_text` | `""` | A felirat, egyetlen `~A~` betűvel, amely a sorra viszi a fókuszt. |
| `label_width` | `12` | A felirat által a sor előtt elfoglalt oszlopok. |
| `value` | `""` | A sor szövege: a `choices` egyike, vagy amivel feltöltötték. |
| `choices` | `[]` | Amit a gomb legördít. |
| `key` | `""` | Amit szerkeszt, név szerint, egy olyan oldal számára, amely feltölti és begyűjti a mezőit. |

Egy sor magas; ne írjon alá `height: 1`-et. A gyermekei a `caption`, az `entry` és a `history`.

## Billentyűk

Mint a [ChoiceLine](choice-line.md) billentyűi: a Tab, Shift+Tab, Esc, Up, Down és Alt+betű kivételével minden
billentyű legördíti a listát, a nyomtatható billentyűk keresnek benne. Az Alt és a felirat betűje a sorra viszi a
billentyűzetet.

## Lásd még

- [`ChoiceField` a könyvtári referenciában](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
