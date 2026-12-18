# Kubernetes

Vtičnik Kubernetes odpre na plošči datoteke v vsebnikih vaših podov tako, kot Navigator odpre datoteke vsebnika
Docker: po njih lahko brskate, jih prikažete in urejate ter z `F5` kopirate datoteke noter in ven. Odpre tudi lupino
v vsebniku. Vsak korak izvede s `kubectl`, zato mora biti `kubectl` nameščen in nastavljen za vašo gručo
(`kubectl get pods` deluje).

## Odpiranje poda

`Orodja > Povezava > Pod Kubernetes...` (ali *Pod Kubernetes...* pod *Povezava* v seznamu `Alt+F1`/`Alt+F2`) odpre
upravitelja povezav. Pod vašimi shranjenimi povezavami izpiše vsak delujoč vsebnik v podih trenutnega konteksta kot
`namespace/pod/container`; izberite enega in pritisnite *Poveži*. `Ctrl+R` znova prebere seznam. *Novo* izbranega
obdrži kot shranjeno povezavo.

Iz ukazne vrstice: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` ali `nav k8s:///default/` za imenski prostor
`default` trenutnega konteksta.

## Kaj je prikazano

Prve tri ravni pripadajo gruči:

| Kje | Kaj je izpisano |
|---|---|
| Koren | Imenski prostori konteksta |
| Imenski prostor | Njegovi podi, vsak s časom zagona. Pod, ki ne deluje, je tudi izpisan, ob vstopu vanj pa je povedano zakaj |
| Pod | Njegovi vsebniki |
| Vsebnik | Njegove datoteke, od `/` |

V vsebniku vse deluje kot v vsebniku Docker: prikaz, urejanje, kopiranje noter in ven, ustvarjanje map,
preimenovanje, brisanje, atributi, povezave. Samih imenskih prostorov, podov in vsebnikov tu ni mogoče spreminjati,
datoteke pa ni mogoče premakniti iz enega vsebnika v drugega v enem koraku (namesto tega se kopira, izvirnik pa
izbriše).

Vsebnik potrebuje lupino (`sh`) in običajna orodja (`ls`, `stat`, `cat`), da se njegove datoteke lahko preberejo.
Vsebnik distroless (zgrajen brez distribucije) jih nima, kar Navigator pove.

## Lupina v vsebniku

`Orodja > Oddaljena lupina > Pod Kubernetes...` izbere vsebnik v istem upravitelju povezav in tam odpre lupino
(`kubectl exec -it`) v izbrani mapi, z `bash`, če ga vsebnik ima. Okno se zapre, ko zapustite lupino; ostane odprto,
ko ni uspel že sam `kubectl`, da lahko preberete zakaj.

## Konteksti

Kontekst je gostitelj naslova: `k8s://prod/...` uporabi kontekst `prod` orodja `kubectl`, prazen (`k8s:///...`) pa
trenutni kontekst. Ime konteksta z dvopičji ali poševnicami, na primer ime gruče EKS, se v naslovu zapiše kodirano.
