<!-- source: ced21dbcbf18 -->
# ScrollBar

Әр шетінде көрсеткісі бар және көріністің өзінен ұзынырақ нәрсенің қай жерінде тұрғанын көрсететін сырғытпасы бар
жолақ: Turbo Vision-ның `TScrollBar`-ы. Бұл тінтуірге арналған құрал, ол ешқашан пернетақтаны алмайды; пернелер
оның жанындағы көріністе болады. [ListViewer](list-viewer.md)-де ол бұрыннан бар; бұл бет өз көрінісіңізге арналған.

![Диалог терезесіндегі тік және көлденең айналдыру жолақтары](../../en/widgets/shots/scroll-bar.svg)

## Белгілеуде

**Айналдыру жолағы өзін жылжытпайды, оқиға жібереді.** Шерту, сүйреу немесе тінтуір дөңгелегі сұралған мәнді алып жүретін
`ScrollEvent` оқиғасын туғызады; иесі шешеді және `value` орнату арқылы жолақты (және оның көрінісін) жылжытады:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Байланған `value` (`value: parent.top`) -- әдеттегі пішін: онда өңдеуіш оның неге байланғанын жылжытады.

## Python-да

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` кодтан дәл соны сұрайды: ол оқиға жібереді және ештеңені жылжытпайды.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` немесе `horizontal`. |
| `value` | `0` | Көріністің басталатын жері, 0-ден `maximum`-ға дейін. |
| `maximum` | `0` | Ең үлкен `value`. Нөл: айналдыратын ештеңе жоқ, жолдың бәрі толық, сырғытпа жоқ. |
| `page` | `1` | Жолды шерткенде қаншаға жылжиды және сырғытпа қандай ұзындықта сызылады. |
| `step` | `1` | Көрсеткіні шерткенде қаншаға жылжиды. |

| Стиль қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `chars` | терминалдікі | Көрсеткілер, жол және сырғытпа қандай таңбалардан сызылатыны. |

Оның бөліктері -- `arrow` және `thumb`, стильдер кестесі оларды жолдан бөлек бояуы үшін.

## Оқиғалар және тінтуір

| Оқиға | Не алып жүреді | Қашан |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: пайдаланушы баруды сұраған жер | Шерту, сырғытпаны сүйреу, дөңгелек |

- Көрсеткіні басу `step`-ке, жолды басу `page`-ке қадамдайды, және басылған бөліктің үстінде ұстап тұрғанда екеуі
  де қайталанады.
- Сырғытпаны басу оны сүйрейді: жолақ тінтуірді босатылғанға дейін өзіне алады.
- Дөңгелек бір шертпеге үш қадам жылжытады.

## Сондай-ақ қараңыз

- [`ScrollBar` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Оқиғалар, пәрмендер және пернелер](../05-events-commands-keys.md)
