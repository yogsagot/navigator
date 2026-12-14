<!-- source: c47ab470ac06 -->
# DockLayout

Kenarlara yerleştirilmiş (dock) alt öğeler ve ortada kalan her şeyin doldurulması. Her alt öğe nereye gideceğini
`dock` stil ipucuyla, ne kalınlıkta olacağını `basis` ile söyler. Kendisi hiçbir şey çizmez; burada bir iletişim
kutusunda iki liste ve iki satır metin tutuyor.

![Üstte yerleştirilmiş bir satır, altta bir satır, solda bir liste ve kalanı dolduran bir liste olan bir iletişim kutusu](../../en/widgets/shots/dock-layout.svg)

## İşaretleme dilinde

İpuçları alt öğenin `style:` bloğuna yazılır. Kenar alt öğeleri şeritlerini geliş sırasıyla kalan alandan keser;
böylece ilk `top` en üsttekidir ve ondan sonra gelen bir `left` onun altından başlar.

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

## Python'da

Aynı ipuçları bir eşleme ya da bir bildirim dizgesiyle `merge_style` üzerinden verilir:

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

## Her alt öğeden okunan ipuçları

| İpucu | Varsayılan | Nedir |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ya da `none`. |
| `basis` | `0` | Alt öğenin kenarına karşı kalınlığı: `top` ve `bottom` için satır, `left` ve `right` için sütun. |

- Her `fill` alt öğesi **aynı** artan dikdörtgeni alır; böylece birkaçı katman olur, sonraki öncekinin üzerine
  çizilir; alt öğeler arasında nerede gelirlerse gelsinler, her kenardan sonra yerleştirilirler.
- `none`, alt öğenin geometrisine dokunmaz: kalanın üzerinde yüzen bir şey için.
- Gizli bir alt öğe şerit almaz ve diğerleri onun yerini alır.

Yerleşimin kendine ait özellikleri yoktur.

## Ayrıca bakınız

- [`DockLayout`, kütüphane başvurusunda](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md#yerleşimler)
