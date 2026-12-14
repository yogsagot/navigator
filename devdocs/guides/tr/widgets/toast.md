<!-- source: 4c2eabd8dc21 -->
# Toast

Gelip geçen bir söz: bir şeyin olduğunu (arka plandaki bir kopyalamanın bittiğini) söyleyen ve birkaç saniye sonra ya da bir tıklamayla kendiliğinden giden küçük, çerçeveli bir kutu. Bu bildirim (toast) klavyeyi hiçbir zaman almaz ve yanıt beklemez; bunun için bir [Dialog](dialog.md) kullanın.

![Ekranın sağ altında, Copy başlıklı ve 12 files copied diyen bir bildirim](../../en/widgets/shots/toast.svg)

## İşaretleme dilinde

Bir bildirim bir şey olduğunda yapılır; bu yüzden bildirilmez, bir işleyiciden ekrana konur. Yine de bir pencere ona kendine ait bir yer verebilir:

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

`seconds: 0.0` bildirilmiş bir bildirimi kalıcı olarak tutar. Kendiliğinden giden bir bildirim ağaçtan kaldırılırdı ve işaretlemenin bir dahaki sefere gösterecek hiçbir şeyi kalmazdı.

## Python'da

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

Onu üzerinde gösterildiği widget'a, genellikle köke ekleyin: `app.root.add(toast)`. Yüksekliği ve genişliği atanmaz, bağlanır; yoksa kökün yerleşimi onu ekran kadar büyütür. Yeniden boyutlandırmada bir köşede kalması için `x` ve `y`'yi de bağlayın. `seconds` süresini ağaca takıldığı (mount) andan itibaren sayar ve süre dolduğunda ya da tıklandığında kendini kaldırır; bundan haberdar olmak, örneğin üst üste dizilmiş bildirimlerin arasını kapatmak için `gone`'a bir çağrılabilir verin:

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

`dismiss()` birini hemen kaldırır.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `text` | `""` | Söylediği, tek satırda. |
| `title` | `""` | Bir pencerenin başlığı gibi üst kenarda. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Ne kadar süre ekranda kaldığı; tıklanana dek kalması için `0.0` ya da daha az. Bir float: `seconds=0` reddedilir. |
| `natural_width` | hesaplanan | Ne kadar geniş olmak istediği: iki yanında bir boşluk ve çerçeveyle metin ya da başlığın gerektirdiği yer. |
| `gone` | `None` | Bildirim gittiğinde, bildirimle çağrılır. |

Yüksekliği 3 satırdır. Üzerine bir sol tıklama onu kapatır. Renkleri stil sayfasındaki `Toast` kuralınınkilerdir; Navigator'ın temalarında araç ipucununkiler.

## Ayrıca bakınız

- [`Toast`, kütüphane başvurusunda](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), kendiliğinden gelip giden öteki kutu
- Yanıt bekleyen bir ileti için [Dialog](dialog.md)
