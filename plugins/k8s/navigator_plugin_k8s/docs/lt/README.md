# Kubernetes

Kubernetes papildinys skydelyje atveria failus, esančius jūsų podų konteineriuose, taip pat kaip Navigator atveria
Docker konteinerio failus: juos galima naršyti, peržiūrėti ir redaguoti, o failus kopijuoti į ten ir iš ten su `F5`.
Jis taip pat atveria apvalkalą konteineryje. Kiekvienam žingsniui jis paleidžia `kubectl`, todėl `kubectl` turi būti
įdiegta ir nustatyta jūsų klasteriui (`kubectl get pods` veikia).

## Podo atvėrimas

`Įrankiai > Ryšys > Kubernetes podas...` (arba *Kubernetes podas...* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`)
atveria ryšių tvarkytuvę. Po jūsų išsaugotais ryšiais ji išvardija kiekvieną veikiantį konteinerį dabartinio konteksto
poduose, kaip `namespace/pod/container`; pasirinkite vieną ir spauskite *Jungtis*. `Ctrl+R` perskaito sąrašą iš
naujo. *Naujas* išsaugo pasirinktąjį kaip išsaugotą ryšį.

Iš komandų eilutės: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` arba `nav k8s:///default/` dabartinio konteksto
vardų sričiai `default`.

## Kas rodoma

Pirmieji trys lygiai yra klasterio:

| Kur | Kas išvardijama |
|---|---|
| Šaknis | Konteksto vardų sritys |
| Vardų sritis | Jos podai, kiekvienas su tuo, kada jis paleistas. Neveikiantis podas taip pat išvardijamas, o įėjus į jį pasakoma, kodėl |
| Podas | Jo konteineriai |
| Konteineris | Jo failai, nuo `/` |

Konteinerio viduje viskas veikia taip pat kaip Docker konteineryje: peržiūra, redagavimas, kopijavimas į ten ir iš
ten, katalogų kūrimas, pervadinimas, šalinimas, atributai, saitai. Pačių vardų sričių, podų ir konteinerių iš čia
pakeisti negalima, o failo negalima vienu žingsniu perkelti iš vieno konteinerio į kitą (vietoj to jis nukopijuojamas,
o originalas pašalinamas).

Kad konteinerio failus būtų galima perskaityti, jame reikia apvalkalo (`sh`) ir įprastų įrankių (`ls`, `stat`,
`cat`). Distroless konteineryje (atvaizde be apvalkalo ir įrankių) nėra nė vieno iš jų, ir Navigator tai praneša.

## Apvalkalas konteineryje

`Įrankiai > Nuotolinis apvalkalas > Kubernetes podas...` pasirenka konteinerį toje pačioje ryšių tvarkytuvėje ir
atveria ten apvalkalą (`kubectl exec -it`), pasirinktame kataloge, su `bash`, jei konteineryje jis yra. Langas
užsiveria, kai išeinate iš apvalkalo; jis lieka atvertas, kai nepavyko pati `kubectl`, kad galėtumėte perskaityti,
kodėl.

## Kontekstai

Kontekstas yra adreso pagrindinis kompiuteris: `k8s://prod/...` naudoja `kubectl` kontekstą `prod`, o tuščias
(`k8s:///...`) – dabartinį kontekstą. Konteksto vardas su dvitaškiais ar pasvirais brūkšniais, pavyzdžiui, EKS
klasterio, adrese rašomas užkoduotas.
