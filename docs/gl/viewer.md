# O visor

`F3` mostra o ficheiro que está baixo o cursor sen modificalo. Ábrese ao instante, por grande que sexa o ficheiro.

![O visor cun ficheiro Python, co texto en cores e a posición no ficheiro no marco inferior](shots/viewer.svg)

## Teclas

| Tecla | Que fai |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Desprazar |
| `F2` | Axustar as liñas longas á xanela, ou deixar de facelo |
| `F4` | Alternar entre texto, hex e volcado |
| `F5` | Ir a un enderezo |
| `F6` | Cambiar o filtro de caracteres |
| `F7` | Buscar; `Shift+F7` busca de novo, `Ctrl+F7` cara a atrás |
| `Shift+F3` | Mostrar un ficheiro Markdown, HTML ou semellante renderizado, ou como código fonte |
| `Shift+F4` | Editar o ficheiro |
| `Shift+F5` | Gardar o ficheiro con outro nome |
| `Shift+F6` | Escoller a codificación coa que se le o texto |
| `Ctrl+T` | Seguir o final dun ficheiro que está medrando |
| `Ctrl+G` | Mostrar só as liñas que coinciden cun texto |
| `Alt+PgDn` | Listar os ficheiros vistos antes |
| `Esc`, `F3` | Pechar o visor |

![O mesmo ficheiro en modo hex: o desprazamento, os bytes e os caracteres que son](shots/viewer-hex.svg)

As mesmas ordes están no menú *Ver*, que aparece na barra de menú mentres hai un visor aberto.

En modo hex pódense cambiar bytes: escriba díxitos hexadecimais sobre eles, ou prema `Tab` e escriba caracteres.
`Shift+F2` garda os cambios no ficheiro.

## Abrir un ficheiro

