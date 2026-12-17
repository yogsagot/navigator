# Container e Android

Il plugin Container e Android apre in un pannello i file dentro un container Docker o Podman in esecuzione, o su un telefono o tablet Android: sfogliali, visualizzali e modificali, e copia file dentro e fuori con `F5`. Apre anche una shell lì. Ogni passo esegue un comando: `docker exec`, `podman exec` o `adb shell`, quindi il comando deve essere installato. Una voce il cui comando manca è in grigio, e il suo suggerimento dice che cosa installare.

## Aprire un container o un dispositivo

`Utilità > Collegamento > Container Docker...`, *Container Podman...* o *Dispositivo Android (adb)...* (anche sotto *Collegamento* nell'elenco di `Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti come quello degli altri protocolli. Sotto i tuoi collegamenti salvati elenca ciò che c'è ora: i container in esecuzione con le loro immagini, o i dispositivi collegati con i loro modelli. Scegline uno e premi *Connetti*. `Ctrl+R` rilegge l'elenco, e *Nuovo* conserva quello scelto come collegamento salvato.

| Riga | Che cos'è |
|---|---|
| *Container* | Il nome o l'ID del container |
| *Utente* | Con quale utente eseguire dentro il container (`exec -u`). Vuoto è l'utente proprio del container |
| *Seriale* | Il numero di serie del dispositivo, come lo elenca `adb devices`. Un dispositivo in rete ha anche la sua porta |
| *Directory* | Dove parte il pannello. Vuoto è la directory di lavoro del container, o `/sdcard` su un dispositivo |

Dalla riga di comando: `nav docker://web/srv`, `nav podman://box/` o `nav adb://R58M123ABC/sdcard/DCIM`.

Un dispositivo deve avere il debug USB attivo e consentito per questo computer. Un dispositivo che non l'ha ancora consentito è elencato come *unauthorized*; consentilo sul dispositivo, poi riprova.

## Che cosa funziona

Visualizzazione, modifica, copia dentro e fuori, creazione di directory, rinomina, eliminazione, attributi e collegamenti funzionano tutti, come su un server. Un container ha bisogno di una shell (`sh`) e dei soliti strumenti (`ls`, `stat`, `cat`) perché i suoi file si possano leggere; un container costruito senza di essi non si può aprire, e Navigator lo dice. Un container che si ferma mentre è mostrato chiude la connessione, e il pannello torna al disco.

## Una shell lì

`Utilità > Shell remota > Container Docker...`, *Container Podman...* o *Dispositivo Android (adb)...* sceglie un posto nello stesso gestore dei collegamenti e apre lì una shell in una finestra: `docker exec -it` con la shell di login dell'utente, o `adb shell`, nella directory scelta. La finestra si chiude quando la shell termina, e resta aperta quando è fallito il comando stesso, così che tu possa leggere perché.
