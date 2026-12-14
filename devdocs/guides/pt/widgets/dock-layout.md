<!-- source: c47ab470ac06 -->
# DockLayout

Filhos encostados nas bordas, e o que sobra no meio preenchido. Cada filho diz onde com sua dica de estilo `dock` e
com que espessura com seu `basis`. Ele mesmo não desenha nada; aqui ele contém duas listas e duas linhas de texto numa
caixa de diálogo.

![Uma caixa de diálogo com uma linha encostada em cima, uma embaixo, uma lista à esquerda e uma lista preenchendo o resto](../../en/widgets/shots/dock-layout.svg)

## Na marcação

As dicas vão no bloco `style:` do filho. Os filhos de borda recortam suas faixas do que sobra, na ordem em que
aparecem, então o primeiro `top` é o mais alto, e um `left` depois dele começa abaixo dele.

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

## Em Python

As mesmas dicas são dadas com `merge_style`, um mapeamento ou uma string de declarações:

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

## Dicas, lidas de cada filho

| Dica | Padrão | O que é |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ou `none`. |
| `basis` | `0` | A espessura do filho contra sua borda: linhas para `top` e `bottom`, colunas para `left` e `right`. |

- Todo filho `fill` recebe **o mesmo** retângulo restante, então vários deles são camadas, os posteriores desenhados
  sobre os anteriores; eles são posicionados depois de todas as bordas, onde quer que apareçam entre os filhos.
- `none` deixa a geometria do filho como está: para algo que flutua sobre o resto.
- Um filho oculto não recebe faixa, e os outros ocupam seu espaço.

O layout não tem propriedades próprias.

## Veja também

- [`DockLayout` na referência da biblioteca](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md#layouts)
