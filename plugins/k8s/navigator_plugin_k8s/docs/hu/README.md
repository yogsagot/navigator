# Kubernetes

A Kubernetes bővítmény egy panelen nyitja meg a podjai konténereiben lévő fájlokat, ugyanúgy, ahogy a Navigator egy
Docker-konténerét: böngészheti, megtekintheti és szerkesztheti őket, és az `F5` billentyűvel fájlokat másolhat be és
ki. Egy konténerben héjat is nyit. Minden lépéshez a `kubectl` parancsot futtatja, ezért a `kubectl` parancsnak
telepítve és a fürtjéhez beállítva kell lennie (a `kubectl get pods` működik).

## Pod megnyitása

Az `Eszközök > Kapcsolat > Kubernetes-pod...` (vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti
*Kubernetes-pod...*) kapcsolatkezelőt nyit meg. A mentett kapcsolatai alatt felsorolja az aktuális kontextus podjainak
minden futó konténerét, `namespace/pod/container` alakban; válasszon egyet, és nyomja meg a *Csatlakozás* gombot. A
`Ctrl+R` újraolvassa a listát. Az *Új* mentett kapcsolatként megtartja a kiválasztottat.

A parancssorból: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, vagy az aktuális kontextus `default` névteréhez
`nav k8s:///default/`.

## Mi látható

Az első három szint a fürté:

| Hol | Mi szerepel a listában |
|---|---|
| A gyökér | A kontextus névterei |
| Egy névtér | A podjai, mindegyik az indulása idejével. A nem futó pod is szerepel, és belépéskor kiderül, miért nem fut |
| Egy pod | A konténerei |
| Egy konténer | A fájljai, a `/` könyvtártól |

Egy konténeren belül minden úgy működik, mint egy Docker-konténerben: megtekintés, szerkesztés, be- és kimásolás,
könyvtárak létrehozása, átnevezés, törlés, attribútumok, hivatkozások. Magukat a névtereket, podokat és konténereket
innen nem lehet módosítani, és egy fájl nem helyezhető át egyik konténerből a másikba egy lépésben (helyette
átmásolódik, az eredeti pedig törlődik).

Egy konténernek egy héjra (`sh`) és a szokásos eszközökre (`ls`, `stat`, `cat`) van szüksége ahhoz, hogy a fájljai
olvashatók legyenek. Egy distroless (disztribúció nélküli) konténerben egyik sincs meg, és ezt a Navigator jelzi.

## Héj egy konténerben

Az `Eszközök > Távoli héj > Kubernetes-pod...` ugyanabban a kapcsolatkezelőben választ ki egy konténert, és ott héjat
nyit (`kubectl exec -it`) a kiválasztott könyvtárban, `bash` héjjal, ha a konténerben megvan. Az ablak bezárul,
amikor kilép a héjból; nyitva marad, ha maga a `kubectl` hibát adott, hogy elolvashassa, miért.

## Kontextusok

A kontextus a cím gazdagépe: a `k8s://prod/...` a `kubectl` `prod` kontextusát használja, az üres (`k8s:///...`)
pedig az aktuális kontextust. A kettőspontot vagy perjelet tartalmazó kontextusnév, például egy EKS-fürté, kódolva
kerül a címbe.
