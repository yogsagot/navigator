<!-- source: 9c2100ae9b4a -->
# Tooltip

Виджеттің `tooltip` мәні көрсетілетін қорапша: тінтуір қалқымалы кеңесі бар виджеттің үстінде тоқтағанда, navkit оны меңзердің жанына шығарады және келесі енгізуде алып тастайды. Shift+F11 пернетақта тұрған жердің қалқымалы кеңесін көрсетеді -- тоқтаған тінтуір меңзері туралы хабарламайтын терминал үшін және тінтуірге қол созбайтындар үшін. Мәтінді сіз бересіз; қорапшаны қолданба жасайды.

![Екінші жалаушасы фокуста тұрған диалог терезесі, оның қалқымалы кеңесі астында көрсетілген](../../en/widgets/shots/tooltip.svg)

## Белгілеуде

`tooltip` -- әр виджеттің қасиеті, сондықтан виджет жарияланған кез келген жерде ол бір жол ғана:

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

Кластер әр элементке бір қалқымалы кеңес алады (`tooltips`); кеңесі жоқ элемент кластердің өз `tooltip` мәнін көрсетеді. Қалқымалы кеңесі жоқ виджет кеңесі бар ең жақын ата-ана виджеттің айтқанын көрсетеді.

## Python-да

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

Суретте екінші жалаушада Shift+F11 басылған: `app.show_focus_tooltip()` кодтан дәл соны істейді. Бірнеше нәрсе сызатын виджет `tooltip_at(x, y)` әдісін қайта анықтап, орынға қарай жауап береді, ал олардың арасында пернетақта қай жерде тұрғанын `tooltip_anchor()` арқылы айтады:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Қалқымалы кеңестегі пернелер

Қарапайым жол (string) тильдаларымен қоса бар күйінде көрсетіледі, сондықтан жолды (path) ешқашан экрандаудың қажеті жоқ. Пернені қалқымалы кеңестің `key` түсімен бөлектеу үшін мәтінді `with_keys` арқылы құрыңыз, ол оны `Markup` етеді:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Қасиеттер

| Кез келген виджетте | Бұл не |
|---|---|
| `tooltip` | Тінтуір оның үстінде тоқтағанда көрсетілетін нәрсе; жоқ болса `""`. |
| `tooltip_passes` | Өз кеңесі болмағанда, ата-ана виджеттеріне жауап беруге рұқсат ете ме. Тізімнің айналдыру жолағында `False`. |
| `tooltip_at(x, y)` | Оның өз координаттарындағы нүктедегі қалқымалы кеңес: қайта анықталмаса, `tooltip`. |
| `tooltip_anchor()` | Shift+F11 үшін пернетақтаның ондағы орны: мәтін меңзері, әйтпесе бұрыш. |

| Қолданбада | Бұл не |
|---|---|
| `tooltip_delay` | Қорапша көрсетілгенге дейін меңзер тоқтап тұратын миллисекундтар. |
| `show_focus_tooltip()` | Пернетақтаның қалқымалы кеңесін қазір көрсетеді; ол жоқ жерде `False`. |

`Tooltip` виджетінің өзінде `text` (әр жол `\n` арқылы) және `anchor`, меңзердің ұяшығы, бар. Ол өзін анкерден бір ұяшық төмен және оңға орналастырады, ал шетінен асып кететін болса -- оның солына немесе үстіне, және экраннан ен жолдарды тасымалдайды. Оның `::key` бөлігі `Markup` ішінде аталған пернелерді бояйды.

## Сондай-ақ қараңыз

- [`Tooltip` кітапхана анықтамалығында](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), өзі жоғалатын қорапша
- [Widget](widget.md), `tooltip` жарияланатын жер
