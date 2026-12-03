# Caixas de diálogo

Uma caixa de diálogo fica com o teclado até que você a feche.

## Teclas em uma caixa de diálogo

| Tecla | O que faz |
|---|---|
| `Tab`, `Shift+Tab` | Vai para o controle seguinte ou anterior |
| `Alt` e uma letra destacada | Vai para o controle com essa letra |
| `Enter` | Pressiona o botão padrão, o que está marcado com setas |
| `Esc` | Fecha a caixa sem fazer nada |
| `Space` | Marca uma caixa de seleção ou escolhe um botão de opção |
| `Down` em uma linha com um `↓` ao lado | Abre o histórico da linha |
| `F1` | Mostra a ajuda desta caixa |

Em uma lista de histórico, `Enter` aceita um item e `Del` o esquece.

## Escolher um arquivo

Vários comandos pedem um arquivo com a mesma caixa: o nome em uma linha e, abaixo dela, os arquivos e os
diretórios do lugar que está sendo visto.

![A caixa Abrir arquivo: uma linha para o nome, os diretórios à esquerda e os arquivos à direita](shots/file-dialog.svg)

- *Nome* é o nome do arquivo. Você pode digitar um caminho inteiro. Um nome com `*` ou `?`, ou o nome de um
  diretório, lista esses arquivos em vez de escolher um.
- *Arquivos* lista os arquivos que correspondem. Digitar letras ali encontra um nome que começa com elas.
- *Diretórios* lista os diretórios; `Enter` em um deles entra nele.
- O painel na parte de baixo mostra o caminho, e o tamanho e a data do arquivo sob o cursor.
- *OK*, ou `Enter` em um arquivo, o escolhe.

`Left` e `Right` passam entre as listas e os botões.
