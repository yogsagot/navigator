# Pacchetti

Il plugin packages indica da quale pacchetto installato proviene un file e permette di sfogliare ciò che ogni pacchetto ha installato. Legge il database dei pacchetti del sistema stesso: quello di dpkg su Debian e Ubuntu, quello di pacman su Arch, quello di rpm su Fedora e openSUSE.

## La colonna Pacchetto

Il riquadro *Impostazione colonne* (`Alt+K`) offre una colonna *Pacchetto* per la vista dettagliata, disattivata all'inizio: il pacchetto che ha installato ciascun file. I file che nessun pacchetto ha installato, e le directory condivise da più pacchetti, non mostrano nulla. `Alt+B` (ordinamento) offre *per pacchetto*.

La prima volta che la colonna viene mostrata, il database dei pacchetti viene letto in background, il che richiede alcuni secondi su un sistema con molti pacchetti; la colonna si riempie al termine. Viene riletto solo dopo che sono stati installati o rimossi dei pacchetti.

## Pacchetto di questo file

*Pacchetto di questo file* nel menu del tasto destro di un file (sotto *Plugin*) dice quale pacchetto lo ha installato, con la sua versione, e propone di elencare tutti i file di quel pacchetto come un elenco di risultati di ricerca, per visualizzarli o copiarli; `..` torna alla directory.

Su un sistema in cui `/bin` è un collegamento a `/usr/bin`, un file viene trovato qualunque dei due percorsi abbia elencato il suo pacchetto.

## Pacchetti installati

`Utilità > Collegamento > Pacchetti installati...`, o l'indirizzo `pkg:///`, apre un pannello con ogni pacchetto installato e la sua dimensione installata. Dentro un pacchetto ci sono i file che ha installato, nelle loro directory, così come sono ora sul disco: `F3` ne visualizza uno e `F5` lo copia fuori. Lì non si può modificare nulla.

In quel pannello, *Vai al file su disco* nel menu del tasto destro (sotto *Plugin*) porta il pannello al file, dove si trova realmente.
