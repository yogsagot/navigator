# Painéis

O gerenciador de arquivos mostra dois painéis lado a lado, cada um listando os arquivos de um diretório. Um deles
é o ativo: tem a barra do cursor, e os comandos atuam sobre os seus arquivos e costumam oferecer o diretório do
outro painel como o lugar onde colocar o resultado.

![Um painel: primeiro os diretórios, depois os arquivos com os seus tamanhos, e três linhas sobre o arquivo sob o cursor](shots/panel.svg)

## Como se mover

| Tecla | O que faz |
|---|---|
| `Tab` | Passa para o outro painel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Move o cursor |
| `Enter` | Entra em um diretório ou arquivo compactado, executa um programa ou abre um arquivo |
| `Backspace`, `Ctrl+PgUp` | Vai para o diretório pai |
| `Ctrl+\` | Vai para o diretório raiz |
| `Ctrl+R` | Lê o diretório de novo |
| `Alt+Backspace` | Lista os diretórios por onde você passou |
| `Alt+=` | Mostra o mesmo diretório no outro painel |
| `Ctrl+U` | Troca os dois painéis de lugar |

Digitar letras escreve na linha de comando abaixo dos painéis; veja [a linha de comando](console.md).

Um painel lê o seu diretório de novo por conta própria quando algo muda nele.

## Modos de exibição

`Ctrl+Y` alterna entre três modos de exibição de um painel:

![Um painel no modo detalhado: o nome, o tamanho, os atributos e a data de cada arquivo em colunas](shots/panel-detailed.svg)

- *Simples*: nomes e tamanhos.
- *Detalhado*: nomes com tamanho, atributos, dono e data em colunas. `Alt+K` escolhe as colunas.
- *Lista*: só os nomes, em várias colunas.

Nos modos simples e detalhado, `Left` e `Right` rolam os nomes longos. No modo detalhado, um clique no título de
uma coluna ordena por essa coluna, e um segundo clique inverte a ordem.

`Ctrl+H` mostra ou oculta os arquivos ocultos, e `Alt+I` mostra ou oculta as linhas abaixo da listagem.

## Ordenação

`Alt+B` escolhe a ordem de um painel: por nome, extensão, tamanho, hora, atributos, dono ou tipo, em qualquer dos
dois sentidos, ou sem ordenação. Os diretórios são listados antes dos arquivos.

## Marcar arquivos

Os comandos atuam sobre os arquivos marcados ou, quando nenhum está marcado, sobre o arquivo sob o cursor.

| Tecla | O que faz |
|---|---|
| `Ins`, ou `Space` com a linha de comando vazia | Marca ou desmarca o arquivo e desce |
| `Gray +` | Marca os arquivos que correspondem a uma máscara |
| `Gray -` | Desmarca os arquivos que correspondem a uma máscara |
| `Gray *` | Inverte as marcas |
| `Ctrl+A` | Marca tudo |

Com o mouse, o botão do meio marca um arquivo, e arrastar com ele marca todos os arquivos por onde passa. `Shift`
ou `Ctrl` com um clique esquerdo marca do cursor até o arquivo clicado.

As linhas abaixo da listagem dizem quantos arquivos estão marcados e o tamanho total deles.

## Busca rápida

`Ctrl+S` inicia uma busca pelo nome: digite as primeiras letras e o cursor vai para o primeiro nome que começa
com elas. `Ctrl+S` de novo vai para o seguinte. `Esc` termina a busca; qualquer outra tecla a termina e faz o que
faz normalmente, de modo que `Enter` entra direto no diretório encontrado.

## Copiar pela área de transferência

`Ctrl+C` copia a seleção e `Ctrl+X` a recorta; `Ctrl+V` em outro diretório cola os arquivos ali, perguntando como
[Copiar e mover](file-operations.md#copiar-e-mover) perguntam. `Esc` esquece os arquivos. Essas teclas atuam sobre
o painel enquanto a linha de comando está vazia.

## O outro lado

O lado que não está ativo pode mostrar outra coisa no lugar do painel:

| Tecla | O que mostra |
|---|---|
| `Ctrl+T` | Uma árvore de diretórios |
| `Ctrl+Q` | Uma visualização rápida do arquivo sob o cursor |
| `Ctrl+L` | [Informações](#o-painel-de-informações) sobre o diretório, o disco e o arquivo sob o cursor |

A mesma tecla traz o painel de volta. `Ctrl+F1` e `Ctrl+F2` ocultam o lado esquerdo e o direito, `Ctrl+P` oculta
o lado que não está ativo, e `Alt+Left` e `Alt+Right` movem a divisória entre os lados.

`Alt+F12` passa para as colunas de Miller: uma fileira de colunas estreitas, uma para cada diretório do caminho,
com uma prévia do que está sob o cursor.

![Colunas de Miller: o diretório src, o diretório navkit dentro dele com widget.py sob o cursor, e o início do texto de widget.py](shots/miller.svg)

## O painel de informações

`Ctrl+L` coloca informações sobre o painel ativo no lugar do outro painel, e `Ctrl+L` de novo traz o painel de
volta. Ele acompanha o painel ativo enquanto você se move:

![O painel de informações: o diretório e os seus totais, o arquivo sob o cursor com o tipo, tamanho, horas, atributos, dono e links, o tamanho do disco, o espaço livre e o rótulo, e a memória](shots/info-panel.svg)

- o nome do diretório, e quantos arquivos ele contém e o tamanho deles;
- o arquivo sob o cursor: o tipo, tamanho, horas, atributos, dono, número de links e inode. Uma imagem, um som, um
  vídeo, um PDF e um programa recebem mais: o tamanho em pixels, a duração, os fluxos, as páginas ou as bibliotecas
  de que um programa precisa. O que um som ou um vídeo recebe requer o `ffprobe` do FFmpeg;
- o sistema de arquivos em que o diretório está: o tamanho, o espaço livre e o dispositivo ou rótulo. Em um
  servidor, o servidor e como a conexão é feita; em um arquivo compactado, o arquivo compactado;
- a memória do computador, quanto os programas ainda podem usar e quanto o próprio Navigator ocupa;
- o arquivo de informações do diretório, `DirInfo` ou `File_ID.DIZ`, quando existe.

Quando há mais do que cabe, `Tab` leva o teclado para dentro dele para rolá-lo com as setas, `PgUp` e `PgDn`; a
roda do mouse também o rola. A página [Painel de info](settings.md#painel-de-info) das configurações escolhe quais
linhas são mostradas.

## Mais de um gerenciador de arquivos

`Ctrl+F3` abre outra janela de gerenciador de arquivos. Veja [Janelas](windows.md) para passar de uma janela a
outra.

## Máscaras de arquivo

Várias caixas aceitam uma máscara de arquivo. Uma máscara é um ou mais padrões separados por `;`, em que `*`
representa qualquer texto e `?` qualquer caractere único. Um padrão que começa com `-` exclui o que corresponde a
ele, e o último padrão que corresponde a um nome decide: `*;-*.bak` são todos os arquivos, exceto os backups.

## Opções do painel

`Alt+S`, ou *Painel > Configurar painel*, define como o painel ativo lista os seus arquivos. As mesmas escolhas
para cada novo painel estão na página *Padrões do painel* das [configurações](settings.md#padrões-do-painel).

- *Ordenar por* escolhe a ordem: por nome, extensão, tamanho, hora, atributos, dono ou tipo, ou sem ordenação.
  *Ordem inversa* a inverte.
- *Tamanho de diretórios* calcula o tamanho de cada diretório e o mostra.
- *Arquivo atual*, *Arquivos selecionados*, *Totais* e *Espaço livre* escolhem as linhas mostradas abaixo da
  listagem.
- *Realce de arquivos* colore os arquivos pelo tipo.
- *Executáveis primeiro* e *Compactados primeiro* listam esses arquivos antes dos outros.
- *Máscara* limita o painel aos arquivos que correspondem a uma [máscara](#máscaras-de-arquivo).

## Filtro

`Alt+Del`, ou *Painel > Seleção > Filtro avançado*, escolhe quais arquivos o painel mostra pelas extensões. A
caixa lista `*` e uma máscara para cada extensão encontrada no diretório.

![A caixa Filtro: uma máscara para cada extensão do diretório, duas delas marcadas](shots/filter.svg)

- `Space` ou `Ins` marca uma máscara e passa para a seguinte. `+` marca todas, `-` nenhuma, e `*` inverte as
  marcas.
- *Mostrar* faz o painel mostrar as máscaras marcadas ou, quando nenhuma está marcada, a que está sob o cursor.
- *Ocultar* faz o painel deixá-las de fora.
- *Fechar* fecha a caixa. Ela continua aberta depois de *Mostrar* e *Ocultar*, para que você possa continuar
  escolhendo.

Escolher `*` mostra tudo de novo.

## Localizar arquivo

`Alt+F7`, ou *Arquivo > Localizar*, procura arquivos pelo nome e pelo conteúdo.

![A caixa Localizar arquivo: uma máscara de arquivo, o texto a localizar, opções e o escopo](shots/find-file.svg)

- *Máscara* indica quais nomes procurar. Uma palavra simples, sem `*` e sem ponto, encontra todos os nomes que
  começam com ela.
- *Texto* limita a busca aos arquivos que contêm o texto. Deixe-o vazio para buscar só pelo nome.

### Opções

- *Busca avançada* aplica também os limites definidos com o botão *Filtros*.
- *Maiúsc./minúsc.* distingue as letras maiúsculas das minúsculas no texto.
- *Busca recursiva* procura também nos subdiretórios.
- *Palavras inteiras* ignora o texto que faz parte de uma palavra mais longa.
- *Expressão regular* lê o texto como uma expressão regular, que pode corresponder através de várias linhas.

### Escopo

- *Disco inteiro* busca no disco inteiro em que o painel está.
- *Diretório atual* busca no diretório do painel.
- *Todas as unidades* busca em todos os discos.

### Os resultados

Os arquivos encontrados são listados no painel, com o título *Busca:* e a máscara. Você pode visualizá-los,
editá-los, copiá-los e excluí-los ali como quaisquer outros arquivos; a linha abaixo do painel diz em que diretório
cada um está. `Enter` em `..` volta ao diretório a partir do qual você buscou.

### Busca avançada

O botão *Filtros* define limites que se aplicam enquanto *Busca avançada* está marcada:

- *Data posterior a* e *Data anterior a* limitam os arquivos pela data em que foram alterados. As datas são
  escritas ano-mês-dia, como `2026-01-31`.
- *Tamanho maior que* e *Tamanho menor que* os limitam pelo tamanho.
- *Tipo* os limita a executáveis, links simbólicos, arquivos ocultos, arquivos somente leitura ou links quebrados.

*Limpar tudo* remove todos os limites.

### Substituir em arquivos

`Alt+Shift+F7` abre a mesma caixa com uma linha a mais, *Substituir por*. Ela encontra os arquivos da mesma
maneira e substitui o texto em cada um deles.

## Criar um arquivo de lista

`Alt+L`, ou *Painel > Criar arquivo de lista*, grava os nomes dos arquivos marcados em um arquivo de texto.

![A caixa Criar arquivo de lista: o nome da lista, uma ação para cada arquivo e duas opções](shots/make-list.svg)

- *Nome* é o arquivo a gravar. Se ele já existe, você é perguntado se deseja substituí-lo ou acrescentar ao final
  dele.
- *Ação*, quando preenchida, transforma a lista em um script: uma linha por arquivo, com o nome do arquivo inserido
  no texto que você der. Várias linhas por arquivo são separadas por `;`.
- *Gravar caminhos no arquivo de lista* grava o caminho completo de cada arquivo, não só o nome.
- *Decidir automaticamente se gravar caminhos* grava um caminho só para um arquivo que não está no próprio
  diretório do arquivo de lista.

Em uma ação, estes representam partes do nome de cada arquivo:

| Você escreve | Vira |
|---|---|
| `!` | O nome sem a extensão |
| `.!` | A extensão, com o ponto |
| `!\` | O diretório do arquivo, terminado em `/` |
| `!/` | O diretório do arquivo, sem a `/` final |
| `!!` | Um `!` |

Uma ação sem nenhum destes recebe o nome do arquivo acrescentado ao final: `cp` vira `cp nome`.

## Selecionar grupo

`Gray +` marca os arquivos do painel que correspondem a uma [máscara de arquivo](#máscaras-de-arquivo), e `Gray -` os
desmarca. Eles são também *Selecionar grupo* e *Desselecionar grupo* no menu *Painel*.

![A caixa Selecionar, com uma máscara de arquivo e a opção Exceto a máscara](shots/select-group.svg)

*Exceto a máscara* inverte a máscara: os arquivos que não correspondem a ela são marcados ou desmarcados.

## Configurar colunas

`Alt+K`, ou *Painel > Configurar colunas*, escolhe o que o modo detalhado mostra ao lado de cada nome: *Tamanho*,
*Atributos*, *Links*, *Proprietário* e *Data*.

![A caixa Configurar colunas, com Tamanho e Data marcados](shots/columns-setup.svg)

- *OK* mostra as colunas marcadas.
- *Resumido* mostra só os nomes.
- *Completo* mostra todas as colunas, exceto *Links*.

As colunas com que um novo painel começa estão na página [Colunas](settings.md#colunas) das configurações.

## Localizar duplicados

*Painel > Localizar duplicados* procura, sob o diretório do painel, arquivos com o mesmo conteúdo e os lista no
painel, como faz uma busca.

![A caixa Localizar duplicados: uma máscara de arquivo para imagens, um tamanho mínimo e Buscar em subdiretórios marcado](shots/find-duplicates.svg)

- *Máscara* escolhe quais arquivos são comparados.
- *Tamanho mínimo* deixa de fora os arquivos menores.
- *Buscar em subdiretórios* procura também nos diretórios abaixo.

Os grupos que desperdiçam mais espaço vêm primeiro, e os arquivos de um grupo ficam juntos, seja qual for a
ordenação do painel. Nada é marcado: marque as cópias que você não quer e exclua-as com `F8`. Os links simbólicos
são ignorados, e dois nomes de um mesmo arquivo ligados por link físico não contam como duplicados.

## Comando para o painel

`Alt+Y`, ou *Painel > Executar no painel*, executa um comando do shell no diretório do painel e lista os arquivos
que ele imprime, um nome de arquivo por linha, como a listagem do painel. Serve para comandos que respondem
"quais arquivos?":

![A caixa Comando para o painel com git ls-files --modified digitado](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Uma linha de comando que começa com `|` faz o mesmo sem a caixa.

## Histórico de diretórios

`Alt+BkSp`, ou *Painel > Histórico de diretórios*, lista os diretórios por onde os painéis passaram, o último
primeiro. *Ir para* abre o que está sob o cursor no painel ativo, e *Excluir registro* o remove da lista.

![A caixa Histórico de diretórios: sete diretórios, o último visitado primeiro, e os botões Ir para, Excluir registro e Cancelar](shots/directory-history.svg)

## Lembrar um diretório

*Painel > Lembrar para este diretório* guarda a ordenação, o modo de exibição e a máscara de arquivo que o painel
mostra agora, e os usa sempre que um painel estiver nesse diretório. *Também para os subdiretórios* mostra todos os
diretórios abaixo da mesma maneira, a menos que um deles seja lembrado por si mesmo.

*Lista de diretórios lembrados* mostra os diretórios lembrados. `Enter` vai para um deles, e `Del` o esquece.
