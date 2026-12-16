<!-- source: 420e7b47ef62 -->
# StackLayout

Кожны даччыны віджэт займае ўсю плошчу, адзін над адным. Парадак даччыных віджэтаў — гэта парадак у стосе: першы
малюецца першым. Сама кампаноўка нічога не малюе. Каб паказваць адзін пласт за раз, прывяжыце `visible` астатніх;
тут пераключальнікі выбіраюць, які спіс паказвае стос.

![Дыялог з двума пераключальнікамі над спісам: стос паказвае спіс, выбраны першым пераключальнікам](../../en/widgets/shots/stack-layout.svg)

## У разметцы

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## У Python

`bind` — гэта тое, у што кампілюецца радок разметкі накшталт `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Схаваны пласт выключаны з малявання і з парадку Tab, таму клавіятура трапляе толькі ў той, які паказаны.

## Уласцівасці

Уласных уласцівасцей кампаноўка не мае, а падказкі `basis` і `grow` яе даччыных віджэтаў ігнаруюцца: пласту няма
чаго прасіць. Кожны бачны даччыны віджэт атрымлівае ўвесь прамавугольнік кампаноўкі.

## Глядзіце таксама

- [`StackLayout` у даведніку па бібліятэцы](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), які паказвае па адной старонцы за ўкладкамі
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Рэактыўныя значэнні](../04-reactive.md)
