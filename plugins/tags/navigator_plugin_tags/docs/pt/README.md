# Tags

O plugin tags permite aplicar a arquivos e diretórios tags com palavras suas ("trabalho", "faturas", "para ler") e
encontrá-los de novo pela tag. As tags são as mesmas que o Dolphin do KDE usa: ficam guardadas junto com cada arquivo
no atributo estendido `user.xdg.tags`, então uma tag dada no Navigator aparece no Dolphin e vice-versa, e elas
acompanham o arquivo quando ele é copiado ou movido no mesmo tipo de disco.

## Ver as tags

- Um nome com tags tem um `•` depois dele nos painéis.
- A caixa *Configurar colunas* (`Alt+K`) tem uma coluna *Tags* para a visão detalhada, desligada no início, que lista
  as tags de cada arquivo.
- `Alt+B` (ordem) tem *por tags*: os arquivos com tags primeiro, agrupados pelas suas tags, e os sem tags por último.

## Aplicar tags

Selecione os arquivos (ou ponha o cursor em um) e escolha `Utilitários > Plugins > Tags > Tag...`, ou *Tags...* no
menu de clique direito do painel (em *Plugins*). A caixa mostra as tags que todos os arquivos têm em comum, separadas
por vírgulas. Altere-as e pressione `Enter`:

- uma tag que você adiciona é adicionada a cada arquivo selecionado;
- uma tag que você remove é tirada de cada arquivo selecionado;
- as outras tags de cada arquivo ficam como estão.

Limpar a linha tira as tags em comum. Uma tag não pode conter vírgula.

As tags são gravadas como os atributos de arquivo (`Alt+E`), então um plugin que protege seus arquivos pode recusar a
gravação, e *Como root* é oferecido onde você não tem permissão. `Arquivo > Desfazer` (`Ctrl+Z`) devolve as tags como
estavam.

## Procurar por tag

`Utilitários > Plugins > Tags > Procurar por tag...` pede uma tag e lista todo arquivo e diretório abaixo do diretório
do painel que a tenha, sem distinguir maiúsculas de minúsculas (`Red` encontra `red`). A lista é uma listagem de
busca, como a de *Localizar arquivo*: trabalhe com os arquivos como em qualquer painel, e `..` leva você de volta.

## Onde as tags funcionam

Só em arquivos no disco deste computador, e só onde o sistema de arquivos guarda atributos estendidos. Os sistemas de
arquivos usuais do Linux guardam (ext4, Btrfs, XFS, e tmpfs em kernels recentes); unidades FAT e exFAT não, e alguns
compartilhamentos de rede também não. Um arquivo ali simplesmente não tem tags. Arquivos compactados e painéis
remotos também não têm.
