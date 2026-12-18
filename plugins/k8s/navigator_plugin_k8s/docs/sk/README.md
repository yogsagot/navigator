# Kubernetes

Zásuvný modul Kubernetes otvorí v paneli súbory vnútri kontajnerov vašich podov tak, ako Navigator otvára súbory
kontajnera Docker: môžete ich prechádzať, zobrazovať a upravovať a pomocou `F5` kopírovať súbory dnu aj von. Otvorí
aj shell v kontajneri. Každý krok spúšťa cez `kubectl`, takže `kubectl` musí byť nainštalovaný a nastavený pre váš
klaster (`kubectl get pods` funguje).

## Otvorenie podu

`Nástroje > Pripojenie > Pod Kubernetes...` (alebo *Pod Kubernetes...* v časti *Pripojenie* zoznamu
`Alt+F1`/`Alt+F2`) otvorí správcu pripojení. Pod vašimi uloženými pripojeniami vypíše každý bežiaci kontajner v podoch
aktuálneho kontextu ako `namespace/pod/container`; jeden vyberte a stlačte *Pripojiť*. `Ctrl+R` načíta zoznam znova.
*Nové* uchová vybraný kontajner ako uložené pripojenie.

Z príkazového riadka: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` alebo `nav k8s:///default/` pre menný priestor
`default` aktuálneho kontextu.

## Čo sa zobrazí

Prvé tri úrovne patria klastru:

| Kde | Čo sa vypíše |
|---|---|
| Koreň | Menné priestory kontextu |
| Menný priestor | Jeho pody, každý s časom spustenia. Pod, ktorý nebeží, je uvedený tiež a pri vstupe doň sa povie prečo |
| Pod | Jeho kontajnery |
| Kontajner | Jeho súbory, od `/` |

Vnútri kontajnera všetko funguje ako v kontajneri Docker: zobrazovanie, úpravy, kopírovanie dnu a von, vytváranie
adresárov, premenovanie, mazanie, atribúty, odkazy. Samotné menné priestory, pody a kontajnery sa tu meniť nedajú a
súbor sa nedá presunúť z jedného kontajnera do druhého jedným krokom (namiesto toho sa skopíruje a originál sa zmaže).

Kontajner potrebuje shell (`sh`) a bežné nástroje (`ls`, `stat`, `cat`), aby sa jeho súbory dali čítať. Kontajner
distroless (zostavený bez distribúcie) ich nemá, čo Navigator oznámi.

## Shell v kontajneri

`Nástroje > Vzdialený shell > Pod Kubernetes...` vyberie kontajner v tom istom správcovi pripojení a otvorí v ňom
shell (`kubectl exec -it`) vo vybranom adresári, s `bash`, ak ho kontajner má. Okno sa zatvorí, keď shell opustíte;
zostane otvorené, keď zlyhal samotný `kubectl`, aby ste si mohli prečítať prečo.

## Kontexty

Kontext je hostiteľ adresy: `k8s://prod/...` použije kontext `prod` z `kubectl` a prázdny (`k8s:///...`) aktuálny
kontext. Názov kontextu s dvojbodkami alebo lomkami, napríklad klastra EKS, sa v adrese zapisuje zakódovaný.
