# Janelas

Gerenciadores de arquivos, visualizadores, editores e ferramentas abrem cada um em uma janela própria na área de
trabalho. O menu *Janela* os organiza.

## Trabalhar com janelas

| Tecla | O que faz |
|---|---|
| `F9` | Vai para a janela seguinte |
| `Shift+F9` | Vai para a janela anterior |
| `Alt+0` | Lista as janelas |
| `Alt+Z` | Amplia a janela para a área de trabalho inteira, e de volta |
| `Ctrl+F5` | Move a janela com as setas, ou a redimensiona com `Shift` e as setas; `Enter` a mantém, `Esc` a devolve |
| `Ctrl+F4` | Fecha a janela |

*Janela > Lado a lado* e *Cascata* organizam todas as janelas de uma vez, e *Fechar todas* fecha todas elas. Com o
mouse, arraste uma janela pela borda superior, redimensione-a pelo canto inferior direito e clique em uma janela
para trazê-la para a frente.

Cada janela tem um número, mostrado na lista de janelas.

## Duas exibições de um texto

*Janela > Nova exibição*, ou *Editor > Arquivo > Nova exibição*, abre uma segunda janela sobre o texto do editor que
está na frente. As duas mostram o mesmo texto: o que você digita em uma aparece na outra, e elas compartilham um
único histórico de desfazer e um único salvamento. Cada uma tem o seu próprio cursor, rolagem e bloco, de modo que
você pode trabalhar em dois pontos de um arquivo longo ao mesmo tempo.

## Operações em segundo plano

Uma cópia, uma movimentação ou uma exclusão pode ser enviada para segundo plano com *Segundo plano* na sua caixa de
progresso. Uma porcentagem na barra de menus mostra então quanto já foi feito, e um `?` que ela está esperando uma
resposta. *Janela > Operação em segundo plano*, ou um clique na porcentagem, traz a caixa de progresso de volta;
com mais de uma operação em andamento, ela primeiro as lista, a mais antiga primeiro, com o cursor em uma que
espera uma resposta.

## Salvar a área de trabalho

*Opções > Salvar desktop* guarda as janelas que estão abertas: cada gerenciador de arquivos com os diretórios, os
modos de exibição e a ordenação dos seus painéis, cada editor no seu arquivo e posição, cada visualizador no seu
arquivo e posição, cada tabela no seu registro, a janela da árvore, a janela Volumes, a calculadora, o calendário e
onde cada janela está. *Opções > Carregar desktop* fecha as janelas abertas agora e restaura as guardadas; o painel
ativo fica no diretório em que está agora, a menos que *Preservar diretório* esteja marcada na página
[Inicialização](settings.md#inicialização) das configurações. Com *Salvar desktop automaticamente* marcada ali, a área de
trabalho é salva quando você sai e restaurada na próxima inicialização; os diretórios dados na
[linha de comando](command-line.md) prevalecem sobre os salvos.

## Lista de janelas

`Alt+0`, ou *Janela > Lista*, lista as janelas abertas, a da frente primeiro.

![A caixa Gerenciador de janelas listando quatro janelas: um editor, um visualizador, a calculadora e o gerenciador de arquivos](shots/window-list.svg)

- *OK*, ou `Enter`, vai para a janela sob o cursor.
- Um dígito vai direto para a janela com esse número.
- *Fechar* fecha a janela sob o cursor. A lista continua aberta, para que você possa fechar várias.
- *Cancelar* deixa tudo como está.

## Paleta de comandos

`Alt+Shift+P`, ou *Paleta de comandos* no menu `≡`, lista todos os comandos que se aplicam onde você está: os itens
dos menus, entre eles os da própria janela ativa, e os comandos que só uma tecla executa. Cada um é mostrado com a
sua tecla, e um que não pode ser executado agora aparece acinzentado.

![A paleta de comandos com 'copy' digitado e os três comandos que correspondem](shots/command-palette.svg)

Digite algumas letras de um comando, em ordem, para restringir a lista. `Enter` executa o comando sob o cursor, e
`Esc` fecha a lista.
