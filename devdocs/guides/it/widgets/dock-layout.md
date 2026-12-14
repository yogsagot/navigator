<!-- source: c47ab470ac06 -->
# DockLayout

Figli agganciati ai bordi, e ciò che resta al centro riempito. Ogni figlio dice dove con la sua indicazione di stile
`dock` e quanto è spesso con il suo `basis`. Di suo non disegna nulla; qui contiene due elenchi e due righe di testo in
una finestra di dialogo.

![Una finestra di dialogo con una riga agganciata in alto, una in basso, un elenco a sinistra e un elenco che riempie il resto](../../en/widgets/shots/dock-layout.svg)

## Nel markup

Le indicazioni vanno nel blocco `style:` del figlio. I figli sui bordi ritagliano le loro strisce da ciò che resta,
nell'ordine in cui compaiono, quindi il primo `top` è quello più in alto e un `left` che lo segue comincia sotto di
esso.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## In Python

Le stesse indicazioni si danno con `merge_style`, con una mappatura o con una stringa di dichiarazioni:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Indicazioni, lette da ogni figlio

| Indicazione | Predefinito | Che cos'è |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` oppure `none`. |
| `basis` | `0` | Lo spessore del figlio contro il suo bordo: righe per `top` e `bottom`, colonne per `left` e `right`. |

- Ogni figlio `fill` riceve **lo stesso** rettangolo rimasto, quindi più figli di questo tipo sono strati, i successivi
  disegnati sopra i precedenti; vengono posizionati dopo tutti i bordi, ovunque si trovino tra i figli.
- `none` lascia stare la geometria del figlio: per qualcosa che fluttua sopra il resto.
- Un figlio nascosto non riceve alcuna striscia, e gli altri ne prendono lo spazio.

Il layout non ha proprietà proprie.

## Vedi anche

- [`DockLayout` nel riferimento della libreria](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md#layout)
