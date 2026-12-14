<!-- source: 3fe14bd186e9 -->
# TabView

Páginas atrás de uma fileira de abas, uma página mostrada de cada vez: uma caixa de diálogo que contém vários grupos
de configurações. Todo filho é uma página, e a sua aba leva como legenda o `title` da página. Uma `TabPage` é a
página que não é nada mais: um contêiner com título cujos controles mantêm os ids da caixa de diálogo.

![Uma caixa de diálogo com três abas, mostrando a sua página General](../../en/widgets/shots/tab-view.svg)

## Na marcação

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

A primeira linha de uma página é a linha de base das abas: disponha os seus controles a partir de `y: 1` ou mais
abaixo, como em uma caixa de diálogo cuja primeira linha é a sua moldura. Todo id é da caixa de diálogo, seja qual for
a página em que está (`dialog.temp.value`).

## Em Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Qualquer widget pode ser uma página: um componente próprio com uma propriedade `title` funciona tão bem quanto uma
`TabPage`. Troque de página com `tabs.select(index)`, nunca atribuindo `current`: `select` também oculta as outras e
move o teclado.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `current` | `0` | O índice da página mostrada. Altere-o com `select()`. |
| `side` | `"top"` | `top`: abas em caixas sobre a página; `left`: uma coluna de abas ao lado dela; `simple`: legendas simples sobre uma linha. |
| `tooltips` | `[]` | A dica de cada aba, acompanhando as páginas. |
| `joins_frame` | `False` | Se as pontas da faixa ficam na moldura do pai, encontrando-a em junções em T. |
| `TabPage.title` | `""` | A legenda na aba da página. |

Propriedades de estilo: `border` (`single`) para as abas e a linha de base; partes `::tab`, `::selected`, `::arrow` e
`::current`.

| Método | O que faz |
|---|---|
| `select(index)` | Mostra somente a página *index* e lhe dá o teclado |
| `pages` | As páginas, na ordem das abas |
| `page_of(widget)` | A página em que um widget está |

## Teclas

| Tecla | O que faz |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | A página seguinte ou anterior, de qualquer lugar de uma página (também Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | O mesmo, a menos que o controle com o teclado as use |
| Left, Right, Home, End | Com o teclado na faixa: outra aba |
| Tab | Da faixa para a página, para onde o teclado esteve por último nela |

A faixa vem por último na ordem de Tab da caixa de diálogo, depois dos seus botões. Um clique em uma aba a seleciona;
as abas que não cabem rolam entre `←` e `→`.

## Veja também

- [`TabView` na referência da biblioteca](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` na referência da biblioteca](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
