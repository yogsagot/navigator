# Etiquetas

O complemento de etiquetas permite etiquetar ficheiros e directorios con palabras propias ("traballo", "facturas", "para
ler") e atopalos de novo pola etiqueta. As etiquetas son as que usa Dolphin de KDE: gárdanse con cada ficheiro no seu
atributo estendido `user.xdg.tags`, de modo que unha etiqueta posta en Navigator vese en Dolphin e viceversa, e viaxan
co ficheiro cando se copia ou se move a un disco do mesmo tipo.

## Ver as etiquetas

- Un nome etiquetado leva un `•` despois nos paneis.
- O cadro *Configurar columnas* (`Alt+K`) ten unha columna *Etiquetas...* para a vista detallada, desactivada ao principio,
  que lista as etiquetas de cada ficheiro.
- `Alt+B` (orde) ten *por etiquetas*: primeiro os ficheiros etiquetados, agrupados polas súas etiquetas, e ao final os
  que non teñen ningunha.

## Etiquetar

Seleccione os ficheiros (ou poña o cursor nun) e escolla `Utilidades > Complementos > Etiquetas > Etiquetar...`, ou
*Etiquetas...* no menú do botón dereito do panel (en *Complementos*). O cadro mostra as etiquetas que comparten todos os
ficheiros, separadas por comas. Cámbieas e prema `Enter`:

- unha etiqueta que engada engádese a cada ficheiro seleccionado;
- unha etiqueta que quite quítase de cada ficheiro seleccionado;
- as outras etiquetas de cada ficheiro quedan como están.

Baleirar a liña quita as etiquetas compartidas. Unha etiqueta non pode conter unha coma.

As etiquetas escríbense igual que os atributos dos ficheiros (`Alt+E`), así que un complemento que protexa os seus
ficheiros pode rexeitalo, e ofrécese *Como root* onde lle falten permisos. `Ficheiro > Desfacer` (`Ctrl+Z`) devolve as
etiquetas a como estaban.

## Buscar por etiqueta

`Utilidades > Complementos > Etiquetas > Buscar por etiqueta...` pide unha etiqueta e lista cada ficheiro e directorio
baixo o directorio do panel que a ten, sen distinguir maiúsculas e minúsculas (`Red` atopa `red`). A lista é unha
lista de resultados da busca: traballe cos ficheiros como en calquera panel, e `..` lévao de volta.

## Onde funcionan as etiquetas

Só nos ficheiros do disco deste ordenador, e só onde o sistema de ficheiros garda atributos estendidos. Os sistemas de
ficheiros habituais de Linux gárdanos (ext4, Btrfs, XFS, e tmpfs nos núcleos recentes); as unidades FAT e exFAT non, e
algunhas unidades de rede compartidas tampouco. Un ficheiro alí simplemente non ten etiquetas. Os arquivos e os paneis
remotos tampouco teñen.
