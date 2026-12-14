<!-- source: 9c2100ae9b4a -->
# Tooltip

Bir widget'ın `tooltip`'inin gösterildiği kutu: fare, araç ipucu (tooltip) olan bir widget'ın üzerinde beklediğinde navkit işaretçinin yanına bir tane koyar ve sonraki girdide kaldırır. Shift+F11, bekleyen bir işaretçi bildirmeyen bir terminal için ve fareye uzanmayan herkes için, klavyenin bulunduğu yerin araç ipucunu gösterir. Metni siz verirsiniz; kutuyu uygulama yapar.

![İkinci onay kutusu odaklanmış bir iletişim kutusu; araç ipucu altında gösteriliyor](../../en/widgets/shots/tooltip.svg)

## İşaretleme dilinde

`tooltip` her widget'ın bir özelliğidir; bu yüzden widget nerede bildirilirse bildirilsin tek bir satırdır:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Bir küme (cluster) her öğe için bir araç ipucu alır (`tooltips`); ipucu olmayan bir öğe kümenin kendi `tooltip`'ini gösterir. Araç ipucu olmayan bir widget, ipucu olan en yakın atasının söylediğini gösterir.

## Python'da

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Resim, ikinci onay kutusunda basılmış Shift+F11'dir: `app.show_focus_tooltip()` aynısını koddan yapar. Birkaç şey çizen bir widget yere göre yanıt verir, `tooltip_at(x, y)`'yi geçersiz kılar ve klavyenin bunlar arasında nerede olduğunu `tooltip_anchor()` ile söyler:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Araç ipucundaki tuşlar

Düz bir dizge olduğu gibi, tildeleriyle birlikte gösterilir; böylece bir yolun hiçbir zaman kaçışlanması gerekmez. Bir tuşu araç ipucunun `key` renginde ayırmak için metni, onu `Markup` yapan `with_keys` ile kurun:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Özellikler

| Her widget'ta | Nedir |
|---|---|
| `tooltip` | Fare üzerinde beklediğinde gösterilen; yoksa `""`. |
| `tooltip_passes` | Kendi ipucu yokken atalarının yanıt vermesine izin verip vermediği. Bir listenin kaydırma çubuğunda `False`. |
| `tooltip_at(x, y)` | Kendi koordinatlarındaki bir noktadaki araç ipucu: geçersiz kılınmadıkça `tooltip`. |
| `tooltip_anchor()` | Shift+F11 için klavyenin onun içinde nerede olduğu: metin imleci, yoksa köşe. |

| Uygulamada | Nedir |
|---|---|
| `tooltip_delay` | Kutu gösterilmeden önce işaretçinin beklediği milisaniye. |
| `show_focus_tooltip()` | Klavyenin araç ipucunu hemen gösterir; olmayan yerde `False`. |

`Tooltip` widget'ının kendisinin `text`'i (her `\n` bir satır) ve işaretçinin hücresi olan `anchor`'ı vardır. Kendini çapanın bir hücre altına ve sağına, kenarı aşacağı yerde ise soluna ya da üstüne yerleştirir ve ekrandan geniş satırları kaydırır. `::key` parçası `Markup` içinde adı geçen tuşları renklendirir.

## Ayrıca bakınız

- [`Tooltip`, kütüphane başvurusunda](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kendiliğinden giden bir kutu
- `tooltip`'in bildirildiği [Widget](widget.md)
