<!-- source: b45439e2b546 -->
# Spinner

Isang cell na umiikot habang may ginagawa: para sa gawaing hindi masasabi kung kailan matatapos, para hindi mukhang
nakabiting program ang isang kahong nagsasabing *Binabasa ang file*. Kusa itong umuusad, bawat `interval` na
millisecond, habang nasa screen ito.

![Isang kahong nagbabasa ng file, may spinner na umiikot sa tabi ng mensahe nito](../../en/widgets/shots/spinner.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Sa Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Nagsisimula itong umikot kapag na-mount ito at humihinto kapag inalis: walang sisimulan o ititigil nang mano-mano.
Itakda ang `interval` sa `0` para patigilin ito, o itago ito (`visible`) kapag tapos na ang gawain.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `interval` | `100` | Mga millisecond sa pagitan ng mga frame; pinapatigil ito ng `0` o mas mababa. |
| `frame` | `0` | Kung aling frame ang ipinapakita; walang-hanggan itong bumibilang pataas, ipinapakita ito ng cell modulo ng haba ng set. |

| Style property | Default | Ano ito |
|---|---|---|
| `frames` | `auto` | Ang mga character na iniikutan nito: `auto` at `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) o `ascii`. |

Ang sariling mga value nito ay ina-assign pagkatapos ng construction (`spinner.interval = 0`), hindi ipinapasa
bilang mga keyword.

## Tingnan din

- [`Spinner` sa sanggunian ng library](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) para sa gawaing alam ang haba
- [Timer](timer.md), na tumatakbo sa parehong orasan
