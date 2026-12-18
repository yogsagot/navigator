# Kubernetes

Pluginnet Kubernetes åbner filerne i dine pods' containere i et panel, på samme måde som Navigator åbner en
Docker-containers: gennemse, vis og rediger dem, og kopiér filer ind og ud med `F5`. Det åbner også et skal i en
container. Det kører `kubectl` for hvert skridt, så `kubectl` skal være installeret og sat op til din klynge
(`kubectl get pods` virker).

## Åbne en pod

`Værktøjer > Link > Kubernetes-pod...` (eller *Kubernetes-pod...* under *Link* i listen fra `Alt+F1`/`Alt+F2`) åbner
en linkhåndtering. Under dine gemte links viser den hver kørende container i den aktuelle konteksts pods som
`namespace/pod/container`; vælg en og *Forbind*. `Ctrl+R` læser listen igen. *Ny* beholder den valgte som et gemt
link.

Fra kommandolinjen: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, eller `nav k8s:///default/` for den aktuelle
konteksts navnerum `default`.

## Hvad der vises

De første tre niveauer er klyngens:

| Hvor | Hvad der vises |
|---|---|
| Roden | Kontekstens navnerum |
| Et navnerum | Dets pods, hver med hvornår den startede. En pod, der ikke kører, vises også, og når du går ind i den, får du at vide hvorfor |
| En pod | Dens containere |
| En container | Dens filer, fra `/` |

Inde i en container virker alt som i en Docker-container: visning, redigering, kopiering ind og ud, oprettelse af
mapper, omdøbning, sletning, attributter, links. Selve navnerum, pods og containere kan ikke ændres herfra, og en fil
kan ikke flyttes fra én container til en anden i ét skridt (den kopieres i stedet, og originalen slettes).

En container skal have et skal (`sh`) og de sædvanlige værktøjer (`ls`, `stat`, `cat`), for at dens filer kan læses.
En distroless-container (bygget uden en distribution) har ingen af dem, hvilket Navigator siger.

## Et skal i en container

`Værktøjer > Fjernskal > Kubernetes-pod...` vælger en container i den samme linkhåndtering og åbner et skal der
(`kubectl exec -it`), i den valgte mappe, med `bash`, når containeren har det. Vinduet lukker, når du forlader
skallet; det bliver åbent, når selve `kubectl` mislykkedes, så du kan læse hvorfor.

## Kontekster

Konteksten er adressens vært: `k8s://prod/...` bruger `kubectl`'s kontekst `prod`, og en tom vært (`k8s:///...`) den
aktuelle kontekst. Et kontekstnavn med koloner eller skråstreger, som en EKS-klynges, skrives kodet i adressen.
