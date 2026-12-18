# Kubernetes

Plugin Kubernetes avab paneelil teie podide konteinerite failid, samamoodi nagu Navigator avab Dockeri konteineri failid: saate neid sirvida, vaadata ja redigeerida ning kopeerida faile sinna ja sealt klahviga `F5`. See avab ka konteineris shelli. Iga samm käivitab `kubectl`'i, nii et `kubectl` peab olema paigaldatud ja teie klastri jaoks seadistatud (`kubectl get pods` töötab).

## Podi avamine

`Tööriistad > Ühendus > Kubernetese pod...` (või *Kubernetese pod...* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri. Teie salvestatud ühenduste all loetleb see kõik praeguse konteksti podide töötavad konteinerid kujul `namespace/pod/container`; valige üks ja vajutage *Ühenda*. `Ctrl+R` loeb loendi uuesti. *Uus* jätab valitu salvestatud ühendusena alles.

Käsurealt: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` või praeguse konteksti nimeruumi `default` jaoks `nav k8s:///default/`.

## Mida näidatakse

Esimesed kolm taset on klastri omad:

| Kus | Mida loetletakse |
|---|---|
| Juur | Konteksti nimeruumid |
| Nimeruum | Selle podid, igaühe juures, millal see käivitus. Pod, mis ei tööta, on loendis ja sinna sisenemine ütleb, miks |
| Pod | Selle konteinerid |
| Konteiner | Selle failid alates `/` |

Konteineri sees töötab kõik nagu Dockeri konteineris: vaatamine, redigeerimine, sisse ja välja kopeerimine, kataloogide loomine, ümbernimetamine, kustutamine, atribuudid, lingid. Nimeruume, pode ja konteinereid endid siit muuta ei saa ning faili ei saa ühest konteinerist teise ühe sammuga teisaldada (selle asemel see kopeeritakse ja originaal kustutatakse).

Konteiner vajab oma failide lugemiseks shelli (`sh`) ja tavalisi tööriistu (`ls`, `stat`, `cat`). Distroless-konteineris (ilma distributsioonita, ainult rakendusega) pole neist ühtegi, ja Navigator ütleb seda.

## Shell konteineris

`Tööriistad > Kaugkest > Kubernetese pod...` valib samas ühenduste halduris konteineri ja avab seal shelli (`kubectl exec -it`) valitud kataloogis, `bash`'iga, kui konteineris see on. Aken sulgub, kui te shellist väljute; see jääb avatuks, kui `kubectl` ise ebaõnnestus, et saaksite lugeda, miks.

## Kontekstid

Kontekst on aadressi host: `k8s://prod/...` kasutab `kubectl`'i konteksti `prod` ja tühi (`k8s:///...`) praegust konteksti. Koolonite või kaldkriipsudega konteksti nimi, nagu EKS-klastri oma, kirjutatakse aadressi kodeeritult.
