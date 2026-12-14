<!-- source: 4c2eabd8dc21 -->
# Toast

Oʻtkinchi soʻz: biror narsa sodir boʻlganini, masalan, fonda nusxalash tugaganini aytadigan va bir necha soniyadan
keyin yoki bosilganda oʻzi yoʻqoladigan kichik ramkali quti. U hech qachon klaviaturani olmaydi va hech qanday javob
kutmaydi; buning uchun [Dialog](dialog.md) dan foydalaning.

![Ekranning pastki oʻng burchagidagi «12 files copied» deyayotgan Copy sarlavhali toast xabarnomasi](../../en/widgets/shots/toast.svg)

## Belgilashda

Toast xabarnomasi biror narsa sodir boʻlganda yaratiladi, shuning uchun u eʼlon qilinmaydi, balki ishlovchidan
chiqariladi. Shunga qaramay, oyna unga oʻz joyini berishi mumkin:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` eʼlon qilingan xabarnomani butunlay saqlab qoladi. Oʻzi yoʻqolgan xabarnoma daraxtdan olib
tashlanardi va belgilashda keyingi safar koʻrsatadigan hech narsa qolmasdi.

## Python da

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Uni u ustida koʻrinadigan vidjetga, odatda ildiz vidjetga qoʻshing: `app.root.add(toast)`. Uning balandligi va
kengligi qiymat berilmaydi, bogʻlanadi, aks holda ildiz vidjet joylashuvi uni ekrandek katta qiladi; oʻlcham
oʻzgarganda ham burchakda qolishi uchun `x` va `y` ni ham bogʻlang. U `seconds` ni oʻrnatilgan paytidan boshlab
sanaydi va ular oʻtganda yoki unga bosilganda oʻzini olib tashlaydi; bu haqda bilish uchun, masalan, xabarnomalar
toʻplamini zichlash uchun, `gone` ga chaqiriladigan obyekt bering:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` xabarnomani darhol olib tashlaydi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `text` | `""` | U aytadigan narsa, bitta satrda. |
| `title` | `""` | Yuqori chetda, oyna sarlavhasi kabi. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | U qancha vaqt turadi; bosilguncha turishi uchun `0.0` yoki undan kam. Haqiqiy son: `seconds=0` rad etiladi. |
| `natural_width` | hisoblanadigan | U qanday kenglikda boʻlishni xohlaydi: ikki tomonida boʻshliq va ramka bilan matn yoki sarlavha uchun joy. |
| `gone` | `None` | Xabarnoma yoʻqolgach, u bilan chaqiriladi. |

Uning balandligi 3 qator. Uni sichqonchaning chap tugmasi bilan bosish uni yopadi. Uning ranglari uslublar
jadvalidagi `Toast` qoidasiniki, Navigator mavzularida esa maslahatniki.

## Shuningdek qarang

- [`Toast` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), oʻzi paydo boʻlib, oʻzi yoʻqoladigan boshqa quti
- Javob kutadigan xabar uchun [Dialog](dialog.md)