| Tecla ou entrada | Que fai |
|---|---|
| `F3`, *Ficheiro > Ver > Tal cal* | Mostra o ficheiro que está baixo o cursor da forma en que mellor se amosa o seu tipo, como se explica máis abaixo |
| `Alt+F3`, *Ficheiro > Ver > Vista alternativa* | Móstrao no visor de Navigator, nunca como táboa, como arquivo nin co programa de `viewers.ini` |
| *Ficheiro > Ver > Como texto*, *Como hex* | Abre o visor en modo texto ou en modo hex |
| *Ficheiro > Ver > Como base de datos* | Abre un ficheiro dBase ou SQLite como [táboa](#táboas), sexa cal for o seu nome |
| *Ficheiro > Ver > Como folla de cálculo* | Abre un ficheiro CSV ou TSV como táboa |
| *Ficheiro > Ver > Abrir* | Mostra un ficheiro que escolla nunha [caixa de ficheiros](dialogs.md#escoller-un-ficheiro), sen precisar o xestor de ficheiros |
| `Alt+PgDn` | Mostra un ficheiro da lista de ficheiros vistos antes |

`F3` abre un ficheiro dBase, SQLite ou CSV como táboa e entra nun arquivo, como fai `Enter`. En caso contrario,
cando `viewers.ini` indica un programa para o ficheiro, ese programa móstrao ([asociacións de ficheiros](user-menu.md#asociacións-de-ficheiros));
se non, móstrao o visor de Navigator. Coa opción *Visor interno* sen marcar na páxina [Sistema](settings.md#sistema)
da configuración, `F3` executa o programa de `viewers.ini` e, se non o hai, `$PAGER`.

`F3` sobre un directorio calcula o tamaño de todo o que contén.

## O que se mostra de xeito especial

Algúns ficheiros móstranse como algo distinto do seu texto. `Shift+F3`, ou *Ver > Vista de marcado*, alterna entre
iso e o texto do propio ficheiro; unha marca no marco inferior, como `{Markdown}`, aparece riscada mentres se ve
o texto, e un clic nela tamén alterna.

![Un ficheiro Markdown mostrado como páxina: un título subliñado, un parágrafo, unha lista con viñetas e unha táboa, e {Markdown} no marco inferior](shots/markup-view.svg)

- **Markdown e HTML** móstranse como unha páxina: títulos, listas, táboas, citas e bloques de
  código dispostos, e os parágrafos axustados ao ancho da xanela. O seu terminal pode abrir unha ligazón da páxina.
  A busca con `F7` busca no texto do propio ficheiro e mostra o lugar na páxina.
- Co [complemento](plugins.md) *documents*, **os ficheiros reStructuredText, EPUB, Word e OpenDocument** tamén se mostran como
  unha páxina, e **un PDF** como o seu texto, páxina a páxina: as imaxes que contén omítense, e `F7` non atopa o
  texto dun PDF, porque vai comprimido dentro do ficheiro.
- **A arte ANSI** (`.ans`) píntase nas súas propias cores, tal como a debuxaba unha pantalla de DOS ou unha BBS: os
  bloques e liñas da páxina de códigos 437, as dezaseis cores VGA e os movementos do cursor. `Shift+F3` amosa no seu
  lugar os seus códigos de escape.
- **Unha imaxe** debúxase como imaxe nun terminal que sexa quen de facelo, mediante o protocolo gráfico de kitty ou
  sixel. A maioría dos tipos de imaxe precisan o paquete de Python Pillow (`pip install navigator-fm[images]`);
  sen el só se debuxa un PNG en kitty. Noutros casos móstranse os bytes da imaxe. `--graphics` na
  [liña de ordes](command-line.md#cores-e-caracteres) indica o que o terminal pode facer cando preguntarllo falla.
- **JSON, YAML, TOML, XML e listas de propiedades** ábrense como texto, e `Shift+F3` móstraos como
  [árbore de datos](#a-árbore-de-datos).
- **Os ficheiros dBase, SQLite e CSV** ábrense como [táboa](#táboas) de rexistros nunha xanela propia.

Un ficheiro de máis de 4 MB, ou unha imaxe de máis de 64 MB, móstrase como o seu texto. A configuración
de [Tipos de visor](settings.md#tipos-de-visor) di que tipos se mostran de xeito especial e con que máscaras de ficheiro.

## Vista rápida

`Ctrl+Q` mostra o ficheiro que está baixo o cursor no lugar do outro panel, e segue o cursor cando se move. `Tab`
leva o teclado á vista, onde funcionan as teclas do visor.

![Vista rápida no lugar do panel dereito: o texto do ficheiro LICENSE que está baixo o cursor do panel esquerdo](shots/quick-view.svg)

## Buscar

`F7` busca no ficheiro. `Shift+F7` busca de novo e `Ctrl+F7` busca cara a atrás.

![A caixa de busca do visor: o texto, o mesmo texto como bytes hex, opcións e a dirección](shots/viewer-find.svg)

- *Buscar* é o texto que se quere atopar. *Hex* é a mesma busca escrita como bytes en díxitos hexadecimais; escriba
  na liña que mellor lle veña segundo o que busque.
- *Distinguir maiúsculas* distingue as letras maiúsculas das minúsculas.
- *Palabras completas* ignora o texto que forma parte dunha palabra máis longa.
- *Dirección*: *Cara adiante* cara ao final do ficheiro, ou *Cara a atrás* cara ao seu comezo.

A busca nun ficheiro grande mostra o seu avance, e *Parar*, `Esc` ou `Enter` detéñena.

## Ir a un enderezo

`F5` en modo hex pide un *Enderezo*, unha posición no ficheiro escrita en hex, e mostra o ficheiro desde ela.

## Filtrar liñas

`Ctrl+G`, ou *Ver > Filtrar liñas*, mostra só as liñas que conteñen un texto.

![A caixa Filtrar liñas: o texto error e as opcións Expresión regular, Distinguir maiúsculas e Inverter](shots/filter-lines.svg)

- *Expresión regular* toma o texto como unha expresión regular.
- *Distinguir maiúsculas* distingue as letras maiúsculas das minúsculas.
- *Inverter (as liñas que non coinciden)* mostra as liñas que non o conteñen.

## A árbore de datos

`Shift+F3` sobre un ficheiro JSON, YAML, TOML, XML ou de lista de propiedades mostra os seus datos como unha árbore,
e `Shift+F3` outra vez volve ao texto. A fila de abaixo é a ruta do nodo que está baixo o cursor.

![A árbore de datos dun ficheiro JSON: as súas claves e valores, as ramas panels e servers abertas, e .panels, a ruta do nodo que está baixo o cursor, abaixo](shots/data-tree.svg)

| Tecla | Que fai |
|---|---|
| `F7` | Buscar nas claves e nos valores; `Shift+F7` busca de novo |
| `Ctrl+S` | Atopar unha clave mentres se escribe |
| `Ctrl+Ins` | Copiar a ruta do nodo ao portapapeis |
| `Ctrl+Shift+C` | Copiar o valor do nodo ao portapapeis |
| `Shift+F4` | Editar o ficheiro |
| `Esc` | Pechar a xanela |

O menú *Datos* ten as mesmas ordes, e *Expandir todo*.

## Buscar nunha táboa

`F7` na táboa busca un texto nos rexistros. `Shift+F7` repite a busca.

- *Texto a buscar* é o texto que se quere atopar.
- *Distinguir maiúsculas* distingue as letras maiúsculas das minúsculas.
- *Ámbito*: *No campo do cursor* busca só na columna na que está o cursor, *Todos os campos* en todas as columnas.
- *Dirección*: *Cara adiante* desde o cursor cara ao último rexistro, *Cara a atrás* cara ao primeiro, ou *Todo o ámbito*
  desde o primeiro rexistro.

## Táboas

Un ficheiro dBase, SQLite ou CSV ábrese como táboa de rexistros.

![Un ficheiro CSV como táboa: unha fila de cabeceira de cinco columnas e oito rexistros, e 1/8 no marco inferior](shots/table-view.svg)

- `F2` mostra a estrutura da táboa: os seus campos e os seus tipos.
- `F3` sobre un campo memo mostra o texto do memo nunha caixa, onde funcionan as teclas do visor.
- `F6` sobre un ficheiro SQLite pide unha consulta. Só se executa unha consulta que le; o ficheiro nunca se modifica.
- `Shift+F6` sobre un ficheiro CSV ou TSV define como se divide en celas: o *Delimitador* (*Coma*, *Punto e coma*,
  *Tab*, *Pipe*, ou *Outro* co carácter escrito ao lado), se *A primeira fila é cabeceira* e a
  *Codificación*.
