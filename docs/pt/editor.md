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
