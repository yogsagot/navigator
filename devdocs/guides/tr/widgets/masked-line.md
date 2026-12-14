<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rakamlarının sabit yerleri olan bir satır: bir tarih, bir saat, bir dosya kipi. Ayraçlar satırın parçasıdır ve üzerlerine yazılamaz; yalnızca bir rakam, bir rakamlık bir yere girer. Altta bir [InputLine](input-line.md) vardır; bu yüzden bir giriş satırının duracağı yerde durur.

![Bir iletişim kutusunda iki maskeli satır: bir tarih ve sekizlik bir dosya kipi](../../en/widgets/shots/masked-line.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` biçimdir: `9` bir rakamın yeri, `A` 12 saatlik bir saatin `am`/`pm` değerindeki `a` ya da `p` için bir yer; geri kalan her şey kendisi olarak çizilir ve üzerinden atlanır. `mask_for("%d-%m-%Y")` (aynı modülde) bir `strftime` biçiminden bir maske türetir.

## Python'da

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value`, ayraçlar dahil bütün metindir. Boş bir satır bir rakam girene dek boş kalır; ondan sonra boş bir yer bir boşluk karakteridir. Bu yüzden `value`'yu bir tarih olarak okumadan önce denetleyin.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `mask` | `""` | Biçim: `9` bir rakamın yeri, `A` bir `am`/`pm` yeri, geri kalanı olduğu gibi yazılır. |
| `base` | `10` | Bir yerin hangi rakamları aldığı, `0`'dan `base - 1`'e; bir dosya kipi için sekiz. |
| `page_keys` | `True` | PgUp ve PgDn'nin yeri onar onar adımlatıp adımlatmadığı; kapalıysa dışarıya iletilirler. |
| `value` | `""` | Metin, [InputLine](input-line.md)'ınki gibi. |

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Bir rakam | Metin imlecinin (caret) altındaki yerin üzerine yazar; metin imleci sonrakine geçer |
| `a`, `p` | Metin imleci nerede olursa olsun `am`/`pm` yerini ayarlar |
| Left, Right, Home, End | Yerler arasında gezinir |
| Up, Down | Metin imlecinin altındaki sayıyı o yerin değeri kadar adımlatır; elde taşır ve başa sarar |
| PgUp, PgDn | Bunun on katı kadar adımlatır |
| Delete, Backspace | Metin imlecinin altındaki yeri boşaltır; Backspace ardından bir geri gider |
| Alt+Down | Bir [DateField](date-field.md) ya da [TimeField](time-field.md) içinde, düğmesinin seçicisini açar |

Diğer her tuş, harfler ve yapıştırmalar dahil, reddedilir; iletişim kutusunun kendi tuşları dışında.

## Ayrıca bakınız

- [`MaskedLine`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
