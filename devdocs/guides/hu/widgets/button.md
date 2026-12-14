<!-- source: c05477d6bb32 -->
# Button

Lenyomható doboz középre igazított felirattal és félblokkos árnyékkal: a Turbo Vision `TButton`-ja, ahogy a DOS
Navigator rajzolja. A `►` és a `◄` jelöli azt a gombot, amelyet az Enter megnyomna. Megnyomva a `command`-ját kéri, vagy
kattintást bocsát ki.

![Egy párbeszédablak Browse gombbal egy mező mellett, az OK és a Cancel fölött](../../en/widgets/shots/button.svg)

## A jelölőnyelvben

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

Egy gomb két sor magas (az előlapja és az árnyéka), és egy oszloppal szélesebb az előlapjánál. Az `on_click:` egysoros
kezelő; ilyen sor nélkül egy `id`-vel rendelkező gyermekre való kattintás `on_<id>_click`-ként jut el a Python-félhez:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Pythonban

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

Az a gomb, amely kattintás kibocsátása helyett parancsot futtat, `command=`-ként kapja meg: parancsosztályt vagy
-példányt, amelyet úgy kér, ahogy egy billentyű vagy egy menüpont kérné.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `text` | `""` | A felirat, egyetlen `~A~` szakasszal, amely a gombot megnyomó betűt jelöli. |
| `default` | `False` | Az Enter a párbeszédablak bármely pontjáról ezt a gombot nyomja-e meg. Párbeszédablakonként egy. |
| `command` | `None` | Megnyomáskor kérendő parancsosztály vagy -példány; `None` esetén helyette kattintást bocsát ki. |
| `flat` | `False` | Árnyék nélkül rajzolva, az előlap kitölti a téglalapot: kis, egysoros gomb egy sor mellett. |
| `down` | `False` | Lenyomva rajzolódik-e: az egér vagy a Space alatt tartva. |

## Események és billentyűk

| Esemény | Mikor |
|---|---|
| `ClickEvent` (`on_click`) | Megnyomja az Enter, a Space, az Alt+betűje vagy egy kattintás, és nincs `command`-ja |

| Billentyű | Mit csinál |
|---|---|
| Enter, Space | Megnyomja; a Space felengedéskor kattint |
| Alt+betű | Megkapja a billentyűzetet és megnyomja, a párbeszédablak bármely pontjáról |
| Left, Up, Right, Down | A billentyűzet a sor szomszédos gombjára kerül |

A kattintás akkor jön, amikor az egérgombot fölötte engedik fel. A tippje megnevezi a billentyűket, amelyek megnyomják.

## Lásd még

- [`Button` a könyvtári referenciában](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md), [Események, parancsok és billentyűk](../05-events-commands-keys.md)
