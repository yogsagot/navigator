# Kubernetes

Kubernetes-laajennus avaa paneeliin podiesi säiliöiden tiedostot samaan tapaan kuin Navigator avaa Docker-säiliön tiedostot: voit selata, katsella ja muokata niitä sekä kopioida tiedostoja sinne ja sieltä `F5`:llä. Se avaa myös komentotulkin säiliöön. Se ajaa jokaisessa vaiheessa `kubectl`:n, joten `kubectl`:n on oltava asennettuna ja määritettynä klusterillesi (`kubectl get pods` toimii).

## Podin avaaminen

`Työkalut > Yhteys > Kubernetes-pod...` (tai *Kubernetes-pod...* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan. Tallennettujen yhteyksiesi alla se luettelee jokaisen nykyisen kontekstin podeissa käynnissä olevan säiliön muodossa `namespace/pod/container`; valitse yksi ja paina *Yhdistä*. `Ctrl+R` lukee luettelon uudelleen. *Uusi* tallentaa valitun tallennetuksi yhteydeksi.

Komentoriviltä: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` tai nykyisen kontekstin nimiavaruudelle `default` `nav k8s:///default/`.

## Mitä näytetään

Kolme ensimmäistä tasoa ovat klusterin:

| Missä | Mitä luetellaan |
|---|---|
| Juuri | Kontekstin nimiavaruudet |
| Nimiavaruus | Sen podit, kukin käynnistysaikoineen. Pod, joka ei ole käynnissä, on luettelossa, ja siihen siirtyminen kertoo syyn |
| Pod | Sen säiliöt |
| Säiliö | Sen tiedostot alkaen `/`:sta |

Säiliön sisällä kaikki toimii kuten Docker-säiliössä: katselu, muokkaus, kopiointi sinne ja sieltä, hakemistojen luonti, uudelleennimeäminen, poistaminen, määritteet, linkit. Itse nimiavaruuksia, podeja ja säiliöitä ei voi muuttaa täältä, eikä tiedostoa voi siirtää säiliöstä toiseen yhdellä kertaa (sen sijaan se kopioidaan ja alkuperäinen poistetaan).

Säiliö tarvitsee komentotulkin (`sh`) ja tavalliset työkalut (`ls`, `stat`, `cat`), jotta sen tiedostot voidaan lukea. Distroless-säiliössä (ilman jakelua, vain itse sovellus) ei ole niistä yhtäkään, minkä Navigator kertoo.

## Komentotulkki säiliössä

`Työkalut > Etäkomentotulkki > Kubernetes-pod...` valitsee säiliön samassa yhteyshallinnassa ja avaa sinne komentotulkin (`kubectl exec -it`) valitussa hakemistossa, `bash`:lla, jos säiliössä se on. Ikkuna sulkeutuu, kun poistut komentotulkista; se jää auki, jos itse `kubectl` epäonnistui, jotta voit lukea syyn.

## Kontekstit

Konteksti on osoitteen isäntä: `k8s://prod/...` käyttää `kubectl`:n kontekstia `prod`, ja tyhjä (`k8s:///...`) nykyistä kontekstia. Kontekstin nimi, jossa on kaksoispisteitä tai kauttaviivoja, kuten EKS-klusterin nimessä, kirjoitetaan osoitteeseen koodattuna.
