<!-- source: 5b7e60cc24ee -->
# ListViewer

Isang nag-i-scroll na listahan na may cursor, sa loob ng sarili nitong frame: ang `TListViewer` ng Turbo Vision.
Ito mismo ang nagpi-paint ng mga hilera nito, kaya ang isang hilera ay anumang value, hindi kailanman widget;
lumilitaw ang scroll bar sa kanang frame kapag mas mahaba na ang listahan kaysa sa mga hilera nito.
Mga listahan ng ganitong uri ang [TreeView](tree-view.md), [FileList](file-list.md) at [HistoryList](history-list.md).

![Isang listahan ng mga color scheme sa isang dialog box, nasa "nord" ang cursor](../../en/widgets/shots/list-viewer.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Sa dialog box, walang sariling frame ang listahan (`framed: False`), gaya ng sa DOS Navigator: sapat na ang frame
ng dialog box, at kinukuha ng scroll bar ang huling column. Sine-seed ang `items` at `cursor`, hindi kailanman
bina-bind: ang listahan mismo ang naggagalaw ng cursor, at pinapalitan ang listahan, hindi binabago sa lugar, para
ituring na nagbago (`schemes.items = [*schemes.items, "ember"]`).

## Sa Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

Ang `selected` ay ang item sa ilalim ng cursor (`schemes.selected == "nord"`), o `None` sa walang lamang listahan.

Ang sinasabi ng isang hilera, ang mga caption ng frame at ang ibig sabihin ng Enter ay mga method na ino-override:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang nakalista. Sine-seed, hindi kailanman bina-bind; palitan ito para baguhin. |
| `cursor` | `0` | Ang hilerang kinaroroonan ng cursor. Sine-seed, hindi kailanman bina-bind. |
| `scroll` | `0` | Ang unang hilerang ipinapakita; kusa nitong sinusundan ang cursor. |
| `header` | `0` | Mga linyang pinananatili sa ilalim ng itaas na frame, para sa mga heading ng column. |
| `framed` | `True` | Kung gumuguhit ang listahan ng sarili nitong frame; kapag naka-off, kinukuha ng scroll bar ang huling column. |
| `tooltips` | `[]` | Isang tooltip bawat item, sa pagkakasunod ng mga item. |
| `page_keys` | `True` | Kung naglilipat ng pahina ng listahan ang PgUp at PgDn; kapag naka-off, ipinapasa ang mga ito palabas (sa isang tab view). |
| `error` | `None` | Isang mensaheng ipinapakita kapalit ng mga hilera. |

Lumilitaw lang ang hilera ng cursor habang nasa listahan ang keyboard.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Up, Down | Ang naunang o susunod na hilera |
| PgUp, PgDn | Isang pahina pataas o pababa |
| Home, End | Ang una o huling hilera |
| Enter | `choose()`: walang ginagawa, hanggang may sabihin ang isang subclass |

Inililipat ng pag-click ang cursor at dina-drag ito ng button na nakapindot, nag-i-scroll lampas sa mga gilid; ang
pag-double-click ay `choose()`; nag-i-scroll ang wheel ng mouse nang tatlong hilera.

## Tingnan din

- [`ListViewer` sa sanggunian ng library](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
