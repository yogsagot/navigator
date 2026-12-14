<!-- source: c05477d6bb32 -->
# Button

Markazlashtirilgan sarlavha va yarim blokli soyasi bor bosiladigan quti: DOS Navigator chizgan koʻrinishdagi Turbo
Vision dagi `TButton`. `►` va `◄` Enter bosadigan tugmani belgilaydi. Bosilganda u oʻzining `command` ini soʻraydi
yoki bosish hodisasini chiqaradi.

![Maydon yonida Browse tugmasi, ularning ostida OK va Cancel boʻlgan muloqot oynasi](../../en/widgets/shots/button.svg)

## Belgilashda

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

Tugma ikki qator balandlikda (yuzi va soyasi) va yuzidan bir ustun kengroq. `on_click:` -- bir qatorli ishlovchi;
bunday qator boʻlmasa, `id` si bor bola vidjetga bosish Python yarmiga `on_<id>_click` sifatida yetib boradi:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python da

<!-- shot: 56x12 -->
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

Bosish hodisasini chiqarish oʻrniga buyruqni bajaradigan tugma uni `command=` sifatida oladi: buyruq sinfi yoki
nusxasi, u tugma yoki menyu bandi soʻragandek soʻraladi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `text` | `""` | Sarlavha; bitta `~A~` boʻlagi uni bosadigan harfni belgilaydi. |
| `default` | `False` | Enter muloqot oynasining istalgan joyidan shu tugmani bosadimi. Har bir muloqot oynasida bittadan. |
| `command` | `None` | Bosilganda soʻraladigan buyruq sinfi yoki nusxasi; `None` boʻlsa, oʻrniga bosish hodisasi chiqariladi. |
| `flat` | `False` | Soyasiz chiziladi, yuzi butun toʻrtburchakni egallaydi: satr yonidagi kichik bir qatorli tugma. |
| `down` | `False` | Bosilgan holda chiziladimi: sichqoncha yoki Space ostida ushlab turilganda. |

## Hodisalar va tugmalar

| Hodisa | Qachon |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, uning Alt+harfi yoki bosish bilan bosilganda va unda `command` boʻlmaganda |

| Tugma | Nima qiladi |
|---|---|
| Enter, Space | Uni bosadi; Space qoʻyib yuborilganda bosadi |
| Alt+harf | Muloqot oynasining istalgan joyidan klaviaturani olib, bosadi |
| Left, Up, Right, Down | Klaviaturani qatordagi qoʻshni tugmaga oʻtkazadi |

Bosish sichqoncha tugmasi uning ustida qoʻyib yuborilganda sodir boʻladi. Uning maslahati uni bosadigan tugmalarni
aytadi.

## Shuningdek qarang

- [`Button` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md), [Hodisalar, buyruqlar va tugmalar](../05-events-commands-keys.md)
