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
