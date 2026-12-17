# Binari

Il plugin binaries mostra che cos'è un eseguibile o una libreria. `F3` su uno di essi lo apre come albero, così come
`F3` mostra i dati di un file JSON: apri un ramo con `Enter` o `Right`, cerca con `F7`, copia un valore con
`Ctrl+Shift+C`. `Shift+F3` passa ai byte del file, e `Alt+F3` mostra i byte fin dall'inizio.

Un file viene riconosciuto dai suoi primi byte, non dal nome, quindi si apre anche un programma senza estensione:

| Tipo | Da dove viene |
|---|---|
| ELF | Linux, i BSD e la maggior parte degli altri sistemi Unix: programmi, librerie `.so`, oggetti `.o`, moduli del kernel |
| PE | Windows ed EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS e iOS, compresi i file universali che contengono più architetture |

## Che cosa contiene l'albero

- **File**: il percorso, la dimensione e il tipo.
- **Intestazione**: 32 o 64 bit, l'ordine dei byte, il processore, il tipo (programma, libreria, oggetto), il punto
  d'ingresso. Per ELF, l'interprete del programma (il linker dinamico).
- **Intestazioni di programma**, **Sezioni** (ELF, PE), **Comandi di caricamento** e **Segmenti** (Mach-O): dove si
  trova ogni parte nel file e in memoria.
- **Dinamica** (ELF): le librerie di cui ha bisogno, il suo soname e i suoi percorsi di esecuzione.
- **Librerie richieste**: ogni libreria che carica e dove verrebbe trovata su questo computer, oppure *non trovata*.
  Per ELF è ciò che farebbe il linker dinamico: i percorsi di esecuzione, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` e le
  directory predefinite, accettando solo una libreria dello stesso processore e della stessa dimensione. **Tutte le
  librerie caricate** segue anche le dipendenze delle librerie stesse, come fa `ldd`, senza eseguire nulla. Per un
  file Windows si cerca solo nella sua directory.
- **Simboli**, **Simboli dinamici** (ELF, Mach-O), **Importazioni** ed **Esportazioni** (PE): ogni nome, il suo tipo
  e il suo indirizzo, oppure *non definito* quando lo fornisce un'altra libreria.
- **Stringhe**: le sequenze di testo leggibile nel file, come le trova `strings`, ciascuna sotto il proprio offset.
- **Problemi**: ciò che non si è potuto leggere, quando il file è danneggiato o troncato. Ciò che si è potuto leggere
  viene comunque mostrato.

Un file grande viene letto sotto un riquadro *Lettura file*, che `Esc` annulla. Solo i file su disco vengono letti in
questo modo; su un'altra unità `F3` mostra i byte.

Il menu del clic destro di un pannello (sotto *Plugin*) ha *Informazioni binarie* su un file eseguibile o una
libreria, che apre l'albero anche quando `F3` è impostato per mostrare i byte.

## Impostazioni

`Opzioni > Impostazioni > Binari`:

| Impostazione | Cosa fa |
|---|---|
| *F3 apre le informazioni di un eseguibile* | Se disattivata, `F3` mostra i byte di un binario come per qualsiasi file; il menu del clic destro (sotto *Plugin*) apre comunque l'albero |
| *Stringa più corta* | Il numero minimo di caratteri consecutivi che conta come stringa (6 all'inizio) |
| *Massimo di stringhe elencate* | Il numero massimo di stringhe che l'albero contiene (50000 all'inizio); 0 non ne elenca nessuna e legge più velocemente |
