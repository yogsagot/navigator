# Kubernetes

Insticksprogrammet Kubernetes öppnar filerna i dina poddars containrar i en panel, på samma sätt som Navigator öppnar
en Docker-containers: bläddra, visa och redigera dem, och kopiera filer in och ut med `F5`. Det öppnar också ett skal
i en container. Det kör `kubectl` för varje steg, så `kubectl` måste vara installerat och inställt för ditt kluster
(`kubectl get pods` fungerar).

## Öppna en pod

`Verktyg > Länk > Kubernetes-pod...` (eller *Kubernetes-pod...* under *Länk* i listan `Alt+F1`/`Alt+F2`) öppnar en
länkhanterare. Under dina sparade länkar listar den varje körande container i den aktuella kontextens poddar, som
`namespace/pod/container`; välj en och tryck på *Anslut*. `Ctrl+R` läser listan igen. *Ny* behåller den valda som en
sparad länk.

Från kommandoraden: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, eller `nav k8s:///default/` för den aktuella
kontextens namnrymd `default`.

## Vad som visas

De tre första nivåerna är klustrets:

| Var | Vad som listas |
|---|---|
| Roten | Kontextens namnrymder |
| En namnrymd | Dess poddar, var och en med när den startade. En pod som inte körs listas också, och när du går in i den sägs varför |
| En pod | Dess containrar |
| En container | Dess filer, från `/` |

Inuti en container fungerar allt som i en Docker-container: visning, redigering, kopiering in och ut, att skapa
kataloger, byta namn, ta bort, attribut, länkar. Själva namnrymderna, poddarna och containrarna kan inte ändras
härifrån, och en fil kan inte flyttas från en container till en annan i ett steg (den kopieras i stället och
originalet tas bort).

En container behöver ett skal (`sh`) och de vanliga verktygen (`ls`, `stat`, `cat`) för att dess filer ska kunna
läsas. En distroless-container (byggd utan distribution) har inga, vilket Navigator säger.

## Ett skal i en container

`Verktyg > Fjärrskal > Kubernetes-pod...` väljer en container i samma länkhanterare och öppnar ett skal där
(`kubectl exec -it`), i den valda katalogen, med `bash` när containern har det. Fönstret stängs när du lämnar skalet;
det stannar kvar när själva `kubectl` misslyckades, så att du kan läsa varför.

## Kontexter

Kontexten är adressens värd: `k8s://prod/...` använder `kubectl`:s kontext `prod`, och en tom (`k8s:///...`) den
aktuella kontexten. Ett kontextnamn med kolon eller snedstreck, som ett EKS-klusters, skrivs kodat i adressen.
