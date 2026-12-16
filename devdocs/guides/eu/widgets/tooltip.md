<!-- source: 9c2100ae9b4a -->
# Tooltip

Widget baten `tooltip` erakusten den koadroa: navkit-ek sagu-erakuslearen ondoan jartzen du sagua aholku bat duen widget baten gainean geldi egon denean, eta hurrengo sarreran kentzen du. Shift+F11 teklak teklatua dagoen tokiko aholkua erakusten du, sagu-erakusle geldirik jakinarazten ez duen terminal batentzat eta sagua erabiltzen ez duenarentzat. Zuk testua ematen duzu; aplikazioak egiten du koadroa.

![Elkarrizketa-koadro bat, bigarren kontrol-laukia fokuan duela eta haren aholkua azpian erakutsita](../../en/widgets/shots/tooltip.svg)

## Markaketan

`tooltip` widget guztien propietatea da, beraz lerro bat da widgeta deklaratzen den edonon:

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

Kluster batek aholku bat hartzen du elementu bakoitzeko (`tooltips`); aholkurik gabeko elementu batek klusterraren beraren `tooltip` erakusten du. Aholkurik gabeko widget batek aholku bat duen arbaso hurbilenak esaten duena erakusten du.

## Pythonen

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

Irudia bigarren kontrol-laukian sakatutako Shift+F11 da: `app.show_focus_tooltip()` deiak gauza bera egiten du kodetik. Hainbat gauza margotzen dituen widget batek tokiaren arabera erantzuten du, `tooltip_at(x, y)` gainidatziz, eta haien artean teklatua non dagoen esaten du `tooltip_anchor()` bidez:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Teklak aholku batean

Kate arrunt bat dagoen bezala erakusten da, tildeak eta guzti, beraz bide-izen batek ez du inoiz ihes-karaktererik behar. Tekla bat aholkuaren `key` kolorean nabarmentzeko, eraiki testua `with_keys` funtzioarekin, `Markup` bihurtzen baitu:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propietateak

| Edozein widgetetan | Zer den |
|---|---|
| `tooltip` | Sagua haren gainean geldi dagoenean erakusten dena; `""` ezer ez erakusteko. |
| `tooltip_passes` | Berea ez duenean, arbasoei erantzuten uzten dien. `False` zerrenda baten korritze-barran. |
| `tooltip_at(x, y)` | Bere koordenatuetako puntu bateko aholkua: `tooltip`, gainidazten ez bada. |
| `tooltip_anchor()` | Teklatua non dagoen haren barruan, Shift+F11 teklarako: testu-kurtsorea, bestela izkina. |

| Aplikazioan | Zer den |
|---|---|
| `tooltip_delay` | Sagu-erakusleak koadroa agertu aurretik geldi egon behar duen milisegundoak. |
| `show_focus_tooltip()` | Teklatuaren aholkua erakusten du orain; `False` ez dagoen tokian. |

`Tooltip` widgetak berak `text` (lerro bat `\n` bakoitzeko) eta `anchor` ditu, sagu-erakuslearen gelaxka. Ainguraren gelaxka bat beherago eta eskuinerago kokatzen da, edo haren ezkerrean edo gainean ertza gaindituko lukeen tokian, eta pantaila baino zabalagoak diren lerroak egokitzen ditu. Haren `::key` zatiak `Markup` barruan izendatutako teklak koloreztatzen ditu.

## Ikusi hauek ere

- [`Tooltip` liburutegiaren erreferentzian](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), berez joaten den koadroa
- [Widget](widget.md), `tooltip` deklaratzen den tokia
