# Kubernetes

De plugin Kubernetes opent de bestanden in de containers van uw pods in een paneel, zoals Navigator die van een Docker-container opent: blader erdoor, bekijk en bewerk ze, en kopieer bestanden heen en terug met `F5`. Hij opent ook een shell in een container. Hij voert voor elke stap `kubectl` uit, dus `kubectl` moet geïnstalleerd en voor uw cluster ingesteld zijn (`kubectl get pods` werkt).

## Een pod openen

`Hulpmiddelen > Link > Kubernetes-pod...` (of *Kubernetes-pod...* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder. Onder uw opgeslagen verbindingen toont hij elke draaiende container in de pods van de huidige context, als `namespace/pod/container`; kies er een en *Verbinden*. `Ctrl+R` leest de lijst opnieuw. *Nieuw* bewaart de gekozen als opgeslagen verbinding.

Vanaf de opdrachtregel: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, of `nav k8s:///default/` voor de namespace `default` van de huidige context.

## Wat er getoond wordt

De eerste drie niveaus zijn die van het cluster:

| Waar | Wat er getoond wordt |
|---|---|
| De root | De namespaces van de context |
| Een namespace | Zijn pods, elk met het moment waarop hij startte. Een pod die niet draait, staat ook in de lijst, en wie hem opent, krijgt te horen waarom |
| Een pod | Zijn containers |
| Een container | Zijn bestanden, vanaf `/` |

Binnen een container werkt alles zoals in een Docker-container: bekijken, bewerken, heen en terug kopiëren, mappen maken, hernoemen, verwijderen, kenmerken, koppelingen. Namespaces, pods en containers zelf kunnen hier niet worden gewijzigd, en een bestand kan niet in één stap van de ene container naar een andere worden verplaatst (het wordt in plaats daarvan gekopieerd en het origineel verwijderd).

Een container heeft een shell (`sh`) en de gebruikelijke programma's (`ls`, `stat`, `cat`) nodig om zijn bestanden te kunnen lezen. Een distroless container (alleen het programma, zonder distributie) heeft er geen, en Navigator zegt dat.

## Een shell in een container

`Hulpmiddelen > Externe shell > Kubernetes-pod...` kiest een container in dezelfde verbindingsbeheerder en opent daar een shell (`kubectl exec -it`), in de gekozen map, met `bash` als de container die heeft. Het venster sluit wanneer u de shell verlaat; het blijft open wanneer `kubectl` zelf mislukte, zodat u kunt lezen waarom.

## Contexten

De context is de host van het adres: `k8s://prod/...` gebruikt de context `prod` van `kubectl`, en een lege (`k8s:///...`) de huidige context. Een contextnaam met dubbele punten of schuine strepen, zoals die van een EKS-cluster, wordt gecodeerd in het adres geschreven.
