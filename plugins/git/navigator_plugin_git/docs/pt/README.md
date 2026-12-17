# Git

O plugin git traz o git para o Navigator: o status de cada arquivo e o ramo nos painéis, e as ferramentas git do
PyCharm -- o histórico de um repositório com seus ramos, uma janela para preparar e fazer commit das alterações, e a
caixa de ramos. Ele trabalha no repositório em que está o painel ativo e executa ele mesmo o comando `git`, então
precisa apenas do git instalado.

| Comando | Tecla | O que abre |
|---|---|---|
| `Utilitários > Plugins > Git > Log` | `Ctrl+Shift+G` | [O Log](#o-log) |
| `Utilitários > Plugins > Git > Commit...` | `Alt+Shift+G` | [A janela de Commit](#a-janela-de-commit) |
| `Utilitários > Plugins > Git > Ramos...` | `Ctrl+Shift+B` | [Ramos](#ramos) |

Uma tecla que outro plugin ou os seus próprios atalhos de teclado já usam fica livre;
`Opções > Configuração > Atalhos de teclado` lista as teclas das janelas em *Histórico Git* e *Commit Git*. Fora de um
repositório os comandos ficam acinzentados, e o menu diz por quê. O menu de contexto de um arquivo num painel tem (em
*Plugins*) *Git: histórico deste arquivo*, que abre o Log só desse arquivo.

## O Log

Os ramos ficam à esquerda: *Todos os ramos*, o que está em checkout (*HEAD*), os locais, os remotos agrupados por
remoto, e as tags. `Enter` num deles mostra o seu histórico.

Os commits ficam à direita, os mais recentes primeiro, cada um com o grafo de commits, os ramos e tags que apontam para
ele, seu assunto, autor, data e hash curto. O que se digita vai para a linha *Filtro* acima deles, que mantém os
commits cujo assunto, autor ou hash contém cada palavra digitada. O Log lê tantos commits quanto
`Opções > Configurações > Git` indicar (1000 no início).

Abaixo dos commits ficam o que está sob o cursor (seu hash, autor, data e a mensagem inteira) e os arquivos que ele
alterou. `Enter` ou `F3` num arquivo o mostra lado a lado com a sua versão anterior ao commit.

| Tecla | O que faz |
|---|---|
| `Tab`, `Shift+Tab` | Passar entre os ramos, os commits e os arquivos |
| `Enter` | Num ramo, mostrar seu histórico; num commit, ir para seus arquivos; num arquivo, mostrar suas alterações |
| `F3` | O arquivo sob o cursor ao lado da sua versão anterior ao commit |
| `Ctrl+A` | O histórico de todos os ramos |
| `Ctrl+R` | Ler o repositório de novo |
| `Esc` | Fechar a janela |

## A janela de Commit

As alterações da árvore de trabalho, em *Conflitos*, *Preparados*, *Alterações* e *Não rastreados*, cada arquivo com a
letra que os painéis lhe dão: `M` modificado, `A` adicionado, `D` excluído, `R` renomeado, `?` não rastreado, `U` em
conflito. Um arquivo alterado tanto no que está preparado como depois aparece duas vezes.

| Tecla | O que faz |
|---|---|
| `Space`, `Ins` | Preparar o arquivo sob o cursor, ou tirá-lo da preparação se já estiver preparado; no cabeçalho de um grupo, o grupo inteiro. Preparar um arquivo em conflito o marca como resolvido |
| `Gray +`, `Gray -` | Preparar todas as alterações, tirar tudo da preparação |
| `Enter`, `F3` | O arquivo ao lado da sua outra versão: um arquivo preparado ao lado da de HEAD, os outros ao lado da preparada |
| `F4` | Editar o arquivo |
| `Ctrl+Enter` | Fazer commit |
| `Ctrl+R` | Ler a árvore de trabalho de novo |

Escreva a mensagem na linha *Mensagem*, ou a mensagem inteira no editor do Navigator com *Mensagem...*: salve-a lá, e
a janela a recebe de volta. Marque *Emendar* para alterar o último commit em vez de criar um novo; uma mensagem vazia é
então preenchida com a do último commit. *Commit* fica acinzentado até que algo esteja preparado e haja uma mensagem.
*Reverter...* desfaz, depois de perguntar, as alterações do arquivo sob o cursor (ou de um grupo inteiro, no seu
cabeçalho); os arquivos que o git não rastreia não são tocados.

A janela lê a árvore de trabalho de novo sempre que o Navigator salva um arquivo ou termina de copiar, mover ou
excluir.

Outros plugins podem acrescentar ao menu *Git* da janela outras formas de escrever a mensagem: *Sugerir mensagem
(Assistente)...* do plugin assistente escreve uma a partir do que está preparado.

## Ramos

Uma caixa dos ramos: o que está em checkout é o seu título, depois vêm *Novo ramo...*, *Checkout de tag ou
revisão...*, os ramos locais e os remotos. Escolher um ramo abre o que se pode fazer com ele:

- *Checkout* muda para ele. Um ramo remoto é posto em checkout como um novo ramo local que o segue.
- *Novo ramo a partir de...* cria um ramo que começa ali e faz checkout dele.
- *Mesclar no atual* o mescla no ramo em checkout. Quando a mesclagem para em conflitos, uma caixa avisa: resolva-os,
  prepare os arquivos na janela de Commit e faça o commit.
- *Renomear...* renomeia um ramo local.
- *Excluir* exclui um ramo local depois de perguntar. Um ramo cujos commits não estão em nenhum outro só é excluído
  depois de uma segunda pergunta.

Quando o git recusa (alterações na árvore de trabalho que um checkout sobrescreveria, por exemplo), a sua própria
mensagem é mostrada. Depois de cada mudança, os painéis e as janelas abertas do plugin leem o repositório de novo.

## Status nos painéis

Numa árvore de trabalho git, cada arquivo e diretório que um painel lista termina numa letra, nas cores das entradas
*VCS* de `Opções > Cores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Adicionado (preparado) |
| `D` | Excluído |
| `R` | Renomeado ou copiado |
| `?` | Não rastreado |
| `!` | Ignorado |
| `U` | Não mesclado: um conflito a resolver |

Um diretório recebe a letra mais forte do que mudou abaixo dele (`U`, depois `M`, `D`, `R`, `A`, `?`); um arquivo
ignorado não diz nada do seu diretório. O título do painel dá o nome do ramo, com quanto ele está à frente e atrás do
seu upstream (`main ↑2↓1`; um HEAD desanexado mostra o seu commit), e a dica do título diz o mesmo em palavras. O ramo
cede lugar antes que o caminho fique curto demais para ser lido.

O git é lido depois de cada listagem, na thread própria do plugin, de modo que um `git status` lento nunca segura um
painel. Com *Auto-atualizar painéis* ligado (`Opções > Gerenciador de arquivos > Opções`), um `git add` ou `git commit` feito fora
do Navigator é visto na hora. Só o disco local é lido, nunca um arquivo compactado nem uma listagem de *Busca:*.

## Configurações

`Opções > Configurações > Git`:

| Configuração | O que faz |
|---|---|
| *Commits lidos por vez* | Quantos commits o Log lê |
| *Desenhar o grafo de commits* | O grafo ao lado dos assuntos |
| *Abrir o histórico com todos os ramos* | O Log começa no histórico de todos os ramos; senão, no ramo em checkout |
| *Status do Git* | A letra de cada arquivo e o ramo nos painéis ([Status nos painéis](#status-nos-painéis)) |
