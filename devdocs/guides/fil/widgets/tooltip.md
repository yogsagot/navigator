<!-- source: 9c2100ae9b4a -->
# Tooltip

Ang kahon kung saan ipinapakita ang `tooltip` ng isang widget: naglalabas ang navkit ng isa sa tabi ng pointer ng mouse
kapag nakapatong na ang mouse sa isang widget na may tooltip, at inaalis ito sa susunod na input. Ipinapakita ng
Shift+F11 ang tooltip ng kinaroroonan ng keyboard, para sa terminal na hindi nag-uulat ng nakapatong na pointer at
para sa sinumang hindi gumagamit ng mouse. Ikaw ang nagbibigay ng teksto; ang application ang gumagawa ng kahon.

![Isang dialog box na nasa pangalawang check box nito ang focus, ipinapakita sa ilalim nito ang tooltip nito](../../en/widgets/shots/tooltip.svg)

## Sa markup

Property ng bawat widget ang `tooltip`, kaya iisang linya ito saanman idineklara ang widget:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Tumatanggap ang isang cluster ng isang tooltip bawat item (`tooltips`); ang item na walang tooltip ay nagpapakita ng
sariling `tooltip` ng cluster. Ang widget na walang tooltip ay nagpapakita ng sinasabi ng pinakamalapit na ancestor na
mayroon nito.

## Sa Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Ang larawan ay ang Shift+F11 na pinindot sa pangalawang check box: ganoon din ang ginagawa ng
`app.show_focus_tooltip()` mula sa code. Ang widget na gumuguhit ng ilang bagay ay sumasagot ayon sa lugar, sa
pag-override sa `tooltip_at(x, y)`, at sinasabi kung nasaan ang keyboard sa mga iyon gamit ang `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Mga key sa tooltip

Ipinapakita ang simpleng string gaya ng dati, kasama ang mga tilde, kaya hindi kailanman kailangang i-escape ang isang
path. Para maihiwalay ang isang key sa kulay na `key` ng tooltip, buuin ang teksto gamit ang `with_keys`, na ginagawa
itong `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Mga property

| Sa anumang widget | Ano ito |
|---|---|
| `tooltip` | Ang ipinapakita kapag nakapatong dito ang mouse; `""` para sa wala. |
| `tooltip_passes` | Kung, kapag walang sarili, hinahayaan nitong sumagot ang mga ancestor nito. `False` sa scroll bar ng isang listahan. |
| `tooltip_at(x, y)` | Ang tooltip sa isang punto sa sariling coordinates nito: `tooltip`, maliban kung na-override. |
| `tooltip_anchor()` | Kung nasaan ang keyboard dito, para sa Shift+F11: ang cursor ng teksto, kung hindi ay ang sulok. |

| Sa application | Ano ito |
|---|---|
| `tooltip_delay` | Ilang millisecond nakapatong ang pointer bago lumabas ang kahon. |
| `show_focus_tooltip()` | Ipinapakita ngayon ang tooltip ng keyboard; `False` kung saan walang tooltip. |

Ang widget na `Tooltip` mismo ay may `text` (isang linya bawat `\n`) at `anchor`, ang cell ng pointer. Inilalagay
nito ang sarili isang cell sa ibaba at kanan ng anchor, o sa kaliwa o itaas nito kung lalampas ito sa gilid, at
binabalot ang mga linyang mas malapad kaysa sa screen. Kinukulayan ng part nitong `::key` ang mga key na pinangalanan
sa `Markup`.

## Tingnan din

- [`Tooltip` sa sanggunian ng library](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), isang kahong kusang nawawala
- [Widget](widget.md), kung saan idineklara ang `tooltip`
