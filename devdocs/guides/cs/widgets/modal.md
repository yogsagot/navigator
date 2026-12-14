<!-- source: a743ccc0260b -->
# Modal

Pevné, vystředěné okno v rámečku, které drží veškerý vstup, dokud se nezavře: rámeček, titulek a ikona zavření, které
má každý [Dialog](dialog.md), bez tlačítek a bez odpovědi. Použijte je pro okno, které něco ukazuje a které kód zase
odstraní, například „čekejte prosím“; pro cokoli, co se ptá, použijte `Dialog`.

![Modální okno oznamující, že čte adresář](../../en/widgets/shots/modal.svg)

## Ve značkování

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

Velikost je navázána na `modal_width` a `modal_height` a okno je vystředěné: nastavujte tyto, nikdy `width`
a `height`, jinak se okno po zobrazení roztáhne přes celou obrazovku.

## V Pythonu

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modální okno nemá `execute()`: zobrazte je metodou aplikace `overlay()` a odstraňte metodou `close()`. Klávesy
a kliknutí mimo ně nedojdou nikam, dokud je zobrazené, a po jeho zavření se fokus vrátí, kde byl.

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `title` | `""` | Vystředěný na horním okraji, s mezerou po obou stranách. |
| `modal_width`, `modal_height` | `50`, `10` | Velikost, o kterou žádá; okno je vystředěné. |
| `closable` | `True` | Zda se kreslí roh `[■]` a kliknutí na něj okno zavře. |
| `first_focus` | `None` | Ovládací prvek, do kterého klávesnice přejde nejdřív, jinak první v pořadí Tab. |
| `help_topic` | `""` | Co ukáže F1, dokud je klávesnice zde. |

Vlastnosti stylu: `border` (výchozí `double`) a části `::title` a `::icon`. Modální okno vrhá stín.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Alt+písmeno | Aktivuje ovládací prvek, jehož popisek to písmeno označuje pomocí `~` |

Tab a Esc patří [Dialog](dialog.md); samotné modální okno je nechává svým ovládacím prvkům.

## Viz také

- [`Modal` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
