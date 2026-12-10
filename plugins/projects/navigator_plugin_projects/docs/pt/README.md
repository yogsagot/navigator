# Projetos

![Um projeto: a árvore da sua pasta à esquerda, dois arquivos em abas, e o texto do segundo](shots/project.svg)

*Arquivo > Projetos > Abrir* escolhe uma pasta em uma [árvore](../trees.md#mudar-de-diretório) e a abre como projeto: uma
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
