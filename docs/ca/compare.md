# Comparació

## Comparar directoris

*Plafó > Compara directoris* compara per nom els fitxers dels dos plafons.

![El quadre Compara directoris: què comparar i què fer amb els fitxers que difereixen](shots/compare-directories.svg)

- *Compara la mida*, *Compara l'hora*, *Compara els atributs* i *Compara el contingut* trien què fa que dos fitxers
  del mateix nom es considerin iguals. Només *Compara el contingut* llegeix els fitxers, i triga més.
- *Selecciona* marca, a cada plafó, els fitxers que no tenen parella a l'altre. Copiar els fitxers marcats a l'altre
  costat posa al dia l'altre directori.
- *Desmarca* treu les marques d'aquests fitxers.
- *Finestra, recursiu* compara els directoris amb tot el que contenen, i obre la finestra Sincronitza.

## Sincronitzar

La finestra Sincronitza llista tots els fitxers que només són a un costat o que difereixen, amb el directori del
plafó esquerre a l'esquerra. Cada fila té una acció: copiar a la dreta, copiar a l'esquerra, suprimir o ometre. La
finestra en proposa una, i el menú *Sincronitza* la canvia per a la fila que hi ha sota el cursor o per a totes les
files alhora.

![La finestra Sincronitza: tres fitxers que difereixen, cadascun amb la direcció en què es copiaria, i les mides i dates als dos costats](shots/synchronize.svg)

- *Sincronitza*, `F5`, duu a terme les accions, preguntant primer.
- *Compara fitxers*, `Enter` o `F3`, mostra els dos fitxers de la fila un al costat de l'altre.
- *Torna a comparar*, `Ctrl+R`, torna a llegir els dos directoris.
- *Mostra només l'esquerra*, *Mostra només la dreta*, *Mostra els diferents* i *Mostra els idèntics* trien quines
  files es llisten.
- *Vista en arbre*, `Ctrl+T`, llista les files com un arbre de directoris.
- *Opcions* defineix com es comparen els fitxers, i una [màscara de fitxers](panels.md#màscares-de-fitxers) per als fitxers
  que es miren.

### Opcions

*Opcions* a la finestra Sincronitza defineix què es compara i com. *OK* torna a comparar els dos directoris.

- *Màscara* tria els fitxers que es miren; buida, compara tot. Els patrons se separen amb `;`. Un `-` davant d'un
  patró n'exclou els fitxers, i un `/` darrere'n anomena directoris: `*.py;-.git/`.
- *Les hores són iguals* diu com de properes han de ser dues hores: *Exactament, al segon*, *Dins de 2 segons (FAT)*
  o *Dins d'un minut (FTP)*.
- *O separades exactament una hora* també pren com a iguals les hores separades per una hora, que és el que fa un
  canvi d'horari d'estiu en un disc FAT.
- *Asimètric: la dreta copia l'esquerra* proposa suprimir el que només té el costat dret, i copiar a la dreta tots
  els fitxers que difereixen, sigui quin sigui el més nou.

## Comparar fitxers

*Fitxer > Compara fitxers* mostra dos fitxers un al costat de l'altre amb les diferències marcades. Pren els dos
fitxers marcats del plafó actiu. Si no n'hi ha cap de marcat, pren el fitxer que hi ha sota el cursor i el fitxer del
mateix nom a l'altre plafó, o, quan no n'hi ha cap amb aquest nom, el fitxer que hi ha sota el cursor de l'altre
plafó.

![Dues versions d'un fitxer una al costat de l'altra, amb les línies canviades i afegides marcades](shots/compare-files.svg)
