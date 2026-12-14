<!-- source: a743ccc0260b -->
# Modal

Isang nakapirmi, nasa gitna, at may frame na kahon na humahawak ng lahat ng input hanggang magsara ito: ang frame, pamagat at icon ng pagsasara na mayroon ang bawat [Dialog](dialog.md), nang walang mga button at sagot. Gamitin ito para sa kahong nagpapakita ng isang bagay at inaalis ng code, gaya ng "pakihintay"; gumamit ng `Dialog` para sa anumang nagtatanong.

![Isang modal na kahon na nagsasabing nagbabasa ito ng isang directory](../../en/widgets/shots/modal.svg)

## Sa markup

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

Naka-bind ang laki sa `modal_width` at `modal_height`, at nasa gitna ang kahon: itakda ang mga iyon, hindi kailanman ang `width` at `height`, kung hindi ay hinihila ang kahon sa buong screen kapag ipinakita.

## Sa Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Walang `execute()` ang modal: ilabas ito gamit ang `overlay()` ng application at alisin gamit ang `close()`. Walang naaabot ang mga key at click sa labas nito habang nakalabas ito, at bumabalik ang focus sa dati nitong kinaroroonan kapag nagsara ito.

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `title` | `""` | Nasa gitna ng itaas na gilid, may espasyo sa magkabilang panig. |
| `modal_width`, `modal_height` | `50`, `10` | Ang laking hinihingi nito; nasa gitna ito. |
| `closable` | `True` | Kung ipinipinta ang sulok na `[■]` at isinasara ng click dito ang kahon. |
| `first_focus` | `None` | Ang control na unang pinupuntahan ng keyboard, o ang una sa tab order. |
| `help_topic` | `""` | Ang ipinapakita ng F1 habang narito ang keyboard. |

Mga style property: `border` (`double` bilang default) at ang mga part na `::title` at `::icon`. May anino ang modal.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Alt+letter | Pinapagana ang control na ang caption ay nagmamarka ng titik na iyon gamit ang `~` |

Ang Tab at Esc ay sa isang [Dialog](dialog.md); iniiwan ng payak na modal ang mga ito sa mga control nito.

## Tingnan din

- [`Modal` sa sanggunian ng library](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
