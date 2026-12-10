# O visualizador

`F3` mostra o arquivo sob o cursor sem alterá-lo. Ele abre na hora, por maior que seja o arquivo.

![O visualizador com um arquivo Python, o texto colorido e a posição no arquivo na moldura inferior](shots/viewer.svg)

## Teclas

| Tecla | O que faz |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Rolam |
| `F2` | Quebra as linhas longas, ou deixa de quebrá-las |
| `F4` | Alterna entre texto, hex e dump |
| `F5` | Vai para um endereço |
| `F6` | Troca o filtro de caracteres |
| `F7` | Busca; `Shift+F7` busca de novo, `Ctrl+F7` para trás |
| `Shift+F3` | Mostra um arquivo Markdown, HTML ou semelhante renderizado, ou como código-fonte |
| `Shift+F4` | Edita o arquivo |
| `Shift+F5` | Salva o arquivo com outro nome |
| `Shift+F6` | Escolhe a codificação em que o texto é lido |
| `Ctrl+T` | Acompanha o fim de um arquivo que está crescendo |
| `Ctrl+G` | Mostra apenas as linhas que contêm um texto |
| `Alt+PgDn` | Lista os arquivos visualizados antes |
| `Esc`, `F3` | Fecham o visualizador |

![O mesmo arquivo no modo hex: o deslocamento, os bytes e os caracteres que eles representam](shots/viewer-hex.svg)

Os mesmos comandos estão no menu *Visualizar*, que fica na barra de menus enquanto um visualizador está aberto.

No modo hex você pode alterar bytes: digite dígitos hexadecimais sobre eles, ou pressione `Tab` e digite
caracteres. `Shift+F2` grava as alterações no arquivo.

## Abrir um arquivo

