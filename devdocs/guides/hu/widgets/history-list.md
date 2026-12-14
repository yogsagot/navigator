<!-- source: 712ab3f62a2c -->
# HistoryList

A korábban begépelt sorok listája, amelyet a beviteli sor melletti `▐↓▌` gomb legördít a sor fölé: a Turbo Vision
`THistory`-ja és `THistoryWindow`-ja. Ön a gombot helyezi el, egy `History`-t; a lista, egy `HistoryList`, az,
amit a gomb megnyit. Minden gomb, amely ugyanazt a `history_id`-t nevezi meg, egyetlen listán osztozik, amelyet az
adatbázis a munkamenetek között megőriz.

![Egy „Find” párbeszédablak, az előzményei a sor fölé legördítve, a kurzor a második bejegyzésen](../../en/widgets/shots/history-list.svg)

## A jelölőnyelvben

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

A gomb közvetlenül a sora után következik, és a sort a `link` nevezi meg. Egy [Field](field.md) egyben egy
felirat, egy sor és ez a gomb: egy mezőn elég a `history_id: "find"`.

## Pythonban

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

A `HISTORY` az a tár, amelyet minden gomb használ: az `add(id, text)` a lista tetejére tesz egy sort (egy lista
húszat tart meg, a legújabbat elöl), az `entries(id)` visszaolvas egyet, a `remove` és a `clear` elfelejt. A képen
látható listát a `History.open()` gördítette le, ahogy a Down teszi a sorban. Először a sor saját `on_key` szövegét
rögzítette, így a lista a második bejegyzésen nyílik meg, az azelőttin.

Semmi többet nem kell tenni ahhoz, hogy a begépelt szöveg megmaradjon: a párbeszédablak elfogadása minden
előzménnyel rendelkező sort rögzít, a megszakítása semmit sem. Hívja meg a `button.record()` metódust, ha maga
akarja megtenni.

### Helyette egy rögzített lista

Egy gomb, amely `choices` értéket kap, előzmény helyett azokat gördíti le: egy listát, amelyet a program ad át,
például a felhasználókat, akiknek egy fájl átadható. Semmit sem rögzít, azon a bejegyzésen nyílik meg, amelyet a
sor már tartalmaz, és gépeléssel keresni lehet benne.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Tulajdonságok

`History`, a gomb:

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `link` | `None` | Az [InputLine](input-line.md), amelynek a szövegét megjegyzi és lecseréli. |
| `history_id` | `""` | Melyik lista; minden gomb, amely ugyanazt az azonosítót nevezi meg, osztozik rajta. |
| `choices` | `[]` | Egy rögzített lista, amelyet az előzmény helyett legördít, ha nem üres. |

A `store` az a `HistoryStore`, amelyből olvas: a `HISTORY`, hacsak a program nem ad át másikat. A legördített
`HistoryList` egy [ListViewer](list-viewer.md), mindkét oldalon egy oszloppal szélesebb a sornál és nyolc sor
magas, a párbeszédablakhoz vágva.

## Események és billentyűk

| Billentyű | Mit csinál |
|---|---|
| Down a sorban, vagy kattintás a `▐↓▌` gombra | Rögzíti a sort, és legördíti a listát |
| Enter, dupla kattintás | A bejegyzést a sorba teszi, teljesen kijelölve, így a gépelés lecseréli |
| Esc | Bezárja a listát; a sor olyan marad, amilyen volt |
| Del | Elfelejti a kurzor alatti bejegyzést (csak előzmény esetén) |
| Gépelés | Keres egy `choices` listában: az első bejegyzés, amely így kezdődik |

## Lásd még

- [`History` és `HistoryList` a könyvtári referenciában](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Az adatbázis](../12-database.md)
