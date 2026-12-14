<!-- source: a743ccc0260b -->
# Modal

Bağlanana qədər bütün girişi özündə saxlayan sabit, mərkəzləşdirilmiş, çərçivəli qutu: hər [Dialog](dialog.md)-un çərçivəsi, başlığı və bağlama ikonu, düymələr və cavab olmadan. Bir şey göstərən və kodla götürülən qutu üçün, məsələn "lütfən gözləyin" üçün istifadə edin; nəsə soruşan hər şey üçün `Dialog` işlədin.

![Qovluğu oxuduğunu bildirən modal qutu](../../en/widgets/shots/modal.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Ölçü `modal_width` və `modal_height`-ə bağlanıb, qutu isə mərkəzləşdirilir: `width` və `height`-i deyil, bunları təyin edin, əks halda qutu göstəriləndə bütün ekrana dartılır.

## Python-da

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalın `execute()`-u yoxdur: onu tətbiqin `overlay()`-i ilə ekrana çıxarın və `close()` ilə götürün. O açıq olduqca onun xaricindəki düymələr və kliklər heç yerə çatmır, bağlananda isə fokus olduğu yerə qayıdır.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `title` | `""` | Yuxarı kənarda mərkəzdə, hər tərəfində bir boşluq. |
| `modal_width`, `modal_height` | `50`, `10` | İstədiyi ölçü; mərkəzləşdirilir. |
| `closable` | `True` | `[■]` küncünün çəkilib-çəkilmədiyi və ona klikin qutunu bağlayıb-bağlamadığı. |
| `first_focus` | `None` | Klaviaturanın ilk getdiyi idarəetmə elementi, yoxsa keçid sırasında birincisi. |
| `help_topic` | `""` | Klaviatura burada olarkən F1-in göstərdiyi. |

Üslub xassələri: `border` (standart olaraq `double`) və `::title` və `::icon` hissələri. Modal kölgə salır.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Alt+hərf | Başlığı həmin hərfi `~` ilə işarələyən idarəetmə elementini aktivləşdirir |

Tab və Esc [Dialog](dialog.md)-a aiddir; sadə modal onları öz idarəetmə elementlərinə buraxır.

## Həmçinin baxın

- [`Modal` kitabxana arayışında](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
