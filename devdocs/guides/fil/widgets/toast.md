<!-- source: 4c2eabd8dc21 -->
# Toast

Isang dumaraang salita: isang maliit na kahon na may frame na nagsasabing may nangyari, na natapos ang isang kopya sa
background, at kusang nawawala pagkalipas ng ilang segundo o sa pag-click. Hindi nito kailanman kinukuha ang keyboard
at hindi naghihintay ng sagot; para doon, gumamit ng [Dialog](dialog.md).

![Isang toast na may pamagat na Copy na nagsasabing 12 files copied, sa kanang ibaba ng screen](../../en/widgets/shots/toast.svg)

## Sa markup

Ginagawa ang toast kapag may nangyari, kaya inilalabas ito mula sa isang handler sa halip na ideklara. Maaari pa ring
bigyan ito ng isang window ng sariling lugar:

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

Pinananatili ng `seconds: 0.0` ang isang idineklarang toast nang permanente. Ang isang kusang nawala ay aalisin sa
tree, at wala nang maipapakita ang markup sa susunod.

## Sa Python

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

Idagdag ito sa widget na pinagpapatungan nito, kadalasan ang root: `app.root.add(toast)`. Bina-bind ang taas at lapad
nito, hindi ina-assign, o gagawin itong kasinlaki ng screen ng layout ng root; i-bind din ang `x` at `y` para manatili
ito sa isang sulok sa pagbabago ng laki. Binibilang nito ang kanyang `seconds` mula nang ma-mount ito, at inaalis ang
sarili kapag lumipas na ang mga iyon o kapag na-click ito; bigyan ang `gone` ng isang callable para malaman ito, upang
isara ang puwang sa isang patong ng mga toast:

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

Inaalis kaagad ng `dismiss()` ang isa.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `text` | `""` | Ang sinasabi nito, sa isang linya. |
| `title` | `""` | Sa itaas na gilid, gaya ng pamagat ng window. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Gaano katagal ito nakalabas; `0.0` o mas mababa para hanggang ma-click. Isang float: tinatanggihan ang `seconds=0`. |
| `natural_width` | computed | Gaano kalapad ang gusto nito: ang teksto na may space at frame sa magkabilang panig, o ang puwang ng pamagat. |
| `gone` | `None` | Tinatawag kasama ang toast kapag nawala na ito. |

3 hilera ang taas nito. Inaalis ito ng left click dito. Ang mga kulay nito ay sa patakarang `Toast` sa stylesheet, sa
tooltip sa mga tema ng Navigator.

## Tingnan din

- [`Toast` sa sanggunian ng library](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), ang isa pang kahong kusang dumarating at nawawala
- [Dialog](dialog.md) para sa mensaheng naghihintay ng sagot
