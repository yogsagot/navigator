# O editor

`F4` abre no editor o arquivo sob o cursor. Todo comando também está no menu *Editor*, que fica na barra de menus
enquanto um editor está aberto.

![O editor com um arquivo Python: o texto colorido, e a linha, a coluna, o fim de linha e a codificação na moldura inferior](shots/editor.svg)

## Teclas

| Tecla | O que faz |
|---|---|
| `F2` | Salvar |
| `Shift+F2` | Salvar com outro nome |
| `Ctrl+F4` | Fechar o editor; pergunta antes se o texto foi alterado |
| `Alt+Backspace` | Desfazer |
| `Alt+Shift+Backspace` | Refazer |
| `Ctrl+Y` | Apagar a linha |
| `Ctrl+Backspace` | Apagar a palavra à esquerda |
| `Ctrl+N` | Inserir uma linha |
| `F7`, `Ctrl+F7` | [Localizar e substituir](#localizar-e-substituir) |
| `Alt+G` | [Ir para uma linha](#ir-para-uma-linha) |
| `Alt+PgUp` | Listar os arquivos editados antes |

## Abrindo um arquivo

| Tecla ou item | O que abre |
|---|---|
| `F4` | O arquivo sob o cursor |
| `Alt+F4`, `Ctrl+K`, *Arquivo > Editar > Edição alternativa* | O arquivo sob o cursor no outro editor: veja abaixo |
| `Shift+F4`, *Arquivo > Editar > Editar arquivo novo* | Um arquivo cujo nome você informa em uma [caixa de arquivo](dialogs.md#escolher-um-arquivo). Um nome que ainda não existe é criado quando você salva |
| *Arquivo > Editar > Abrir* | Um arquivo que você escolhe em uma caixa de arquivo, sem precisar do gerenciador de arquivos. Um nome que ainda não existe é criado quando você salva |
| `Alt+PgUp` | Um arquivo da lista de arquivos editados antes |

`F4` usa o editor do Navigator, e *Edição alternativa* outro programa: aquele que `editors.ini` indica para o arquivo
([associações de arquivos](user-menu.md#associações-de-arquivos)), ou então uma lista dos editores instalados no terminal,
como `vim` ou `nano`, e o que você escolher roda em uma janela própria. Com *Editor interno* desmarcado na página
[Sistema](settings.md#sistema) das configurações, as duas teclas trocam de lugar: `F4` executa o programa de
`editors.ini`, ou então `$EDITOR`, e *Edição alternativa* usa o editor do Navigator. `Ctrl+K` existe porque muitos
gerenciadores de janelas fecham o terminal com `Alt+F4`.

`F4` sobre um diretório abre os seus [atributos de arquivo](file-operations.md#atributos-de-arquivo).

Um arquivo que já foi editado antes abre onde você parou.

## Blocos e a área de transferência

Mantenha `Shift` pressionada enquanto move o cursor, ou arraste com o mouse, para marcar um bloco.

| Tecla | O que faz |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copiar o bloco |
| `Shift+Del`, `Ctrl+X` | Recortar o bloco |
| `Shift+Ins`, `Ctrl+V` | Colar |
| `Ctrl+Del` | Apagar o bloco |
| `Alt+Shift+I`, `Alt+Shift+O` | Aumentar e diminuir o recuo do bloco |
| `Alt+Shift+U`, `Alt+Shift+L` | Passar o bloco para maiúsculas, para minúsculas |
| `Alt+T` | Ordenar as linhas do bloco |
| `Alt+H` | Ocultar ou mostrar o bloco |

[Copiar e colar](clipboard.md) explica quais das teclas de copiar e colar funcionam em qual terminal.

O submenu *Opções* alterna o comportamento desta janela, como o recuo automático, os números de linha e o realce de
sintaxe. Aquilo com que um novo editor começa é definido na página [Editor/Visualizador](settings.md#editorvisualizador) das
configurações.

## Localizar e substituir

`F7` localiza texto e `Ctrl+F7` o substitui. `Shift+F7` repete a última busca, incluindo a substituição.

A caixa abre com um palpite do que você procura: o texto marcado, se estiver em uma só linha, ou então a palavra sob
o cursor.

![A caixa Substituir do editor: o texto a localizar, o novo texto, as opções, a direção, o escopo e a origem](shots/editor-replace.svg)

- *Texto* é o texto a procurar. `Down` na linha abre o histórico das buscas anteriores.
- *Novo texto*, ao substituir, é o que colocar no lugar dele.

### Opções

- *Maiúsc./minúsc.* distingue letras maiúsculas de minúsculas.
- *Só palavras inteiras* pula uma ocorrência que faz parte de uma palavra mais longa.
- *Confirmar substituição* pergunta antes de cada substituição: *Sim*, *Não*, *Todos* para esta e todas as
  seguintes, ou *Cancelar*.

### Onde procurar

- *Direção*: *Para a frente*, rumo ao fim do texto, ou *Para trás*, rumo ao início.
- *Escopo*: *Global* procura no texto inteiro, *Texto selecionado* só no bloco marcado.
- *Origem*: *Escopo inteiro* começa no início do escopo, *Do cursor* no cursor.

### Substituindo

*OK* substitui a primeira ocorrência. *Substituir tudo* substitui todas e informa quantas foram substituídas. Cada
substituição pode ser desfeita isoladamente.

### A barra de busca

`Ctrl+F` e `Ctrl+R` abrem uma barra dentro da janela do editor em vez de uma caixa. Ela localiza enquanto você
digita, destaca todas as ocorrências na tela e pode buscar por expressão regular.

## Ir para uma linha

![A caixa Ir para a linha com 120, o último número digitado, na sua linha](shots/go-to-line.svg)

`Alt+G` pede um número de linha e põe o cursor nessa linha. As linhas são contadas a partir de 1. A caixa abre com o
último número que você digitou.

## Margens

![A caixa Margens de formatação: a margem esquerda 0, a margem direita 72 e o recuo de parágrafo 4](shots/margins.svg)

*Editor > Parágrafo > Margens* define os três números entre os quais a formatação de parágrafos trabalha. Eles valem
só para esta janela do editor; os valores iniciais vêm da configuração do editor.

- *Margem esquerda* é a coluna em que toda linha começa.
- *Margem direita* é a última coluna que uma linha pode alcançar.
- *Parágrafo* é a coluna em que começa a primeira linha de um parágrafo.

Para formatar um parágrafo, marque-o como bloco e pressione `Alt+J` para justificá-lo, `Alt+L` para alinhá-lo à
margem esquerda, `Alt+R` à direita, ou `Alt+C` para centralizá-lo. O bloco inteiro é tratado como um só parágrafo.

## Realce de sintaxe

O editor e o visualizador colorem o texto de um programa, de uma página web, de um arquivo de configuração e de muitos
outros conforme o que cada parte é. Qual coloração um arquivo recebe é decidido pelo seu nome, em `highlight.ini`, e,
para um script sem terminação conhecida, pela sua primeira linha, como `#!/bin/sh`: *Opções > Editar realce* abre esse
arquivo no editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Cada seção é uma [máscara de arquivo](panels.md#máscaras-de-arquivo). A primeira seção que corresponde ao arquivo e indica um
  `lexer` escolhe a linguagem; um arquivo que nenhuma seção pega fica para o Pygments adivinhar.
- `lexer` indica a linguagem, com o nome que o Pygments lhe dá (`python3 -m pygments -L lexers` as lista). `none` não
  colore nada; `auto` deixa o Pygments adivinhar pelo nome e pelo conteúdo.
- Uma seção também pode definir as opções do editor para esses arquivos, com os nomes que elas têm na seção
  `[editor]` de `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` e outras. Cada uma vem da primeira seção correspondente que a define. Os próprios
  comentários do arquivo listam todas. Um arquivo editado antes mantém as opções com que foi deixado.

Para uma janela, *Editor > Tipo de arquivo* (`Ctrl+Shift+H`) escolhe outra linguagem, e *Editor > Opções > Realce de
sintaxe* desliga e liga a coloração. As cores são as do tema.

## Pré-visualização ao lado

*Editor > Opções > Pré-visualização ao lado* (`Ctrl+Shift+P`, ou `‖` na moldura inferior) mostra um arquivo Markdown
ou HTML renderizado à direita do seu texto, como a [visualização de marcação](viewer.md#o-que-é-mostrado-de-forma-especial) de
`F3` o mostra, e o mantém em dia com o que você digita. O lado renderizado acompanha o texto: o seu topo é a parte em
que está a primeira linha do texto na tela. Arraste a linha entre os dois para alargar qualquer um dos lados; um
clique duplo os divide igualmente de novo. O item fica acinzentado para outros arquivos. Um arquivo abre de novo com a
divisão como você a deixou.

![O editor com um arquivo Markdown: o texto à esquerda, as mesmas notas renderizadas à direita](shots/editor-preview.svg)

## Servidores de linguagem

Um servidor de linguagem é um programa que entende uma linguagem -- Python, C, Rust, Go, TypeScript e outras -- e diz
o que está errado em um texto enquanto ele é escrito. Com *Editor > Opções > Servidor de linguagem* ligado, o editor
abre o texto no servidor do seu tipo de arquivo, envia a ele o que você digita e sublinha o que o servidor relata. Com
*Números de linha* ligado, uma marca ao lado do número indica a linha: um erro, um aviso ou uma nota.

O servidor também conhece os nomes do texto: onde cada um é definido, onde é usado e o que é.

| Tecla | O que faz |
|---|---|
| `Alt+Down` | Vai ao próximo problema, voltando ao primeiro depois do último; a sua mensagem aparece de passagem |
| `Alt+Up` | Vai ao anterior |
| `F12` | Vai até onde o nome sob o cursor é definido, abrindo o arquivo dele se for outro -- em um projeto, em uma aba da janela do projeto; vários lugares são oferecidos em uma caixa |
| `Shift+F12` | Todos os lugares em que o nome sob o cursor é usado, em uma caixa; escolha um para ir até ele |
| `Ctrl+Alt+Left` | Volta para onde estava antes do último `F12` ou referência; de novo, para o anterior |
| `Ctrl+Shift+I` | O que o servidor diz sobre o nome sob o cursor -- o seu tipo, a sua documentação -- ao lado dele, até a próxima tecla |
| `Ctrl+Space` | Os nomes que podem ir no cursor, em uma caixa abaixo dele; digitar estreita a lista, `Enter` põe o escolhido no lugar do nome começado. Se houver um só, ele entra de imediato |
| `Ctrl+Shift+Space` | A chamada em que o cursor está: os seus parâmetros, com o que está sendo digitado em destaque |
| `Ctrl+Alt+L` | Dispõe o texto como o servidor o faz: recuos, espaços, quebras de linha. Com um bloco marcado, só as linhas dele, se o servidor puder |
| `Shift+F6` | Renomeia o nome sob o cursor: pede o novo nome e depois o altera em todos os lugares em que é usado |
| `Alt+Enter` | O que o servidor oferece fazer aqui -- corrigir o problema sob o cursor, arrumar as importações -- em uma caixa; escolha um para fazê-lo |

O que essas teclas alteram é alterado no editor, nunca diretamente no disco: um arquivo alcançado pela alteração que
não está aberto é aberto em uma janela própria, com o texto alterado e não salvo, para que você possa examiná-lo e
salvá-lo -- ou desfazer ali, um passo para cada arquivo. Um completamento que precisa de uma importação a traz também,
no mesmo passo de desfazer.

Parte disso vem sozinha enquanto você digita: depois de um `.` a caixa de nomes se abre, e depois de um `(` os
parâmetros da chamada aparecem ao lado do cursor e acompanham você de um para o seguinte conforme digita as vírgulas --
quais caracteres fazem isso é escolha do servidor.

Todas elas estão em *Editor > Servidor de linguagem* e, com um clique direito no texto, em *Ferramentas do servidor de
linguagem*, junto com *Problemas* (`Ctrl+Alt+P`), que lista todos os problemas em uma caixa para você escolher um.
Deixar o mouse parado sobre uma palavra sublinhada também mostra a sua mensagem. `Ctrl+Shift+I` e `Ctrl+Shift+Space`
só chegam ao Navigator em um terminal que fala o protocolo de teclado do kitty; nos outros, use o menu.

A opção vem desligada em um novo editor; *Servidor de linguagem* em *Opções > Configuração > Editor/Visualizador* a
liga para todos. Qual servidor roda para qual arquivo é definido em `lsp.ini`, ao lado de `navigator.ini`, que
*Opções > Editar servidores de linguagem* abre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada seção é uma [máscara de arquivo](panels.md#máscaras-de-arquivo); a primeira que corresponde ao arquivo escolhe o
  servidor.
- `command` é a linha de comando do servidor. Vazio, ou `none`, significa nenhum servidor para esses arquivos.
- `language` é o nome da linguagem como os servidores a conhecem.
- `roots` indica os arquivos ou pastas que marcam a pasta de topo de um projeto, procurados a partir da pasta do
  arquivo para cima. Um servidor é iniciado uma vez para cada projeto e compartilhado por todos os arquivos dele, e é
  parado um minuto depois que o seu último arquivo é fechado.

O arquivo lista os servidores habituais: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` e `jdtls`. Eles não fazem parte do Navigator: instale os que quiser. Um
que não está instalado é avisado uma vez, quando um arquivo o pede pela primeira vez. Só arquivos no disco são abertos
em um servidor; um arquivo em uma unidade remota ou em um arquivo compactado é editado como antes.

## Projetos

![Um projeto: a árvore da sua pasta à esquerda, dois arquivos em abas, e o texto do segundo](shots/project.svg)

*Arquivo > Projetos > Abrir* escolhe uma pasta em uma [árvore](trees.md#mudar-de-diretório) e a abre como projeto: uma
janela de editor com os arquivos da pasta em uma árvore à esquerda e uma aba para cada arquivo aberto acima do texto.
A pasta pode estar no disco ou em qualquer lugar que um painel alcance, como um servidor SFTP, um arquivo compactado
ou um contêiner; um arquivo de outra unidade é buscado e devolvido quando você o salva, como `F4` faz ali.

| Tecla ou mouse | O que faz |
|---|---|
| `Enter` ou um clique duplo em um arquivo da árvore | Abre-o em uma aba, ou traz a aba dele para a frente |
| `Enter` sobre um diretório, `+`, `-` | Abre ou fecha o ramo |
| `Alt+F1` | Alterna entre a árvore e o texto |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A próxima aba, a anterior |
| Um clique em uma aba | Mostra o arquivo dela |
| Um clique no `×` de uma aba | Fecha-a; pergunta antes se o texto foi alterado |
| Arrastar uma aba | Move-a ao longo da faixa |
| Um clique direito em uma aba | *Fechar*, *Fechar todas*, *Fechar as outras* |
| Arrastar a linha entre a árvore e o texto | Alarga ou estreita a árvore; um clique duplo a devolve à largura original |
| `Ctrl+R`, `Ctrl+H` na árvore | Lê a árvore de novo; mostra ou oculta os arquivos que começam com ponto |

Cada aba guarda o seu próprio cursor, bloco, marcadores e histórico de desfazer, e `F2`, a busca e o menu *Editor*
atuam sobre a aba exibida. `Ctrl+F2` salva todas as abas alteradas. Fechar a janela pergunta sobre cada arquivo
alterado, um por vez.

*Arquivo > Projetos > Lista* lista os projetos abertos antes, os mais recentes primeiro, como faz a lista de arquivos
editados antes (`Space` fixa um, `Delete` o esquece). Um projeto abre de novo como você o deixou: as suas abas, a que
estava exibida, a posição em cada arquivo, a largura da árvore e os seus ramos abertos. Os últimos cinco projetos
abertos também aparecem no fim do próprio menu *Projetos*, numerados de `1` a `5`.
