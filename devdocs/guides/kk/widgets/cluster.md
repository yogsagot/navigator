<!-- source: 312ba75240ee -->
# Cluster

[Жалаушалар](check-boxes.md) бағаны мен [ауыстырып-қосқыштар](radio-buttons.md) бағанының ортақ негізі, Turbo
Vision-ның `TCluster`-і: өз тармақтарын өзі салатын [Control](control.md), әр тармақ -- алдында белгісі бар жазу;
олардың арасында көрсеткілермен жылжиды және әр тармақтың әрпіне жауап береді. Өз ережесі бар таңдау үшін одан ішкі
класс жасаңыз: тармақтың белгісі нені көрсететіні және Space онымен не істейтіні -- ішкі кластың бар айырмашылығы.

![Бес қоспаның екеуін таңдауға болатын диалог терезесі; екеуі таңдалғанда, қалғандары сұр түске боялады](../../en/widgets/shots/cluster.svg)

## Белгілеуде

Python-да жазылған ішкі класс белгілеуде кітапхананың кластерлері сияқты орналастырылады, `items` те олардікі сияқты
аударылады:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Өз класыңыз жеке модульге көшкеннен кейін, оны осының орнына импорттаңыз (`from myapp.picks import Picks`).

## Python-да

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

Қалғанын базалық класс істейді: көрсеткілер сұр тармақтан аттап өтеді, шерту немесе әріп оны таңдамайды, ал белгілер
қолданбаның сыртқы түрінен алынады (`[X]`, `(•)` немесе шаршылар). Тармақтарынан қысқа кластер екінші бағанға
жалғасады.

Тип селекторы бүкіл иерархия бойынша класс атымен сәйкестенеді, сондықтан `Cluster::item:disabled` таңдай алмайтын
тармақтарды онсыз да сұр етеді; түстерін ол өзі береді, мұнда диалог терезесінің кластер түстерімен:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Оның орнына `CheckBoxes`-тен ішкі класс жасасаңыз, оның сыртқы түрі де мұраға өтеді.

## Ішкі класс нені қайта анықтайды

| Әдіс | Базалық кластың жауабы | Нені шешеді |
|---|---|---|
| `chosen(index)` | `False` | Тармақ қосулы ма. |
| `toggle(index)` | ештеңе | Space, шерту немесе тармақтың әрпі не істейді. |
| `mark_index(index)` | таңдалса `1`, әйтпесе `0` | Бес белгінің қайсысын көрсетеді: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` бөлігінің стилі тәуелді күйлер. |
| `item_enabled(index)` | оның `enable_mask` биті | Оны таңдауға бола ма. |

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Жазулар, әрқайсысында қалауынша `~әріп~`. |
| `value` | `0` | Не таңдалғаны; оның мағынасын ішкі класс анықтайды (тармаққа бір бит, индекс). |
| `sel` | `0` | Пернетақта қай тармақта тұр. Оны жылжыту -- таңдау емес. |
| `enable_mask` | `-1` | Тармаққа бір бит: тазартылған бит оны сұр етеді. |
| `tooltips` | `[]` | Тармаққа біреуден, `items`-пен қатар; `""` болса, кластердің `tooltip`-і алынады. |
| `look` (стиль) | `auto` | Белгілер: `auto` қолданбаға ереді, немесе атымен аталған жиын. |

Бөліктер: `::item`, `::mark` және `::shortcut`, `:selected` (фокус кезінде пернетақта тұрған тармақ) және `:disabled`
күйлерімен. Пернелер: Up/Down жылжытады, Left/Right бағанға жылжытады, Home/End, Space ауыстырады.

## Сондай-ақ қараңыз

- [`Cluster` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) және [RadioButtons](radio-buttons.md), кітапхананың екеуі
- [Control](control.md), оның базалық класы
