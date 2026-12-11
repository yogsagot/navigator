# Servidores de linguagem

Um servidor de linguagem é um programa que entende uma linguagem -- Python, C, Rust, Go, TypeScript e outras -- e diz
o que está errado em um texto enquanto ele é escrito. Com *Editor > Opções > Servidor de linguagem* ligado, o editor
abre o texto no servidor do seu tipo de arquivo, envia a ele o que você digita e sublinha o que o servidor relata. Com
*Números de linha* ligado, uma marca ao lado do número indica a linha: um erro, um aviso ou uma nota.

O servidor também conhece os nomes do texto: onde cada um é definido, onde é usado e o que é.

| Tecla | O que faz |
|---|---|
| `Alt+Down` | Vai ao próximo problema, voltando ao primeiro depois do último; a sua mensagem aparece de passagem |
| `Alt+Up` | Vai ao anterior |
| `F12` | Vai até onde o nome sob o cursor é definido, abrindo o arquivo dele se for outro -- em um projeto (plugin *projects*), em uma aba da janela do projeto; vários lugares são oferecidos em uma caixa |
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

A opção vem desligada em um novo editor; *Servidor de linguagem* em *Opções > Configurações > Servidor de linguagem* a
liga para todos. Qual servidor roda para qual arquivo é definido em `lsp.ini`, ao lado de `navigator.ini`, que
*Opções > Editar servidores de linguagem* abre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada seção é uma [máscara de arquivo](../panels.md#máscaras-de-arquivo); a primeira que corresponde ao arquivo escolhe o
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