| Tecla ou item | O que faz |
|---|---|
| `F3`, *Arquivo > Visualizar > Como está* | Mostra o arquivo sob o cursor da maneira que melhor convém ao seu tipo, veja abaixo |
| `Alt+F3`, *Arquivo > Visualizar > Visualização alternativa* | Mostra-o no visualizador do Navigator, nunca como tabela, como arquivo compactado ou com o programa de `viewers.ini` |
| *Arquivo > Visualizar > Como texto*, *Como hex* | Abre o visualizador no modo texto ou no modo hex |
| *Arquivo > Visualizar > Como banco de dados* | Abre um arquivo dBase ou SQLite como [tabela](#tabelas), qualquer que seja o nome |
| *Arquivo > Visualizar > Como planilha* | Abre um arquivo CSV ou TSV como tabela |
| *Arquivo > Visualizar > Abrir* | Mostra um arquivo escolhido numa [caixa de arquivos](dialogs.md#escolher-um-arquivo), sem precisar do gerenciador de arquivos |
| `Alt+PgDn` | Mostra um arquivo da lista dos arquivos visualizados antes |

`F3` abre um arquivo dBase, SQLite ou CSV como tabela e entra num arquivo compactado, como faz `Enter`. Caso
contrário, quando `viewers.ini` indica um programa para o arquivo, esse programa o mostra ([associações de
arquivos](user-menu.md#associações-de-arquivos)); senão, o visualizador do Navigator. Com *Visualizador interno*
desmarcado na página [Sistema](settings.md#sistema) das configurações, `F3` executa o programa de `viewers.ini`, ou
então `$PAGER`.

`F3` sobre um diretório calcula o tamanho de tudo o que há nele.

## O que é mostrado de forma especial

Alguns arquivos são mostrados como algo diferente do seu texto. `Shift+F3`, ou *Visualizar > Visão renderizada*,
alterna entre isso e o próprio texto do arquivo; uma marca na moldura inferior, como `{Markdown}`, aparece riscada
enquanto você vê o texto, e um clique nela também alterna.

![Um arquivo Markdown mostrado como página: um título sublinhado, um parágrafo, uma lista com marcadores e uma tabela, e {Markdown} na moldura inferior](shots/markup-view.svg)

- **Markdown e HTML** são mostrados como uma página: títulos, listas, tabelas, citações e blocos
  de código diagramados, e parágrafos ajustados à largura da janela. Seu terminal pode abrir um link da página.
  A busca com `F7` procura no texto do próprio arquivo e mostra o lugar na página.
- Com o [plugin](plugins.md) *documents*, **arquivos reStructuredText, EPUB, Word e OpenDocument** também são mostrados como uma
  página, e **um PDF** como o seu texto, página por página: as imagens dele ficam de fora, e `F7` não encontra o texto
  de um PDF, que está compactado dentro do arquivo.
- **A arte ANSI** (`.ans`) é pintada nas suas próprias cores, como uma tela do DOS ou uma BBS a desenhava: os seus
  blocos e linhas da página de código 437, as suas dezesseis cores VGA e os seus movimentos do cursor. `Shift+F3`
  mostra em vez disso os seus códigos de escape.
- **Uma imagem** é desenhada como imagem num terminal capaz disso, pelo protocolo gráfico do kitty ou por sixel. A
  maioria dos tipos de imagem precisa do pacote Python Pillow (`pip install navigator-fm[images]`); sem ele, só um
  PNG no kitty é desenhado. Nos demais casos são mostrados os bytes da imagem. `--graphics` na [linha de
  comando](command-line.md#cores-e-caracteres) diz o que o terminal sabe fazer quando perguntar a ele não dá
  certo.
- **JSON, YAML, TOML, XML e listas de propriedades** abrem como texto, e `Shift+F3` os mostra como uma [árvore de
  dados](#a-árvore-de-dados).
- **Arquivos dBase, SQLite e CSV** abrem como uma [tabela](#tabelas) de registros, numa janela própria.

Um arquivo maior que 4 MB, ou uma imagem maior que 64 MB, é mostrado como texto. As configurações
[Tipos de visualização](settings.md#tipos-de-visualização) dizem quais tipos são mostrados de forma especial, e por quais
máscaras de arquivo.

## Visualização rápida

`Ctrl+Q` mostra o arquivo sob o cursor no lugar do outro painel, e acompanha o cursor conforme ele se move. `Tab`
leva o teclado para a visualização, onde funcionam as teclas do visualizador.

![Visualização rápida no lugar do painel direito: o texto do arquivo LICENSE sob o cursor do painel esquerdo](shots/quick-view.svg)

## Buscar

`F7` busca no arquivo. `Shift+F7` busca de novo e `Ctrl+F7` busca para trás.

![A caixa Localizar do visualizador: o texto, o mesmo texto em bytes hexadecimais, as opções e a direção](shots/viewer-find.svg)

- *Buscar* é o texto a procurar. *Hex* é a mesma busca escrita como bytes em dígitos hexadecimais; digite na linha
  que for mais conveniente para o que você procura.
- *Maiúsc./minúsc.* distingue letras maiúsculas de minúsculas.
- *Palavras inteiras* ignora o texto quando ele faz parte de uma palavra maior.
- *Direção*: *Para a frente*, rumo ao fim do arquivo, ou *Para trás*, rumo ao início.

A busca num arquivo grande mostra o seu progresso, e *Parar*, `Esc` ou `Enter` a encerram.

## Ir para um endereço

`F5` no modo hex pede um *Endereço*, uma posição no arquivo escrita em hexadecimal, e mostra o arquivo a partir
dali.

## Filtrar linhas

`Ctrl+G`, ou *Visualizar > Filtrar linhas*, mostra apenas as linhas que contêm um texto.

![A caixa Filtrar linhas: o texto error e as opções Expressão regular, Maiúsc./minúsc. e Inverter](shots/filter-lines.svg)

- *Expressão regular* toma o texto como uma expressão regular.
- *Maiúsc./minúsc.* distingue letras maiúsculas de minúsculas.
- *Inverter (linhas que não casam)* mostra as linhas que não o contêm.

## A árvore de dados

`Shift+F3` num arquivo JSON, YAML, TOML, XML ou de lista de propriedades mostra os dados como uma árvore, e
`Shift+F3` de novo volta ao texto. A linha de baixo é o caminho do nó sob o cursor.

![A árvore de dados de um arquivo JSON: as chaves e os valores, os ramos panels e servers abertos, e .panels, o caminho do nó sob o cursor, embaixo](shots/data-tree.svg)

| Tecla | O que faz |
|---|---|
| `F7` | Busca nas chaves e nos valores; `Shift+F7` busca de novo |
| `Ctrl+S` | Encontra uma chave enquanto você a digita |
| `Ctrl+Ins` | Copia o caminho do nó para a área de transferência |
| `Ctrl+Shift+C` | Copia o valor do nó para a área de transferência |
| `Shift+F4` | Edita o arquivo |
| `Esc` | Fecha a janela |

O menu *Dados* tem os mesmos comandos, e também *Expandir tudo*.

## Buscar numa tabela

`F7` na tabela busca um texto nos registros. `Shift+F7` repete a busca.

- *Texto a buscar* é o texto a procurar.
- *Maiúsc./minúsc.* distingue letras maiúsculas de minúsculas.
- *Escopo*: *No campo do cursor* procura apenas na coluna em que está o cursor, *Em todos os campos* em todas as
  colunas.
- *Direção*: *Para a frente*, do cursor rumo ao último registro, *Para trás*, rumo ao primeiro, ou *Escopo
  inteiro*, a partir do primeiro registro.

## Tabelas

Um arquivo dBase, SQLite ou CSV abre como uma tabela de registros.

![Um arquivo CSV como tabela: uma linha de cabeçalho com cinco colunas e oito registros, e 1/8 na moldura inferior](shots/table-view.svg)

- `F2` mostra a estrutura da tabela: os campos e os seus tipos.
- `F3` num campo memo mostra o texto do memo numa caixa, onde funcionam as teclas do visualizador.
- `F6` num arquivo SQLite pede uma consulta. Só é executada uma consulta que lê; o arquivo nunca é alterado.
- `Shift+F6` num arquivo CSV ou TSV define como ele é dividido em células: o *Delimitador* (*Vírgula*, *Ponto e
  vírgula*, *Tabulação*, *Barra vertical* ou *Outro*, com o caractere digitado ao lado), se a *Primeira linha é
  cabeçalho*, e a *Codificação*.
