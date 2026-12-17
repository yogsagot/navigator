# Git

O complemento git trae git a Navigator: o estado de cada ficheiro e a rama nos paneis, e as ferramentas de git de
PyCharm -- a historia dun repositorio coas súas ramas, unha xanela para preparar e facer commit dos cambios, e a caixa
das ramas. Traballa co repositorio no que está o panel activo e executa el mesmo a orde `git`, así que só precisa de
git instalado e nada máis.

| Orde | Tecla | Que abre |
|---|---|---|
| `Utilidades > Complementos > Git > Historial` | `Ctrl+Shift+G` | [O historial](#o-historial) |
| `Utilidades > Complementos > Git > Commit...` | `Alt+Shift+G` | [A xanela de commit](#a-xanela-de-commit) |
| `Utilidades > Complementos > Git > Ramas...` | `Ctrl+Shift+B` | [Ramas](#ramas) |

Unha tecla que xa usa outro complemento ou os seus propios atallos de teclado queda libre;
`Opcións > Configuración > Atallos de teclado` amosa as teclas das xanelas baixo *Historial de Git* e *Commit de Git*.
Fóra dun repositorio as ordes aparecen en gris e o menú di por que. O menú contextual dun ficheiro nun panel (co botón
dereito, baixo *Complementos*) ten *Git: historial deste ficheiro*, que abre o historial só dese ficheiro.

## O historial

As ramas están á esquerda: *Todas as ramas*, a que está activa (*HEAD*), as locais, as remotas agrupadas por remoto e
as etiquetas. `Enter` sobre unha amosa a súa historia.

Os commits están á dereita, os máis novos arriba, cada un co grafo de commits, as ramas e etiquetas que apuntan a el,
o asunto, o autor, a data e o hash curto. O que se escribe vai á liña *Filtro* que hai enriba deles, que deixa só os
commits cuxo asunto, autor ou hash conteña cada palabra escrita. O historial le tantos commits como diga
`Opcións > Configuración xeral > Git` (1000 ao principio).

Debaixo dos commits están o que hai baixo o cursor (o seu hash, autor, data e mensaxe completa) e os ficheiros que
cambiou. `Enter` ou `F3` sobre un ficheiro amósao xunto á súa versión de antes do commit.

| Tecla | Que fai |
|---|---|
| `Tab`, `Shift+Tab` | Move entre as ramas, os commits e os ficheiros |
| `Enter` | Nunha rama, amosa a súa historia; nun commit, vai aos seus ficheiros; nun ficheiro, amosa os seus cambios |
| `F3` | O ficheiro baixo o cursor xunto á súa versión de antes do commit |
| `Ctrl+A` | A historia de todas as ramas |
| `Ctrl+R` | Le de novo o repositorio |
| `Esc` | Pecha a xanela |

## A xanela de commit

Os cambios da árbore de traballo, baixo *Conflitos*, *Preparados*, *Cambios* e *Sen seguimento*, cada ficheiro coa
letra que lle dan os paneis: `M` modificado, `A` engadido, `D` eliminado, `R` renomeado, `?` sen seguimento, `U` en
conflito. Un ficheiro cambiado tanto no que está preparado como despois aparece dúas veces.

| Tecla | Que fai |
|---|---|
| `Space`, `Ins` | Prepara o ficheiro baixo o cursor, ou retírao se xa está preparado; na cabeceira dun grupo, o grupo enteiro. Preparar un ficheiro en conflito márcao como resolto |
| `Gray +`, `Gray -` | Prepara todos os cambios, retira todo o preparado |
| `Enter`, `F3` | O ficheiro xunto á súa outra versión: un ficheiro preparado xunto ao de HEAD, os demais xunto ao preparado |
| `F4` | Edita o ficheiro |
| `Ctrl+Enter` | Fai o commit |
| `Ctrl+R` | Le de novo a árbore de traballo |

Escriba a mensaxe na liña *Mensaxe*, ou enteira no editor de Navigator con *Mensaxe...*: gárdea alí e a xanela
recóllea. Marque *Emendar* para cambiar o último commit en vez de facer un novo; unha mensaxe baleira énchese entón
coa do último commit. *Commit* aparece en gris ata que hai algo preparado e hai unha mensaxe. *Reverter...* desfai,
despois de preguntar, os cambios do ficheiro baixo o cursor (ou dun grupo enteiro, na súa cabeceira); os ficheiros
aos que git non fai seguimento quedan intactos.

A xanela le de novo a árbore de traballo cada vez que Navigator garda un ficheiro ou remata de copiar, mover ou
borrar.

Outros complementos poden engadir ao menú *Git* da xanela xeitos de escribir a mensaxe: *Suxerir mensaxe
(Asistente)...* do complemento assistant escribe unha a partir do que está preparado.

## Ramas

Unha caixa coas ramas: o seu título é a rama activa, e despois veñen *Nova rama...*, *Cambiar a etiqueta ou
revisión...*, as ramas locais e as remotas. Ao escoller unha rama ábrese o que se pode facer con ela:

- *Cambiar a* cambia a ela. Unha rama remota obtense como unha nova rama local que a segue.
- *Nova rama desde...* crea unha rama que comeza alí e cambia a ela.
- *Fusionar na actual* fusiónaa na rama activa. Se a fusión se detén por conflitos, unha caixa avísao: resólvaos,
  prepare os ficheiros na xanela de commit e faga o commit.
- *Renomear...* renomea unha rama local.
- *Eliminar* elimina unha rama local despois de preguntar. Unha rama con commits que non están en ningunha outra só se
  elimina despois dunha segunda pregunta.

Cando git se nega (por exemplo, se hai cambios na árbore de traballo que un cambio de rama sobrescribiría), amósase a
súa propia mensaxe. Despois de cada cambio, os paneis e as xanelas abertas do complemento len de novo o repositorio.

## Estado nos paneis

Nunha árbore de traballo de git, cada ficheiro e directorio que lista un panel remata nunha letra, coas cores das
entradas *VCS* de `Opcións > Cores`:

| Letra | Significado |
|---|---|
| `M` | Modificado |
| `A` | Engadido (preparado) |
| `D` | Eliminado |
| `R` | Renomeado ou copiado |
| `?` | Sen seguimento |
| `!` | Ignorado |
| `U` | Sen fusionar: un conflito por resolver |

Un directorio toma a letra máis forte do que cambiou debaixo del (`U`, despois `M`, `D`, `R`, `A`, `?`); un ficheiro
ignorado non di nada do seu directorio. O título do panel nomea a rama, con canto vai por diante e por detrás do seu
upstream (`main ↑2↓1`; unha HEAD separada amosa o seu commit), e a axuda emerxente do título di o mesmo con palabras.
A rama retírase antes de que o camiño quede demasiado curto para lerse.

Git lese despois de cada listaxe, nun fío propio do complemento, así que un `git status` lento nunca detén un panel.
Con *Actualizar paneis automát.* activado (`Opcións > Xestor de ficheiros > Configurar`), un `git add` ou un
`git commit` feito fóra de Navigator vese de inmediato. Só se le o disco local, nunca un arquivo nin unha listaxe
*Buscar:*.

## Configuración

`Opcións > Configuración xeral > Git`:

| Opción | Que fai |
|---|---|
| *Commits lidos de cada vez* | Cantos commits le o historial |
| *Debuxar o grafo de commits* | O grafo xunto aos asuntos |
| *Abrir o historial con todas as ramas* | O historial comeza coa historia de todas as ramas; se non, coa rama activa |
| *Estado de Git* | A letra de cada ficheiro e a rama nos paneis ([Estado nos paneis](#estado-nos-paneis)) |
