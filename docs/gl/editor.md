# O editor

`F4` abre no editor o ficheiro que está baixo o cursor. Todas as ordes están tamén no menú *Editor*, que aparece na
barra de menú mentres hai un editor aberto.

![O editor cun ficheiro Python: o texto coloreado, e a liña, a columna, o fin de liña e a codificación no marco inferior](shots/editor.svg)

## Teclas

| Tecla | Que fai |
|---|---|
| `F2` | Gardar |
| `Shift+F2` | Gardar con outro nome |
| `Ctrl+F4` | Pechar o editor; pregunta antes se o texto cambiou |
| `Alt+Backspace` | Desfacer |
| `Alt+Shift+Backspace` | Refacer |
| `Ctrl+Y` | Eliminar a liña |
| `Ctrl+Backspace` | Eliminar a palabra da esquerda |
| `Ctrl+N` | Inserir unha liña |
| `F7`, `Ctrl+F7` | [Buscar e substituír](#buscar-e-substituír) |
| `Alt+G` | [Ir a unha liña](#ir-a-unha-liña) |
| `Alt+PgUp` | Listar os ficheiros editados antes |

## Abrir un ficheiro

| Tecla ou entrada | Que abre |
|---|---|
| `F4` | O ficheiro que está baixo o cursor |
| `Alt+F4`, `Ctrl+K`, *Ficheiro > Editar > Edición alternativa* | O ficheiro que está baixo o cursor no outro editor: véxase abaixo |
| `Shift+F4`, *Ficheiro > Editar > Editar ficheiro novo* | Un ficheiro que se indica nunha [caixa de ficheiros](dialogs.md#escoller-un-ficheiro). Un nome que aínda non existe créase ao gardar |
| *Ficheiro > Editar > Abrir* | Un ficheiro que se escolle nunha caixa de ficheiros, sen precisar o xestor de ficheiros. Un nome que aínda non existe créase ao gardar |
| `Alt+PgUp` | Un ficheiro da lista de ficheiros editados antes |

`F4` usa o editor de Navigator, e *Edición alternativa* outro programa: o que `editors.ini` indica para o ficheiro
([asociacións de ficheiros](user-menu.md#asociacións-de-ficheiros)) ou, se non, unha lista dos editores instalados no
terminal, como `vim` ou `nano`, e o que se escolla execútase nunha xanela propia. Coa opción *Editor interno*
desmarcada na páxina [Sistema](settings.md#sistema) da configuración, as dúas teclas intercámbianse: `F4` executa o
programa de `editors.ini` ou, se non, `$EDITOR`, e *Edición alternativa* usa o editor de Navigator. `Ctrl+K` está aí
porque moitos xestores de xanelas pechan o terminal con `Alt+F4`.

`F4` sobre un directorio abre os seus [atributos de ficheiro](file-operations.md#atributos-do-ficheiro).

Un ficheiro editado antes ábrese onde o deixou.

## Bloques e portapapeis

Manteña premida `Shift` mentres move o cursor, ou arrastre co rato, para marcar un bloque.

| Tecla | Que fai |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copiar o bloque |
| `Shift+Del`, `Ctrl+X` | Cortar o bloque |
| `Shift+Ins`, `Ctrl+V` | Pegar |
| `Ctrl+Del` | Eliminar o bloque |
| `Alt+Shift+I`, `Alt+Shift+O` | Sangrar e quitar a sangría do bloque |
| `Alt+Shift+U`, `Alt+Shift+L` | Pasar o bloque a maiúsculas, a minúsculas |
| `Alt+T` | Ordenar as liñas do bloque |
| `Alt+H` | Ocultar ou amosar o bloque |

[Copiar e pegar](clipboard.md) explica que teclas de copiar e pegar funcionan en cada terminal.

O submenú *Opcións* cambia o comportamento desta xanela, como a sangría automática, os números de liña e o realce de
sintaxe. O co que comeza un editor novo establécese na páxina [Editor/Visor](settings.md#editorvisor) da
configuración.

## Buscar e substituír

`F7` busca texto e `Ctrl+F7` substitúeo. `Shift+F7` repite a última busca, coa substitución incluída.

A caixa ábrese cunha suposición do que se busca: o texto marcado se está nunha soa liña ou, se non, a palabra que
está baixo o cursor.

![A caixa Substituír do editor: o texto a buscar, o texto novo, opcións, dirección, ámbito e orixe](shots/editor-replace.svg)

- *Texto a buscar* é o texto que se busca. `Down` na liña abre o historial das buscas anteriores.
- *Texto novo*, ao substituír, é o que se pon no seu lugar.

### Opcións

- *Distinguir maiúsculas* diferencia as maiúsculas das minúsculas.
- *Só palabras completas* salta unha coincidencia que forme parte dunha palabra máis longa.
- *Preguntar ao substituír* pregunta antes de cada substitución: *Si*, *Non*, *Todas* para esta e todas as seguintes,
  ou *Cancelar*.

### Onde buscar

- *Dirección*: *Cara a diante*, cara ao final do texto, ou *Cara a atrás*, cara ao seu comezo.
- *Ámbito*: *Global* busca en todo o texto, *Texto seleccionado* só no bloque marcado.
- *Orixe*: *Todo o ámbito* comeza no principio do ámbito, *Desde o cursor* no cursor.

### Substituír

*Aceptar* substitúe a primeira coincidencia. *Cambiar todo* substitúe todas e di cantas se substituíron. Cada
substitución pode desfacerse por separado.

### A barra de busca

`Ctrl+F` e `Ctrl+R` abren unha barra dentro da xanela do editor en vez dunha caixa. Busca mentres se escribe, ilumina
todas as coincidencias da pantalla e pode buscar por expresión regular.

## Ir a unha liña

![A caixa Ir á liña con 120, o último número escrito, na súa liña](shots/go-to-line.svg)

`Alt+G` pide un número de liña e pon o cursor nela. As liñas cóntanse desde 1. A caixa ábrese co último número que
se escribiu.

## Marxes

![A caixa Formatar marxes: a marxe esquerda 0, a dereita 72 e a sangría do parágrafo 4](shots/margins.svg)

*Editor > Parágrafo > Marxes* establece os tres números entre os que traballa o formato de parágrafos. Aplícanse só a
esta xanela do editor; os valores iniciais veñen da configuración do editor.

- *Marxe esquerda* é a columna na que comeza cada liña.
- *Marxe dereita* é a última columna que pode alcanzar unha liña.
- *Parágrafo* é a columna na que comeza a primeira liña dun parágrafo.

Para formatar un parágrafo, márqueo como bloque e prema `Alt+J` para xustificalo, `Alt+L` para aliñalo coa marxe
esquerda, `Alt+R` coa dereita ou `Alt+C` para centralo. Todo o bloque trátase como un só parágrafo.

## Realce de sintaxe

O editor e o visor colorean o texto dun programa, dunha páxina web, dun ficheiro de configuración e de moitos máis
segundo o que é cada parte. O coloreado que recibe un ficheiro decídese polo seu nome, en `highlight.ini`, e, para un
script sen extensión coñecida, pola súa primeira liña, como `#!/bin/sh`: *Opcións > Editar ficheiro de realce* abre
ese ficheiro no editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Cada sección é unha [máscara de ficheiros](panels.md#máscaras-de-ficheiros). A primeira sección que coincide co ficheiro e
  indica un `lexer` escolle a linguaxe; a un ficheiro que ningunha sección toma, Pygments tenta adiviñarlle a
  linguaxe.
- `lexer` nomea a linguaxe como a nomea Pygments (`python3 -m pygments -L lexers` lístaas). `none` non colorea nada;
  `auto` deixa que Pygments adiviñe polo nome e polo contido.
- Unha sección tamén pode fixar as opcións do editor para eses ficheiros, cos nomes que teñen na sección `[editor]`
  de `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` e outras. Cada unha vén da primeira sección coincidente que a fixa. Os comentarios do propio ficheiro
  listan todas. Un ficheiro editado antes conserva as opcións coas que se deixou.

Para unha soa xanela, *Editor > Tipo de ficheiro* (`Ctrl+Shift+H`) escolle outra linguaxe, e *Editor > Opcións >
Realce de sintaxe* desactiva e activa o coloreado. As cores son as do tema.

## Vista previa dividida

*Editor > Opcións > Vista previa dividida* (`Ctrl+Shift+P`, ou `‖` no marco inferior) amosa un ficheiro Markdown ou
HTML renderizado á dereita do seu texto, como o amosa a [vista de marcado](viewer.md#o-que-se-mostra-de-xeito-especial) de
`F3`, e mantense ao día co que se escribe. O lado renderizado segue o texto: a súa parte superior é aquela na que
está a primeira liña do texto que se ve na pantalla. Arrastre a liña entre os dous lados para facer calquera deles
máis ancho; un dobre clic divídeos de novo a partes iguais. A entrada aparece en gris para outros ficheiros. Un
ficheiro ábrese de novo coa división como a deixou.

![O editor cun ficheiro Markdown: o texto á esquerda, as mesmas notas renderizadas á dereita](shots/editor-preview.svg)

## Servidores de linguaxe

Un servidor de linguaxe é un programa que entende unha linguaxe -- Python, C, Rust, Go, TypeScript e outras -- e di
que está mal nun texto mentres se escribe. Coa opción *Editor > Opcións > Servidor de linguaxe* activada, o editor
abre o texto no servidor do seu tipo de ficheiro, envíalle o que se escribe e subliña o que o servidor informa. Coa
opción *Números de liña* activada, unha marca xunto ao número amosa a liña: un erro, un aviso ou unha nota.

O servidor tamén coñece os nomes do texto: onde se define cada un, onde se usa e que é.

| Tecla | Que fai |
|---|---|
| `Alt+Down` | Ir ao seguinte problema, e dar a volta ata o primeiro; a súa mensaxe amósase ao pasar |
| `Alt+Up` | Ir ao anterior |
| `F12` | Ir a onde se define o nome que está baixo o cursor, abrindo o seu ficheiro se é outro -- nun proxecto, nunha lapela da xanela do proxecto; se hai varios lugares, ofrécense nunha caixa |
| `Shift+F12` | Todos os lugares onde se usa o nome que está baixo o cursor, nunha caixa; escolla un para ir a el |
| `Ctrl+Alt+Left` | Volver a onde se tomou o último `F12` ou a última referencia; de novo, ao anterior |
| `Ctrl+Shift+I` | O que o servidor di sobre o nome que está baixo o cursor -- o seu tipo, a súa documentación -- xunto a el, ata a seguinte tecla |
| `Ctrl+Space` | Os nomes que poden ir no cursor, nunha caixa debaixo del; escribir reduce a lista, `Enter` pon o escollido no lugar do nome comezado. Se só hai un, entra de seguida |
| `Ctrl+Shift+Space` | A chamada na que está o cursor: os seus parámetros, co que se está escribindo destacado |
| `Ctrl+Alt+L` | Dar formato ao texto como o fai o servidor: sangrías, espazos en branco, quebras de liña. Cun bloque marcado, só as súas liñas, se o servidor pode |
| `Shift+F6` | Renomear o nome que está baixo o cursor: pide o nome novo e despois cámbiao en todos os sitios onde se usa |
| `Alt+Enter` | O que o servidor ofrece facer aquí -- corrixir o problema que está baixo o cursor, ordenar as importacións -- nunha caixa; escolla unha para facelo |

O que isto cambia cámbiase no editor, nunca directamente no disco: un ficheiro ao que chega o cambio e que non está
aberto ábrese nunha xanela propia, co texto cambiado e sen gardar, para que o poida mirar e gardar -- ou desfacelo
alí, un paso por ficheiro. Unha compleción que precisa unha importación tráea tamén, no mesmo paso de desfacer.

Unha parte vén por si soa mentres se escribe: despois dun `.` ábrese a caixa de nomes, e despois dun `(` os
parámetros da chamada amósanse xunto ao cursor e pasan dun a outro ao teclear as comas -- que
caracteres fan isto depende do servidor.

Todo está en *Editor > Servidor de linguaxe* e, cun clic dereito no texto, en *Ferramentas do servidor de linguaxe*,
con *Problemas* (`Ctrl+Alt+P`), que lista todos os problemas nunha caixa para escoller un. Deter o rato sobre unha
palabra subliñada amosa tamén a súa mensaxe. `Ctrl+Shift+I` e `Ctrl+Shift+Space` só chegan a Navigator nun terminal
que fale o protocolo de teclado de kitty; noutros, use o menú.

A opción está desactivada nun editor novo; *Servidor de linguaxe* en *Opcións > Configuración > Editor/Visor*
actívaa para todos. Que servidor se executa para cada ficheiro dícoo `lsp.ini`, xunto a `navigator.ini`, que se abre
con *Opcións > Editar ficheiro de servidores de linguaxe*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada sección é unha [máscara de ficheiros](panels.md#máscaras-de-ficheiros); a primeira que coincide co ficheiro escolle o
  servidor.
- `command` é a liña de ordes do servidor. Baleira, ou `none`, significa que non hai servidor para eses ficheiros.
- `language` é o nome da linguaxe como o coñecen os servidores.
- `roots` nomea os ficheiros ou cartafoles que marcan o cartafol superior dun proxecto, buscados desde o cartafol do
  ficheiro cara arriba. Iníciase un servidor por proxecto, compartido por todos os ficheiros del, e detense un minuto
  despois de pechar o seu último ficheiro.

O ficheiro lista os servidores habituais: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` e `jdtls`. Non forman parte de Navigator: instale os que queira. Se un
non está instalado, dícese unha soa vez, cando un ficheiro o pide por primeira vez. Só se abren nun servidor os
ficheiros do disco; un ficheiro dunha unidade remota ou dun arquivo edítase como antes.

## Proxectos

![Un proxecto: a árbore do seu cartafol á esquerda, dous ficheiros en lapelas e o texto do segundo](shots/project.svg)

*Ficheiro > Proxectos > Abrir...* escolle un cartafol dunha [árbore](trees.md#cambiar-de-directorio) e ábreo como
proxecto: unha xanela do editor cos ficheiros do cartafol nunha árbore á esquerda e unha lapela para cada ficheiro
aberto enriba do texto. O cartafol pode estar no disco ou en calquera lugar que alcance un panel, como un servidor
SFTP, un arquivo ou un contedor; un ficheiro doutra unidade tráese e devólvese ao gardalo, como fai `F4` alí.

| Tecla ou rato | Que fai |
|---|---|
| `Enter` ou dobre clic sobre un ficheiro da árbore | Abrilo nunha lapela, ou traer a súa lapela ao primeiro plano |
| `Enter` sobre un directorio, `+`, `-` | Abrir ou pechar a póla |
| `Alt+F1` | Pasar entre a árbore e o texto |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A lapela seguinte, a anterior |
| Un clic nunha lapela | Amosar o seu ficheiro |
| Un clic no `×` dunha lapela | Pechala; pregunta antes se o texto cambiou |
| Arrastrar unha lapela | Movela ao longo da tira |
| Un clic dereito nunha lapela | *Pechar*, *Pechar todo*, *Pechar as outras* |
| Arrastrar a liña entre a árbore e o texto | Facer a árbore máis ancha ou máis estreita; un dobre clic devólvea ao seu sitio |
| `Ctrl+R`, `Ctrl+H` na árbore | Ler a árbore de novo; amosar ou ocultar os ficheiros de punto |

Cada lapela garda o seu propio cursor, bloque, marcadores e desfacer, e `F2`, a busca e o menú *Editor* actúan sobre a
lapela que se ve. `Ctrl+F2` garda todas as lapelas cambiadas. Pechar a xanela pregunta por cada ficheiro cambiado,
un tras outro.

*Ficheiro > Proxectos > Lista...* lista os proxectos abertos antes, o máis novo primeiro, como o fai a lista de
ficheiros editados antes (`Space` fixa un, `Delete` esquécese del). Un proxecto ábrese de novo como o deixou: as súas
lapelas, a que se ve, o lugar de cada ficheiro, o ancho da árbore e as súas pólas abertas. Os últimos cinco proxectos
abertos aparecen tamén ao final do propio menú *Proxectos*, numerados do `1` ao `5`.
