# Controle de versão

O plugin de controle de versão marca arquivos nos painéis para cópias de trabalho do Mercurial, Subversion e Jujutsu,
do mesmo modo que o plugin git os marca para o git. Num diretório de uma cópia de trabalho, cada entrada alterada
recebe uma letra depois do nome, nas cores das entradas *VCS* de `Opções > Cores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Adicionado |
| `D` | Excluído, ou ausente do disco |
| `R` | Renomeado, ou substituído |
| `U` | Em conflito |
| `?` | Não rastreado (Mercurial e Subversion; o Jujutsu rastreia todos os arquivos) |
| `!` | Ignorado, quando isso é pedido nas configurações |

Um diretório recebe a letra mais forte do que mudou abaixo dele, de modo que você pode seguir uma alteração de cima
para baixo.

As letras são lidas executando `hg status`, `svn status` ou `jj diff --summary` em segundo plano quando o painel lê o
seu diretório: o painel não espera por elas, e elas aparecem um instante depois. São lidas de novo sempre que o painel
é relido (`Ctrl+R`, depois de uma cópia, quando um arquivo é salvo). Nada é escrito na cópia de trabalho, e nada é
pedido a um servidor: o status do Subversion é só o da cópia de trabalho. O Jujutsu primeiro registra as alterações da
cópia de trabalho, como todo comando `jj` faz.

O comando de cada tipo precisa estar instalado (`hg`, `svn`, `jj`); sem ele, as cópias de trabalho desse tipo
simplesmente não mostram letras.

## Jujutsu e git juntos

Um repositório Jujutsu criado com `jj git init --colocate` é também um repositório git, e as letras do plugin git
aparecem nele. O plugin deixa esse repositório para o git, a menos que *colocated_jj* esteja definido; então a letra
do Jujutsu também é mostrada, à esquerda da do git.

## Configurações

Em `navigator.ini`, em `[plugin_vcs]`:

| Configuração | O que faz |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Cada tipo ligado ou desligado (todos ligados de início) |
| `colocated_jj` | As letras do Jujutsu num repositório que também é do git (desligado de início) |
| `show_ignored` | Marcar arquivos ignorados com `!` (desligado de início: fica mais lento em cópias de trabalho grandes) |
