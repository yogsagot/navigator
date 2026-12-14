<!-- source: c47ab470ac06 -->
# DockLayout

Chetlarga biriktirilgan bola vidjetlar va oʻrtada qolgan joyni toʻldiradigan vidjet. Har bir bola vidjet qayerga
biriktirilishini `dock` uslub maslahati bilan, qalinligini esa `basis` i bilan aytadi. Uning oʻzi hech narsa
chizmaydi; bu yerda u muloqot oynasida ikkita roʻyxat va ikki qator matnni saqlaydi.

![Muloqot oynasi: tepaga bir satr, pastga bir satr biriktirilgan, chapda roʻyxat, qolgan joyni boshqa roʻyxat toʻldiradi](../../en/widgets/shots/dock-layout.svg)

## Belgilashda

Maslahatlar bola vidjetning `style:` blokiga yoziladi. Chetdagi bola vidjetlar qolgan joydan oʻz tasmalarini kelish
tartibida kesib oladi, shuning uchun birinchi `top` eng tepada boʻladi, undan keyin kelgan `left` esa uning ostidan
boshlanadi.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python da

Xuddi shu maslahatlar `merge_style` bilan, lugʻat (mapping) yoki eʼlonlar satri koʻrinishida beriladi:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Har bir bola vidjetdan oʻqiladigan maslahatlar

| Maslahat | Standart | Nima u |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` yoki `none`. |
| `basis` | `0` | Bola vidjetning oʻz cheti boʻylab qalinligi: `top` va `bottom` uchun qatorlar, `left` va `right` uchun ustunlar. |

- Har bir `fill` bola vidjet qolgan **bir xil** toʻrtburchakni oladi, shuning uchun ulardan bir nechtasi qatlamlar
  boʻladi, keyingisi oldingisi ustidan chiziladi; ular bola vidjetlar orasida qayerda kelishidan qatʼi nazar, barcha
  chetdagilardan keyin joylashtiriladi.
- `none` bola vidjetning geometriyasiga tegmaydi: qolganlari ustida suzib turadigan narsa uchun.
- Yashirin bola vidjet tasma olmaydi, uning joyini boshqalari egallaydi.

Joylashuvning oʻz xususiyatlari yoʻq.

## Shuningdek qarang

- [`DockLayout` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md#joylashuvlar)
