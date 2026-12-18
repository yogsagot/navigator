# Kubernetes

Kubernetes-viðbótin opnar í spjaldi skrárnar inni í gámum podanna þinna, á sama hátt og Navigator opnar skrár
Docker-gáms: flettu í þeim, skoðaðu þær og breyttu þeim, og afritaðu skrár inn og út með `F5`. Hún opnar líka skel í
gámi. Hún keyrir `kubectl` fyrir hvert skref, svo `kubectl` verður að vera uppsett og stillt fyrir klasann þinn
(`kubectl get pods` virkar).

## Pod opnað

`Tól > Tenging > Kubernetes-pod...` (eða *Kubernetes-pod...* undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar
tengingastjóra. Fyrir neðan vistaðar tengingar þínar sýnir hann hvern keyrandi gám í podum núverandi samhengis, sem
`namespace/pod/container`; veldu einn og ýttu á *Tengjast*. `Ctrl+R` les listann aftur. *Ný* geymir þann sem er
valinn sem vistaða tengingu.

Frá skipanalínunni: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, eða `nav k8s:///default/` fyrir nafnrýmið
`default` í núverandi samhengi.

## Hvað er sýnt

Fyrstu þrjú stigin tilheyra klasanum:

| Hvar | Hvað er listað |
|---|---|
| Rótin | Nafnrými samhengisins |
| Nafnrými | Pods þess, hvert með því hvenær það ræstist. Pod sem er ekki í keyrslu er listað, og þegar farið er inn í það er sagt hvers vegna |
| Pod | Gámar þess |
| Gámur | Skrár hans, frá `/` |

Inni í gámi virkar allt eins og í Docker-gámi: skoðun, breytingar, afritun inn og út, gerð mappa, endurnefning,
eyðing, eigindi, tenglar. Nafnrýmum, pods og gámum sjálfum er ekki hægt að breyta héðan, og ekki er hægt að færa skrá
úr einum gámi í annan í einu skrefi (í staðinn er hún afrituð og upprunalegu skránni eytt).

Gámur þarf skel (`sh`) og venjulegu tólin (`ls`, `stat`, `cat`) til að hægt sé að lesa skrárnar hans. Distroless-gámur
(án dreifingar) hefur ekkert af þessu, og Navigator segir frá því.

## Skel í gámi

`Tól > Fjarskel > Kubernetes-pod...` velur gám í sama tengingastjóra og opnar skel þar (`kubectl exec -it`), í
möppunni sem var valin, með `bash` þegar gámurinn hefur hana. Glugginn lokast þegar þú hættir í skelinni; hann helst
opinn þegar `kubectl` sjálft mistókst, svo að þú getir lesið hvers vegna.

## Samhengi

Samhengið er hýsill vistfangsins: `k8s://prod/...` notar samhengið `prod` í `kubectl`, og autt
(`k8s:///...`) núverandi samhengi. Samhengisheiti með tvípunktum eða skástrikum, eins og heiti EKS-klasa, er skrifað
kóðað í vistfanginu.
