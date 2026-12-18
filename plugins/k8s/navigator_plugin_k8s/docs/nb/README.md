# Kubernetes

Utvidelsen Kubernetes åpner filene i containerne til podene dine i et panel, slik Navigator åpner filene i en Docker-container: bla gjennom, vis og rediger dem, og kopier filer inn og ut med `F5`. Den åpner også et skall i en container. Den kjører `kubectl` for hvert steg, så `kubectl` må være installert og satt opp for klyngen din (`kubectl get pods` virker).

## Åpne en pod

`Verktøy > Kobling > Kubernetes-pod...` (eller *Kubernetes-pod...* under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler. Under de lagrede koblingene dine viser den hver kjørende container i podene til den gjeldende konteksten, som `namespace/pod/container`; velg en og *Koble til*. `Ctrl+R` leser listen på nytt. *Ny* tar vare på den valgte som en lagret kobling.

Fra kommandolinjen: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, eller `nav k8s:///default/` for navnerommet `default` i den gjeldende konteksten.

## Hva som vises

De tre første nivåene er klyngens:

| Hvor | Hva som vises |
|---|---|
| Roten | Kontekstens navnerom |
| Et navnerom | Podene i det, hver med når den startet. En pod som ikke kjører, vises også, og å gå inn i den forteller hvorfor |
| En pod | Containerne i den |
| En container | Filene i den, fra `/` |

Inne i en container virker alt som i en Docker-container: visning, redigering, kopiering inn og ut, oppretting av mapper, endring av navn, sletting, attributter, lenker. Selve navnerommene, podene og containerne kan ikke endres herfra, og en fil kan ikke flyttes fra én container til en annen i ett steg (den kopieres i stedet, og originalen slettes).

En container trenger et skall (`sh`) og de vanlige verktøyene (`ls`, `stat`, `cat`) for at filene skal kunne leses. En distroless-container (bare programmet, uten distribusjon) har ingen av dem, og det sier Navigator.

## Et skall i en container

`Verktøy > Eksternt skall > Kubernetes-pod...` velger en container i den samme koblingsbehandleren og åpner et skall der (`kubectl exec -it`), i den valgte mappen, med `bash` når containeren har det. Vinduet lukkes når du forlater skallet; det blir stående åpent når selve `kubectl` mislyktes, slik at du kan lese hvorfor.

## Kontekster

Konteksten er adressens vert: `k8s://prod/...` bruker `kubectl`s kontekst `prod`, og en tom en (`k8s:///...`) den gjeldende konteksten. Et kontekstnavn med kolon eller skråstreker, som det til en EKS-klynge, skrives kodet i adressen.
