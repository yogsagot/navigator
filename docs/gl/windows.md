# Xanelas

Os xestores de ficheiros, os visores, os editores e as ferramentas abren cada un unha xanela propia no escritorio. O menú *Xanela* ordénaas.

## Traballar coas xanelas

| Tecla | Que fai |
|---|---|
| `F9` | Pasa á xanela seguinte |
| `Shift+F9` | Pasa á xanela anterior |
| `Alt+0` | Lista as xanelas |
| `Alt+Z` | Amplía a xanela a todo o escritorio, e volve |
| `Ctrl+F5` | Move a xanela coas frechas, ou dimensiónaa con `Shift` e as frechas; `Enter` déixaa aí, `Esc` devólvea |
| `Ctrl+F4` | Pecha a xanela |

*Xanela > Mosaico* e *Fervenza* ordenan todas as xanelas dunha vez, e *Pechar todo* péchaas todas. Co rato, arrastre unha xanela polo bordo superior, dimensiónea pola esquina inferior dereita e faga clic nunha xanela para traela ao primeiro plano.

Cada xanela ten un número, que se mostra na lista de xanelas.

## Dúas vistas dun texto

*Xanela > Nova vista*, ou *Editor > Ficheiro > Nova vista*, abre unha segunda xanela co texto do editor que está diante. Ambas mostran o mesmo texto: o que escriba nunha aparece na outra, e comparten un historial de desfacer e un gardado. Cada unha ten o seu propio cursor, desprazamento e bloque, de modo que pode traballar en dous lugares dun ficheiro longo á vez.

## Operacións en segundo plano

Unha copia, un movemento ou un borrado pódese enviar ao segundo plano con *Fondo* na súa caixa de progreso. Unha porcentaxe na barra de menú indica entón canto levan, e un `?` que esperan unha resposta. *Xanela > Operación en segundo plano*, ou un clic na porcentaxe, volve traer a caixa de progreso; se hai máis dunha operación en marcha, primeiro lístaas, a máis antiga primeiro, co cursor sobre unha que espera unha resposta.

## Gardar o escritorio

*Opcións > Gardar escritorio* garda as xanelas que están abertas: cada xanela do xestor de ficheiros cos directorios, vistas e ordenación dos seus paneis, cada editor co seu ficheiro e posición, cada visor co seu ficheiro e posición, cada táboa co seu rexistro, a xanela da árbore, a xanela Volumes, a calculadora, o calendario, e onde está cada xanela. *Opcións > Cargar escritorio* pecha as xanelas abertas agora e devolve as gardadas; o panel activo queda no directorio no que está agora, salvo que *Conservar o directorio* estea marcada na páxina [Arranque](settings.md#arranque) da configuración. Con *Gardar o escritorio automaticamente* marcada alí, o escritorio gárdase ao saír e restitúese no seguinte inicio; os directorios indicados na [liña de ordes](command-line.md) teñen preferencia sobre os gardados.

## Lista de xanelas

`Alt+0`, ou *Xanela > Lista*, lista as xanelas abertas, a que está diante primeiro.

![A caixa Xestor de xanelas coa lista de catro xanelas: un editor, un visor, a calculadora e o xestor de ficheiros](shots/window-list.svg)

- *OK*, ou `Enter`, vai á xanela que está baixo o cursor.
- Un díxito vai directamente á xanela con ese número.
- *Pechar* pecha a xanela que está baixo o cursor. A lista queda aberta, para poder pechar varias.
- *Cancelar* deixa todo como está.

## Paleta de ordes

`Alt+Shift+P`, ou *Paleta de ordes* no menú `≡`, lista todas as ordes que se poden aplicar onde está: os elementos dos menús, incluídos os propios da xanela activa, e as ordes que só executa unha tecla. Cada unha móstrase coa súa tecla, e a que non se pode executar agora aparece en gris.

![A paleta de ordes con «copy» escrito e as tres ordes que coinciden](shots/command-palette.svg)

Escriba unhas poucas letras dunha orde, en orde, para reducir a lista. `Enter` executa a orde que está baixo o cursor, e `Esc` pecha a lista.
