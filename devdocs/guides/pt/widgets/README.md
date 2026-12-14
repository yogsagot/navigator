<!-- source: 89d12b181222 -->
# Vitrine de widgets

Todos os widgets que o navkit e o navml compartilham, uma página para cada: como ele é, como declará-lo em `.nml`,
como montá-lo em Python e suas propriedades, eventos e teclas. As imagens são desenhadas a partir do próprio exemplo
em Python de cada página, no tema padrão do Navigator, por `tools/widget_shots.py`.

Leia antes [Caixas de diálogo e controles](../09-dialogs-and-controls.md) e [Widgets pelo Python](../11-widgets-from-python.md)
para ver como eles se encaixam.

## Texto e botões

- [StaticText](static-text.md) -- texto que nunca recebe o foco, com ou sem quebra de linha
- [Label](label.md) -- um título cuja letra marcada leva o foco a outro controle
- [Button](button.md) -- um botão de pressionar: um comando, ou um clique a tratar
- [ButtonRow](button-row.md) -- os botões do próprio diálogo, centralizados numa fileira

## Entrada

- [InputLine](input-line.md) -- uma linha de texto editável
- [Field](field.md) -- um título, uma linha de entrada e um botão de histórico numa fileira
- [MaskedLine](masked-line.md) -- uma linha que aceita só o que sua máscara permite
- [MaskedField](masked-field.md) -- uma linha com máscara e seu título
- [HexLine](hex-line.md) -- bytes digitados em hexadecimal

## Escolhas

- [CheckBoxes](check-boxes.md) -- vários interruptores liga/desliga, um único valor de bits
- [RadioButtons](radio-buttons.md) -- uma escolha entre várias
- [ChoiceLine](choice-line.md) -- uma escolha entre várias, mostrada numa linha
- [ChoiceField](choice-field.md) -- uma linha de escolha com seu título
- [DropDown](drop-down.md) -- uma lista que se abre abaixo de uma linha
- [ColorSelector](color-selector.md) -- uma cor de primeiro plano e uma de fundo, escolhidas entre as dezesseis

## Listas e árvores

- [ListViewer](list-viewer.md) -- uma lista rolável com um cursor
- [TreeView](tree-view.md) -- uma árvore que abre e fecha seus ramos
- [HistoryList](history-list.md) -- as linhas digitadas antes, e o `History` por trás delas
- [FileList](file-list.md) -- os arquivos de um diretório, para um diálogo de arquivos
- [FileDialog](file-dialog.md) -- abrir ou salvar um arquivo

## Datas e horas

- [DateField](date-field.md) -- uma data digitada por partes, com um botão de calendário
- [DateButton](date-button.md) -- um botão que abre um calendário, e o `Calendar` dentro dele
- [TimeField](time-field.md) -- uma hora digitada por partes, com um botão de seletor
- [TimeButton](time-button.md) -- um botão que abre um seletor de hora

## Diálogos e agrupamento

- [Modal](modal.md) -- uma caixa com moldura que fica com o teclado até fechar
- [Dialog](dialog.md) -- um modal com uma fileira de botões e uma resposta
- [GroupBox](group-box.md) -- uma moldura com título em volta de controles relacionados
- [ScrollBar](scroll-bar.md) -- uma barra com setas e um marcador
- [TabView](tab-view.md) -- páginas atrás de abas, e o `TabPage` que é uma delas
- [TabStrip](tab-strip.md) -- uma fileira de abas sozinha

## Layouts

- [HorizontalLayout](horizontal-layout.md) -- filhos lado a lado
- [VerticalLayout](vertical-layout.md) -- filhos um embaixo do outro
- [GridLayout](grid-layout.md) -- filhos em linhas e colunas
- [DockLayout](dock-layout.md) -- filhos encostados nas bordas, um preenchendo o resto
- [StackLayout](stack-layout.md) -- filhos uns sobre os outros, um deles visível
- [Spacer](spacer.md) -- espaço vazio que um layout estica

## Janelas

- [Desktop](desktop.md) -- a camada em que as janelas ficam
- [Window](window.md) -- uma janela com moldura que se move, se redimensiona e se maximiza
- [WindowList](window-list.md) -- as janelas abertas como uma lista
- [WindowStrip](window-strip.md) -- as janelas abertas como uma fileira de abas
- [WindowManagerDialog](window-manager-dialog.md) -- o diálogo que lista, alterna e fecha janelas

## Menus

- [MenuBar](menu-bar.md) -- a fileira de menus, com `SubMenu`, `MenuItem` e `MenuLine`
- [MenuBox](menu-box.md) -- a caixa que um menu abre
- [PopupMenu](popup-menu.md) -- um menu mostrado em qualquer lugar, que responde o item escolhido
- [ContextMenu](context-menu.md) -- o menu do clique direito

## Retorno e tempo

- [ProgressBar](progress-bar.md) -- quanto de um trabalho já foi feito
- [Spinner](spinner.md) -- trabalho em andamento, de duração desconhecida
- [Toast](toast.md) -- uma mensagem curta que some sozinha
- [Timer](timer.md) -- um tique de tempos em tempos, declarado na marcação
- [OptionStrip](option-strip.md) -- interruptores ao longo da borda de uma moldura

## Como criar os seus

- [Control](control.md) -- a base de todo controle que o teclado de um diálogo alcança
- [Cluster](cluster.md) -- a base das caixas de seleção e dos botões de opção
- [Widget](widget.md) -- a base do navkit para tudo o que está na tela
- [Tooltip](tooltip.md) -- a dica mostrada sobre um widget
