# Kubernetes

Il plugin Kubernetes apre in un pannello i file dentro i container dei tuoi pod, come Navigator apre quelli di un
container Docker: sfogliali, visualizzali e modificali, e copia file dentro e fuori con `F5`. Apre anche una shell in
un container. Esegue `kubectl` per ogni passo, quindi `kubectl` deve essere installato e configurato per il tuo
cluster (`kubectl get pods` funziona).

## Aprire un pod

`Utilità > Collegamento > Pod Kubernetes...` (o *Pod Kubernetes...* sotto *Collegamento* nell'elenco di
`Alt+F1`/`Alt+F2`) apre un gestore dei collegamenti. Sotto i tuoi collegamenti salvati elenca ogni container in
esecuzione nei pod del contesto corrente, come `namespace/pod/container`; scegline uno e premi *Connetti*. `Ctrl+R`
rilegge l'elenco. *Nuovo* conserva quello scelto come collegamento salvato.

Dalla riga di comando: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, o `nav k8s:///default/` per il namespace
`default` del contesto corrente.

## Che cosa viene mostrato

I primi tre livelli sono quelli del cluster:

| Dove | Che cosa è elencato |
|---|---|
| La radice | I namespace del contesto |
| Un namespace | I suoi pod, ciascuno con l'ora in cui è partito. Un pod che non è in esecuzione è elencato, ed entrandovi si legge perché |
| Un pod | I suoi container |
| Un container | I suoi file, da `/` |

Dentro un container tutto funziona come in un container Docker: visualizzazione, modifica, copia dentro e fuori,
creazione di directory, rinomina, eliminazione, attributi, collegamenti. Namespace, pod e container in sé non si
possono modificare da qui, e un file non si può spostare da un container a un altro in un solo passo (viene invece
copiato e l'originale eliminato).

Un container ha bisogno di una shell (`sh`) e dei soliti strumenti (`ls`, `stat`, `cat`) perché i suoi file si
possano leggere. Un container distroless (senza distribuzione) non ne ha nessuno, e Navigator lo dice.

## Una shell in un container

`Utilità > Shell remota > Pod Kubernetes...` sceglie un container nello stesso gestore dei collegamenti e apre lì una
shell (`kubectl exec -it`), nella directory scelta, con `bash` quando il container ce l'ha. La finestra si chiude
quando esci dalla shell; resta aperta quando è fallito `kubectl` stesso, così che tu possa leggere perché.

## Contesti

Il contesto è l'host dell'indirizzo: `k8s://prod/...` usa il contesto `prod` di `kubectl`, e uno vuoto
(`k8s:///...`) il contesto corrente. Un nome di contesto con due punti o barre, come quello di un cluster EKS, si
scrive codificato nell'indirizzo.
