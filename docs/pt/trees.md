# Árvores de diretórios

Uma árvore mostra os diretórios com os que estão dentro deles recuados logo abaixo.

| Tecla | O que faz |
|---|---|
| `Up`, `Down` | Move o cursor |
| `Right` | Abre o diretório e entra nele |
| `Left` | Vai para o diretório em que ele está |
| `+`, `-` ou `Space` | Abre ou fecha o diretório |
| `*` | Abre todos os diretórios |
| `Enter` | Escolhe o diretório |
| `Ctrl+S` | Busca: digite o início de um nome; `/` continua dentro do diretório encontrado |

Uma árvore mostra os diretórios ocultos quando o painel os mostra (`Ctrl+H`).

## A árvore ao lado de um painel

`Ctrl+T` coloca uma árvore no lugar do painel que não está ativo. Ela acompanha o painel ativo, e o painel a
acompanha: deixar o cursor sobre um diretório na árvore mostra esse diretório no painel. Com *Acompanhar a árvore*
desmarcada na página [Painéis de arquivos](settings.md#painéis-de-arquivos) das configurações, só `Enter` faz isso.

![A árvore de diretórios no lugar de um painel, com o caminho do diretório e os seus arquivos contados abaixo](shots/tree-panel.svg)

## Mudar de diretório

`Alt+T` abre uma árvore em uma caixa para escolher o diretório do painel ativo. *NvDir* cria um diretório sob o
cursor, e *Atual* lê a árvore de novo.

![A caixa Escolher diretório: a árvore à esquerda com o cursor em src, e os seus botões à direita](shots/change-directory.svg)

## A janela da árvore

![A janela Árvore de diretórios: os diretórios do projeto, src aberto e sob o cursor, e o número de arquivos nele e o tamanho deles embaixo](shots/tree-window.svg)

*Disco > Árvore de diretórios* abre a árvore em uma janela própria na área de trabalho, que continua aberta
enquanto você trabalha em outro lugar. `Enter` em um diretório leva para lá o painel ativo do gerenciador de
arquivos ativo. A janela tem o seu próprio menu *Árvore*, com *Atualizar* (`Ctrl+R`), *Busca rápida* (`Ctrl+S`) e
*Fechar*; `Esc` também a fecha.

## Tamanhos de diretórios

*Disco > Tamanhos de diretórios* mede o diretório do painel ativo e lista o que há nele por tamanho, para que você
veja o que ocupa o espaço.

![A janela Tamanhos de diretórios: o tamanho de cada item, a sua parte como uma barra e quantos itens contém, o maior primeiro](shots/directory-sizes.svg)

| Tecla | O que faz |
|---|---|
| `Enter`, `Right` | Entra em um diretório |
| `Backspace`, `Left` | Volta para fora |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Ordena por nome, tamanho, número de itens; de novo inverte |
| `Ctrl+A` | Alterna entre o tamanho do conteúdo e o espaço ocupado no disco |
| `F8`, `Del` | Exclui, como em um painel |
| `Ctrl+R` | Mede de novo |
