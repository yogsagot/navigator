<!-- source: c5da391243bf -->
# InputLine

Metin imleci (caret) olan, düzenlenebilir tek satır metin: Turbo Vision'ın `TInputLine`'ı. Genellikle bir iletişim
kutusunda durur, çoğu zaman bir başlık ve bir geçmiş düğmesi ekleyen bir [Field](field.md) içinde.

![Bir iletişim kutusunda "readme.txt" tutan bir giriş satırı](../../en/widgets/shots/input-line.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` başlangıç değeriyle doldurulur, asla bağlanmaz: widget onu her tuş vuruşunda atar. Başlangıç metnini
Python'dan (`dialog.new_name.value = "readme.txt"`) ya da bir kurucu anahtar sözcüğü olarak verin.

## Python'da

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Metni `accept()` içinden ya da iletişim kutusu yanıt verdikten sonra geri okuyun: `name.value`.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `value` | `""` | Metin. Başlangıç değeriyle doldurulur, asla bağlanmaz. |
| `max_length` | `0` | Kabul ettiği en uzun metin; sınır yoksa `0`. |
| `password` | `False` | Her karakteri `*` olarak gösterir ve hiçbir parçasını kopyalamaz. |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Left, Right, Home, End | Metin imlecini taşır; Ctrl+Left/Right sözcük sözcük; Shift ile seçer |
| Backspace, Delete | Bir karakteri ya da seçimi siler |
| Ctrl+Insert, Ctrl+C | Seçimi kopyalar |
| Shift+Insert, Ctrl+V | Yapıştırır |
| Down | Satırın geçmişi varsa geçmişi açar |

Basmak metin imlecini işaretçinin altına koyar, sürüklemek seçer, çift tıklama bir sözcüğü seçer.

## Ayrıca bakınız

- [`InputLine`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
