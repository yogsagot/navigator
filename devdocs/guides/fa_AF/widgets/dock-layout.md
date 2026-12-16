<!-- source: c47ab470ac06 -->
# DockLayout

فرزندانی که به لبه‌ها چسبیده‌اند، و هر آنچه در میانه باقی مانده پر می‌شود. هر فرزند با راهنمایی سبک `dock` خود می‌گوید کجا، و با `basis` خود می‌گوید چه ضخامتی. خودش چیزی رسم نمی‌کند؛ این‌جا دو فهرست و دو خط متن را در یک کادر گفتگو نگه می‌دارد.

![کادر گفتگویی با یک خط چسبیده به بالا، یکی به پایین، یک فهرست در چپ و فهرستی که باقی را پر می‌کند](../../en/widgets/shots/dock-layout.svg)

## در نشانه‌گذاری

راهنمایی‌ها در بلوک `style:` فرزند می‌آیند. فرزندان لبه‌ای نوارهای خود را به ترتیبی که می‌آیند از آنچه باقی مانده می‌برند، پس نخستین `top` بالاترین است و یک `left` که پس از آن بیاید زیر آن آغاز می‌شود.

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

## در Python

همین راهنمایی‌ها با `merge_style` داده می‌شوند، به صورت یک نگاشت یا یک رشتهٔ اعلان:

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

## راهنمایی‌ها، خوانده از هر فرزند

| راهنمایی | پیش‌فرض | چیست |
|---|---|---|
| `dock` | `fill` | `top`، `bottom`، `left`، `right`، `fill` یا `none`. |
| `basis` | `0` | ضخامت فرزند در برابر لبه‌اش: ردیف‌ها برای `top` و `bottom`، ستون‌ها برای `left` و `right`. |

- هر فرزند `fill` **همان** مستطیل باقی‌مانده را می‌گیرد، پس چند تا از آن‌ها لایه‌اند و آن‌که دیرتر آمده روی پیشین رسم می‌شود؛ آن‌ها پس از همهٔ لبه‌ها جای می‌گیرند، هر جا که میان فرزندان آمده باشند.
- `none` هندسهٔ فرزند را دست نمی‌زند: برای چیزی که روی باقی شناور است.
- فرزند پنهان نواری نمی‌گیرد، و دیگران جای آن را می‌گیرند.

چیدمان ویژگی‌ای از خودش ندارد.

## همچنین ببینید

- [`DockLayout` در مرجع کتابخانه](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md)، [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md#چیدمانها)
