# A linha de comando e o console

Sob os painéis há uma linha de comando, e por trás das janelas há um console: um terminal em que o seu shell é
executado.

## A linha de comando

Tudo o que você digita enquanto um painel tem o teclado vai para a linha de comando. `Enter` executa o que foi
digitado no shell, no diretório do painel ativo, e a saída aparece no console.

![A linha de comando com 'cat s' digitado e a lista dos dois nomes que o completam](shots/completion.svg)

| Tecla | O que faz |
|---|---|
| `Enter` | Executa o comando |
| `Ctrl+Enter` | Põe na linha o nome do arquivo sob o cursor |
| `Ctrl+E`, `Ctrl+X` | Recuperam o comando anterior e o seguinte |
| `Tab` | Completa a palavra sendo digitada, quando a linha tem texto |
| `Esc` | Limpa a linha |

Enquanto a linha tem texto, `Left`, `Right`, `Home` e `End` a editam. `Enter` sobre um programa num painel o
executa.

Depois de um comando os painéis leem os seus diretórios de novo, e o painel ativo acompanha o shell se o comando
mudou de diretório.

## O console

`Ctrl+O` esconde as janelas e mostra o console; `Ctrl+O` de novo as traz de volta. Enquanto as janelas estão
escondidas, as teclas vão para o shell, ou para o programa em execução nele.

![O console: dois comandos digitados no prompt do shell, ls -l e git status --short, com a sua saída, e a linha de comando embaixo](shots/console.svg)

`Shift+PgUp` e `Shift+PgDn` rolam para trás pelo que o console mostrou, e `Shift+Up` e `Shift+Down` rolam uma
linha.

Enquanto um programa está em execução no console ele recebe todas as teclas, inclusive `F1` e `F10`; saia primeiro
do programa da maneira dele.

## Um comando numa janela

Um comando pode ser executado numa janela própria, ao lado dos painéis, em vez de no console. Comece a linha de
comando com `&`, ou pressione `Shift+Enter` em vez de `Enter`.

![Um shell remoto numa janela intitulada ssh backup@files.example.org: a saudação do servidor e um comando df com a sua saída](shots/command-window.svg)

O programa na janela recebe todas as teclas, exceto as que trazem outra janela para a frente. Quando ele termina,
a janela guarda a saída e o seu título diz como ele terminou; `Esc` ou `Enter` a fecham. Fechar a janela enquanto
o programa está em execução encerra o programa.

*Utilitários > Shell remoto* abre, numa janela assim, um shell num servidor, num contêiner ou num dispositivo.

## Executar um comando

*Arquivo > Executar comando do SO* pede um comando numa linha que compartilha o histórico da linha de comando.

- *Numa janela* executa-o numa janela própria, não no console.
- *Ampliada* abre essa janela sobre toda a área de trabalho.
- *Modal* mantém o teclado nessa janela até que ela seja fechada.

## Histórico de comandos

`Alt+F8`, ou *Utilitários > Histórico de comandos*, lista os comandos que você digitou, o mais recente por último.

![A caixa Histórico de comandos: seis comandos, o primeiro marcado como guardado, e os botões Executar, Inserir, Editar, Eliminar e Cancelar](shots/command-history.svg)

- *Executar*, ou `Enter`, executa o comando sob o cursor.
- *Inserir* põe-no na linha de comando sem executá-lo.
- *Editar* altera-o numa caixa; o comando alterado passa a ser o mais recente.
- *Eliminar*, ou `Del`, remove-o do histórico.

O que você digita sobre a lista vai para a linha *Filtro* acima dela, e a lista mostra apenas os comandos que
contêm o texto, sem diferenciar maiúsculas de minúsculas; `Esc` limpa o filtro, e o *X* ao lado dele também.

*Utilitários > Busca fuzzy no histórico*, `Alt+Shift+F8`, busca com `fzf` nos comandos digitados aqui e no shell.

## Históricos de arquivos

`Alt+PgDn` lista os arquivos visualizados antes e `Alt+PgUp` os arquivos editados antes; no menu *Utilitários*
eles são *Histórico de visualização* e *Histórico de edição*. *Abrir* abre de novo o arquivo sob o cursor, e
*Excluir registro* o remove da lista.
