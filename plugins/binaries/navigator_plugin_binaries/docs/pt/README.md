# Binários

O plugin binaries mostra o que é um executável ou uma biblioteca. `F3` sobre um deles o abre como uma árvore, do mesmo
jeito que `F3` mostra os dados de um arquivo JSON: abra um ramo com `Enter` ou `Right`, busque com `F7`, copie um
valor com `Ctrl+Shift+C`. `Shift+F3` passa para os bytes do arquivo, e `Alt+F3` mostra os bytes desde o início.

Um arquivo é reconhecido pelos seus primeiros bytes, não pelo nome, então um programa sem extensão também abre:

| Tipo | De onde vem |
|---|---|
| ELF | Linux, os BSDs e a maioria dos outros sistemas Unix: programas, bibliotecas `.so`, objetos `.o`, módulos do kernel |
| PE | Windows e EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS e iOS, incluindo arquivos universais que contêm várias arquiteturas |

## O que a árvore contém

- **Arquivo**: o caminho, o tamanho e o tipo.
- **Cabeçalho**: 32 ou 64 bits, a ordem dos bytes, o processador, o tipo (programa, biblioteca, objeto), o ponto de
  entrada. Para ELF, também o interpretador do programa (o ligador dinâmico).
- **Cabeçalhos de programa**, **Seções** (ELF, PE), **Comandos de carga** e **Segmentos** (Mach-O): onde cada parte
  fica no arquivo e na memória.
- **Dinâmica** (ELF): as bibliotecas de que precisa, o seu próprio soname e os seus caminhos de execução (run paths).
- **Bibliotecas necessárias**: cada biblioteca que ele carrega, e onde ela seria encontrada neste computador, ou *não
  encontrada*. Para ELF, isso é o que o ligador dinâmico faria: os caminhos de execução, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` e os diretórios padrão, pegando só uma biblioteca do mesmo processador e tamanho. **Todas as
  bibliotecas carregadas** segue também as necessidades das próprias bibliotecas, como faz o `ldd`, sem executar
  nada. Para um arquivo do Windows, procura-se só no seu próprio diretório.
- **Símbolos**, **Símbolos dinâmicos** (ELF, Mach-O), **Importações** e **Exportações** (PE): cada nome, o seu tipo e
  o seu endereço, ou *indefinido* quando outra biblioteca o fornece.
- **Strings**: as sequências de texto legível no arquivo, como o `strings` as encontra, cada uma sob o seu
  deslocamento.
- **Problemas**: o que não pôde ser lido, quando o arquivo está danificado ou truncado. O que pôde ser lido é mostrado
  mesmo assim.

Um arquivo grande é lido sob uma caixa *Lendo arquivo*, que `Esc` cancela. Só os arquivos no disco são lidos assim;
em outra unidade `F3` mostra os bytes.

O menu de contexto de um painel (em *Plugins*) tem *Informações binárias* sobre um arquivo executável ou uma
biblioteca, que abre a árvore mesmo quando `F3` está definido para mostrar os bytes.

## Configurações

`Opções > Configurações > Binários`:

| Configuração | O que faz |
|---|---|
| *F3 abre as informações de um executável* | Desligado, `F3` mostra os bytes de um binário como faz com qualquer arquivo; o menu de contexto (em *Plugins*) ainda abre a árvore |
| *Cadeia mais curta* | O menor número de caracteres seguidos contado como uma cadeia (6 de início) |
| *Máximo de cadeias listadas* | O maior número de cadeias que a árvore contém (50000 de início); 0 não lista nenhuma e lê mais rápido |
