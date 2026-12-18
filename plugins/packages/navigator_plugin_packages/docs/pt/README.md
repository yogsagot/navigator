# Pacotes

O plugin packages diz de qual pacote instalado um arquivo veio e permite navegar pelo que cada pacote instalou. Ele lê
o próprio banco de dados de pacotes do sistema: o do dpkg no Debian e no Ubuntu, o do pacman no Arch, o do rpm no
Fedora e no openSUSE.

## A coluna Pacote

A caixa *Configurar colunas* (`Alt+K`) tem uma coluna *Pacote* para a visão detalhada, desligada de início: o pacote que
instalou cada arquivo. Arquivos que nenhum pacote instalou, e diretórios que vários pacotes compartilham, não mostram
nada. `Alt+B` (ordem) tem *por pacote*.

Na primeira vez que a coluna é mostrada, o banco de dados de pacotes é lido em segundo plano, o que leva alguns
segundos num sistema com muitos pacotes; a coluna é preenchida quando isso termina. Ele só é lido de novo depois que
pacotes são instalados ou removidos.

## Pacote deste arquivo

*Pacote deste arquivo* no menu de clique direito de um arquivo (em *Plugins*) diz qual pacote o instalou, com sua
versão, e oferece listar todos os arquivos desse pacote como uma listagem de busca, para exibi-los ou copiá-los; `..`
volta ao diretório.

Num sistema em que `/bin` é um link para `/usr/bin`, um arquivo é encontrado qualquer que seja o caminho, dos dois, que
seu pacote listou.

## Pacotes instalados

`Utilitários > Conexão > Pacotes instalados...`, ou o endereço `pkg:///`, abre um painel com todos os pacotes
instalados, com o tamanho instalado de cada um. Dentro de um pacote ficam os arquivos que ele instalou, em seus
diretórios, como estão no disco agora: `F3` exibe um e `F5` o copia para fora. Nada pode ser alterado ali.

Nesse painel, *Ir para o arquivo no disco* no menu de clique direito (em *Plugins*) leva o painel ao arquivo, onde ele
realmente está.
