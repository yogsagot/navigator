<!-- source: c05477d6bb32 -->
# Button

Mərkəzləşdirilmiş başlığı və yarım blokdan kölgəsi olan, basıla bilən qutu: Turbo Vision-un `TButton`-u, DOS Navigator onu necə çəkirsə elə. `►` və `◄` Enter-in basacağı düyməni göstərir. Basılanda o, öz `command`-ını istəyir və ya klik hadisəsi göndərir.

![Sahənin yanında Browse düyməsi, altında OK və Cancel olan dialoq](../../en/widgets/shots/button.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Düymə iki sətir hündürlüyündədir (üzü və kölgəsi) və üzündən bir sütun enlidir. `on_click:` bir sətirlik emaledicidir; belə sətir olmadıqda `id`-si olan uşaq elementə klik Python yarısına `on_<id>_click` kimi çatır:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-da

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Klik göndərmək əvəzinə əmr işə salan düymə onu `command=` kimi alır: əmr sinfi və ya nümunəsi; düymə onu bir düymə təyinatı və ya menyu bəndi istədiyi kimi istəyir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `text` | `""` | Başlıq; içindəki bir `~A~` hissəsi onu basan hərfi göstərir. |
| `default` | `False` | Enter-in bu düyməni dialoqun istənilən yerindən basıb-basmadığı. Dialoqda biri olur. |
| `command` | `None` | Basılanda istənilən əmr sinfi və ya nümunəsi; `None` olduqda əvəzinə klik göndərilir. |
| `flat` | `False` | Kölgəsiz, üzü bütün düzbucaqlını dolduraraq çəkilir: sətrin yanında kiçik, bir sətirlik düymə. |
| `down` | `False` | Basılmış çəkilib-çəkilmədiyi: siçanın və ya Space-in altında saxlanılır. |

## Hadisələr və düymələr

| Hadisə | Nə vaxt |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, öz Alt+hərfi və ya klik ilə basılanda, `command`-ı olmadıqda |

| Düymə | Nə edir |
|---|---|
| Enter, Space | Basır; Space buraxılanda klikləyir |
| Alt+hərf | Dialoqun istənilən yerindən klaviaturanı götürür və basır |
| Left, Up, Right, Down | Klaviaturanı sıradakı qonşu düyməyə keçirir |

Klik siçan düyməsi onun üzərində buraxılanda gəlir. Onun ipucu onu basan düymələri adlandırır.

## Həmçinin baxın

- [`Button` kitabxana arayışında](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md), [Hadisələr, əmrlər və düymələr](../05-events-commands-keys.md)
