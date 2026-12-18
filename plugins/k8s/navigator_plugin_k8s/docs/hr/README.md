# Kubernetes

Dodatak Kubernetes otvara na ploči datoteke unutar kontejnera vaših podova, onako kako Navigator otvara datoteke
Docker kontejnera: pregledavajte ih, prikazujte i uređujte te kopirajte datoteke unutra i van tipkom `F5`. Otvara i
ljusku u kontejneru. Za svaki korak pokreće `kubectl`, pa `kubectl` mora biti instaliran i podešen za vaš klaster
(`kubectl get pods` radi).

## Otvaranje poda

`Alati > Veza > Kubernetes pod...` (ili *Kubernetes pod...* pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara
upravitelj veza. Ispod vaših spremljenih veza navodi svaki pokrenuti kontejner u podovima trenutačnog konteksta, kao
`namespace/pod/container`; odaberite jedan i pritisnite *Poveži*. `Ctrl+R` ponovno čita popis. *Novo* zadržava
odabrani kao spremljenu vezu.

S naredbenog retka: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` ili `nav k8s:///default/` za imenski prostor
`default` trenutačnog konteksta.

## Što se prikazuje

Prve tri razine pripadaju klasteru:

| Gdje | Što se navodi |
|---|---|
| Korijen | Imenski prostori konteksta |
| Imenski prostor | Njegovi podovi, svaki s vremenom pokretanja. Pod koji nije pokrenut također se navodi, a ulazak u njega kaže zašto |
| Pod | Njegovi kontejneri |
| Kontejner | Njegove datoteke, od `/` |

Unutar kontejnera sve radi kao u Docker kontejneru: pregled, uređivanje, kopiranje unutra i van, stvaranje mapa,
preimenovanje, brisanje, atributi, veze. Same imenske prostore, podove i kontejnere ovdje nije moguće mijenjati, a
datoteka se ne može premjestiti iz jednog kontejnera u drugi u jednom koraku (umjesto toga kopira se, a izvornik
briše).

Kontejneru trebaju ljuska (`sh`) i uobičajeni alati (`ls`, `stat`, `cat`) da bi se njegove datoteke mogle čitati.
Distroless kontejner (bez distribucije) nema ništa od toga, što Navigator i kaže.

## Ljuska u kontejneru

`Alati > Udaljena ljuska > Kubernetes pod...` odabire kontejner u istom upravitelju veza i ondje otvara ljusku
(`kubectl exec -it`), u odabranoj mapi, s `bash` kad ga kontejner ima. Prozor se zatvara kad izađete iz ljuske;
ostaje otvoren kad sam `kubectl` nije uspio, kako biste mogli pročitati zašto.

## Konteksti

Kontekst je host adrese: `k8s://prod/...` koristi `kubectl`-ov kontekst `prod`, a prazan (`k8s:///...`) trenutačni
kontekst. Ime konteksta s dvotočkama ili kosim crtama, poput imena EKS klastera, piše se kodirano u adresi.
