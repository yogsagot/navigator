<!-- source: c47ab470ac06 -->
# DockLayout

Деца прикачена уз ивице, а оно што преостане у средини се испуњава. Свако дете наговештајем стила `dock` каже где,
а својим `basis` колико је дебело. Сам распоред ништа не исцртава; овде у дијалогу држи два списка и два реда
текста.

![Дијалог са редом прикаченим горе, једним доле, списком лево и списком који испуњава остатак](../../en/widgets/shots/dock-layout.svg)

## У означавању

Наговештаји иду у блок `style:` детета. Деца уз ивице одсецају своје траке од онога што преостаје редом којим
долазе, па је први `top` највиши, а `left` после њега почиње испод њега.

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

## У Python-у

Исти наговештаји се дају помоћу `merge_style`, као пресликавање или као ниска декларација:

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

## Наговештаји, прочитани са сваког детета

| Наговештај | Подразумевано | Шта је |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` или `none`. |
| `basis` | `0` | Дебљина детета уз његову ивицу: редови за `top` и `bottom`, колоне за `left` и `right`. |

- Свако дете `fill` добија **исти** преостали правоугаоник, па је више њих распоређено у слојеве, каснији исцртан
  преко ранијег; постављају се после свих ивица, ма где се налазили међу децом.
- `none` не дира геометрију детета: за нешто што лебди изнад осталог.
- Скривено дете не добија траку, а остала заузимају његов простор.

Распоред нема сопствених својстава.

## Видети такође

- [`DockLayout` у референтном приручнику библиотеке](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md#распореди)
