<!-- source: 4c2eabd8dc21 -->
# Toast

Ötəri söz: nəyinsə baş verdiyini, məsələn, arxa fonda köçürmənin bitdiyini deyən, bir neçə saniyədən sonra və ya
klikləyəndə öz-özünə gedən kiçik çərçivəli qutu (toast bildirişi). O, heç vaxt klaviaturanı götürmür və heç bir
cavab gözləmir; bunun üçün [Dialog](dialog.md) istifadə edin.

![Ekranın sağ aşağı küncündə 12 files copied yazan, Copy başlıqlı bildiriş](../../en/widgets/shots/toast.svg)

## Nişanlamada

Bildiriş nəsə baş verəndə yaradılır, buna görə də elan edilmir, emaledicidən göstərilir. Pəncərə yenə də ona öz
yerini verə bilər:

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

`seconds: 0.0` elan edilmiş bildirişi həmişəlik saxlayır. Öz-özünə gedən bildiriş ağacdan çıxarılardı və
nişanlamanın növbəti dəfə göstərəcəyi heç nə qalmazdı.

## Python-da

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

Onu üzərində göründüyü vidcetə, adətən kökə əlavə edin: `app.root.add(toast)`. Onun hündürlüyü və eni
mənimsədilmir, bağlanır, əks halda kökün yerləşməsi onu ekran boyda edər; ölçü dəyişdikdə küncdə qalsın deyə `x` və
`y`-ni də bağlayın. O, `seconds`-ı ağaca qoşulduğu andan sayır və vaxt keçəndə və ya ona klikləyəndə özünü çıxarır;
bundan xəbər tutmaq, məsələn, bildirişlər yığınını sıxlaşdırmaq üçün `gone`-a çağırıla bilən obyekt verin:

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

`dismiss()` onu dərhal götürür.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `text` | `""` | Dediyi, bir sətirdə. |
| `title` | `""` | Yuxarı kənarda, pəncərənin başlığı kimi. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Nə qədər görünür; kliklənənə qədər üçün `0.0` və ya daha az. Kəsr ədəd: `seconds=0` rədd edilir. |
| `natural_width` | hesablanır | Nə enində olmaq istədiyi: hər tərəfində boşluq və çərçivə ilə mətn, və ya başlığın yeri. |
| `gone` | `None` | Bildiriş getdikdən sonra onunla çağırılır. |

Hündürlüyü 3 sətirdir. Onun üzərində sol klik onu bağlayır. Rəngləri üslub cədvəlindəki `Toast` qaydasınındır,
Navigator-un mövzularında ipucununkudur.

## Həmçinin baxın

- [`Toast` kitabxana arayışında](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), öz-özünə gəlib-gedən digər qutu
- Cavab gözləyən mesaj üçün [Dialog](dialog.md)
