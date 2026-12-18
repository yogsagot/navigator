# Kubernetes

Pluginul Kubernetes deschide într-un panou fișierele din containerele podurilor dumneavoastră, așa cum Navigator le deschide pe cele ale unui container Docker: le puteți răsfoi, vizualiza și edita și puteți copia fișiere înăuntru și în afară cu `F5`. De asemenea, deschide un shell într-un container. Rulează `kubectl` pentru fiecare pas, deci `kubectl` trebuie să fie instalat și configurat pentru clusterul dumneavoastră (`kubectl get pods` funcționează).

## Deschiderea unui pod

`Utilitare > Legătură > Pod Kubernetes...` (sau *Pod Kubernetes...* sub *Legătură* în lista `Alt+F1`/`Alt+F2`) deschide un manager de legături. Sub legăturile dumneavoastră salvate, afișează fiecare container care rulează în podurile contextului curent, ca `namespace/pod/container`; alegeți unul și *Conectare*. `Ctrl+R` citește lista din nou. *Nou* îl păstrează pe cel ales ca legătură salvată.

Din linia de comandă: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` sau `nav k8s:///default/` pentru spațiul de nume `default` al contextului curent.

## Ce se afișează

Primele trei niveluri sunt ale clusterului:

| Unde | Ce se listează |
|---|---|
| Rădăcina | Spațiile de nume ale contextului |
| Un spațiu de nume | Podurile lui, fiecare cu momentul în care a pornit. Un pod care nu rulează apare și el în listă, iar intrarea în el spune de ce |
| Un pod | Containerele lui |
| Un container | Fișierele lui, de la `/` |

Într-un container totul funcționează ca într-un container Docker: vizualizarea, editarea, copierea înăuntru și în afară, crearea de directoare, redenumirea, ștergerea, atributele, legăturile. Spațiile de nume, podurile și containerele însele nu pot fi modificate de aici, iar un fișier nu poate fi mutat dintr-un container în altul într-un singur pas (în schimb este copiat, iar originalul șters).

Un container are nevoie de un shell (`sh`) și de uneltele obișnuite (`ls`, `stat`, `cat`) pentru ca fișierele lui să poată fi citite. Un container distroless (doar programul, fără distribuție) nu are niciunul dintre ele, iar Navigator spune asta.

## Un shell într-un container

`Utilitare > Shell la distanță > Pod Kubernetes...` alege un container în același manager de legături și deschide acolo un shell (`kubectl exec -it`), în directorul ales, cu `bash` când containerul îl are. Fereastra se închide când părăsiți shell-ul; rămâne deschisă când `kubectl` însuși a eșuat, ca să puteți citi de ce.

## Contexte

Contextul este gazda adresei: `k8s://prod/...` folosește contextul `prod` al lui `kubectl`, iar unul gol (`k8s:///...`) contextul curent. Un nume de context cu două puncte sau bare oblice, cum este cel al unui cluster EKS, se scrie codificat în adresă.
