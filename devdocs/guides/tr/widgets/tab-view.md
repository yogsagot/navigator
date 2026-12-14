<!-- source: 3fe14bd186e9 -->
# TabView

Bir sekme satırının arkasındaki sayfalar, bir seferde biri gösterilir: birkaç ayar grubunu tutan bir iletişim kutusu
için. Her alt öğe bir sayfadır ve sekmesinin başlığı sayfanın `title`'ıdır. `TabPage` bundan fazlası olmayan
sayfadır: denetim öğeleri iletişim kutusunun kimliklerini koruyan, başlıklı bir kapsayıcı.

![Üç sekmeli, General sayfası görünen bir iletişim kutusu](../../en/widgets/shots/tab-view.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Bir sayfanın ilk satırı sekmelerin taban çizgisidir: denetim öğelerini, ilk satırı çerçevesi olan bir iletişim
kutusundaki gibi `y: 1`'den ya da daha aşağıdan başlayarak yerleştirin. Her kimlik, hangi sayfada olursa olsun
iletişim kutusunundur (`dialog.temp.value`).

## Python'da

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Herhangi bir widget sayfa olabilir: `title` özelliği olan kendi bileşeniniz de bir `TabPage` kadar iyi çalışır.
Sayfaları `tabs.select(index)` ile değiştirin, asla `current`'a atama yaparak değil: `select` ayrıca diğerlerini
gizler ve klavyeyi taşır.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `current` | `0` | Gösterilen sayfanın indeksi. `select()` ile değiştirin. |
| `side` | `"top"` | `top`: sayfanın üzerinde kutulu sekmeler; `left`: yanında bir sekme sütunu; `simple`: bir çizginin üzerinde yalın başlıklar. |
| `tooltips` | `[]` | Her sekmenin araç ipucu (tooltip), sayfalarla aynı sırada. |
| `joins_frame` | `False` | Şeridin uçlarının üst öğenin çerçevesi üzerinde durup onunla T bağlantılarıyla birleşip birleşmediği. |
| `TabPage.title` | `""` | Sayfanın sekmesindeki başlık. |

Stil özellikleri: sekmeler ve taban çizgisi için `border` (`single`); parçalar `::tab`, `::selected`, `::arrow` ve
`::current`.

| Metot | Ne yapar |
|---|---|
| `select(index)` | Yalnızca *index* sayfasını gösterir ve klavyeyi ona verir |
| `pages` | Sayfalar, sekme sırasıyla |
| `page_of(widget)` | Bir widget'ın bulunduğu sayfa |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Bir sayfanın herhangi bir yerinden sonraki ya da önceki sayfa (Ctrl+Tab, Ctrl+Shift+Tab da) |
| PgDn, PgUp | Aynısı, klavyenin bulunduğu denetim öğesi onları almıyorsa |
| Left, Right, Home, End | Klavye şeritteyken: başka bir sekme |
| Tab | Şeritten sayfaya, klavyenin sayfada en son bulunduğu yere |

Şerit, iletişim kutusunun Tab sırasında düğmelerinden sonra en sona gelir. Bir sekmeye tıklama onu seçer; sığmayan
sekmeler `←` ile `→` arasında kaydırılır.

## Ayrıca bakınız

- [`TabView`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
