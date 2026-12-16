<!-- source: a743ccc0260b -->
# Modal

Qutiyeke sabît, li navendê, bi çarçove ku hemû têketinê digire heta ku tê girtin: çarçove, sernav û îkona girtinê ya
ku her [Dialog](dialog.md) heye, bê bişkojk û bersiv. Wê ji bo qutiyeke ku tiştekî nîşan dide û bi kodê tê rakirin bi
kar bîne, wek "ji kerema xwe bisekine"; ji bo her tiştê ku dipirse `Dialog`-ekê bi kar bîne.

![Qutiyeke modal ku dibêje pelrêçekê dixwîne](../../en/widgets/shots/modal.svg)

## Di nîşankirinê de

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

Mezinahî bi `modal_width` û `modal_height` ve girêdayî ye, û qutî li navendê ye: wan bide, qet ne `width` û `height`,
an na gava qutî tê nîşandan, ew li tevahiya ekranê tê kişandin.

## Di Python-ê de

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modal `execute()`-a wê tune: wê bi `overlay()`-a sepanê derxe û bi `close()` rake. Dema ew li ser e, bişkojk û
tikandinên li derveyî wê nagihîjin tiştekî, û gava tê girtin fokus vedigere cihê ku lê bû.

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `title` | `""` | Li navenda qeraxa jorîn, bi valahiyekê li her alî. |
| `modal_width`, `modal_height` | `50`, `10` | Mezinahiya ku dixwaze; ew li navendê ye. |
| `closable` | `True` | Gelo quncika `[■]` tê xêz kirin û tikandina li ser wê qutiyê digire. |
| `first_focus` | `None` | Kontrola ku klavye pêşî diçe ser, an ya yekem di rêza Tab-ê de. |
| `help_topic` | `""` | F1 çi nîşan dide dema klavye li vir e. |

Taybetmendiyên şêwazê: `border` (bi awayê standard `double`) û beşên `::title` û `::icon`. Modal siyekê davêje.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Alt+tîp | Wê kontrolê çalak dike ku sernava wê ew tîp bi `~` nîşan dide |

Tab û Esc yên [Dialog](dialog.md)-ê ne; modaleke tazî wan ji kontrolên xwe re dihêle.

## Binêre jî

- [`Modal` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
