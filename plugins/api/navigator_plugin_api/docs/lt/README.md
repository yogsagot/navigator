# API klientas

![Užklausa API kliente: metodas ir URL, aplinka, užklausos puslapiai ir gautas JSON](shots/api-request.svg)

API klientas siunčia HTTP užklausas ir rodo, kas grįžta, kaip tai daro Postman ir Bruno. Užklausas jis laiko taip pat
kaip Bruno: **rinkinys** yra aplankas su failu `bruno.json`, o kiekviena užklausa jame yra `.bru` tekstinis failas,
todėl rinkinį galima naršyti skydelyje, laikyti git ir atverti taip pat Bruno.

`Enter` ant `.bru` failo atveria užklausą jos lange. Visa kita yra *Įrankiai > Papildiniai > API klientas*:

| Punktas | Ką daro |
|---|---|
| *Nauja užklausa...* | Užklausa skydelio kataloge, pavadinimas įvedamas lange. Katalogas, nepriklausantis jokiam rinkiniui, tampa rinkiniu |
| *Importuoti cURL...* | Įklijuota `curl` komanda, atverta kaip nauja užklausa |
| *Importuoti Postman...* | Postman rinkinys (v2.1), paverstas rinkiniu naujame skydelio katalogo aplanke |
| *Importuoti OpenAPI...* | OpenAPI 3 dokumentas (JSON arba YAML), paverstas rinkiniu: užklausa kiekvienai operacijai, aplankas kiekvienai žymai, aplinka kiekvienam serveriui |
| *Aplinkos...* | Rinkinio, kuriame yra skydelis, aplinkos |
| *Istorija...* | Kas išsiųsta, naujausi pirmiausia |

## Užklausos langas

Viršutinėje eilutėje yra metodas, URL ir *Siųsti*; eilutėje po ja -- **aplinka**, iš kurios užpildomi užklausos
`{{variables}}`. Po jomis yra užklausos puslapiai:

- *Parametrai*: užklausos eilutė. Ji seka URL, o URL seka ją.
- *Antraštės*: pačios užklausos antraštės. Jos aplankų ir rinkinio antraštės (`folder.bru`, `collection.bru`)
  pridedamos siunčiant, o pačios užklausos antraštės nugali.
- *Turinys*: jo rūšis -- jokio, JSON, tekstas, XML, URL koduota forma ar multipart forma -- ir jo tekstas redaktoriuje
  arba jo laukai. Multipart laukas, kurio reikšmė yra `@file(path)`, siunčia tą failą.
- *Tapatumo nustatymas*: jokio, *inherit* (aplanko ar rinkinio), Basic, Bearer, API raktas antraštėje ar užklausos
  eilutėje, arba OAuth2 kliento kredencialai, kurių prieigos raktas gaunamas vieną kartą ir laikomas, kol nebegalioja.
- *Kintamieji*: pačios užklausos kintamieji.

Eilučių puslapyje `Ins` prideda eilutę, `Enter` ją redaguoja, `Del` ją ištrina, o `Space` perjungia ją tarp
siunčiamos ir laikomos, bet nesiunčiamos, kaip ir mygtukai šalia sąrašo.

Po puslapiais yra tai, kas grįžo: būsena, kiek tai užtruko ir dydis, tada turinys -- JSON su įtraukomis ir
spalvotas, Markdown ir HTML taip, kaip juos rodo `F3`, -- ir antraštės. Kintamasis, kurio niekas nenustato,
nurodomas šalia aplinkos ir siunčiamas toks, koks parašytas.

| Klavišas | Ką daro |
|---|---|
| `Ctrl+Enter` | Siųsti užklausą. *Užklausa > Stabdyti* ją sustabdo |
| `F2` | Įrašyti užklausą į jos `.bru` failą. Dar niekada neįrašyta užklausa paklausia pavadinimo |
| `F3` | Atsako turinys peržiūros lange |
| `Shift+F3` | JSON turinys kaip `F3` duomenų medis |
| `Shift+F2` | Įrašyti atsako turinį į failą |

*Užklausa > Kopijuoti kaip cURL* įdeda užklausą į iškarpinę kaip `curl` komandą, su užpildytais kintamaisiais ir
pridėtu tapatumo nustatymu. Įrašant išlieka ir tai, ko langas nerodo: Bruno sukurtas rinkinys išsaugo savo scenarijus
ir testus, kurių API klientas nevykdo.

## Kintamieji ir aplinkos

`{{name}}` URL, antraštėje, lauke ar turinyje užpildomas siunčiant užklausą, iš pirmo šių šaltinių, kuris jį nustato:
pačios užklausos kintamieji, jos aplankų (artimiausias pirmas), pasirinkta aplinka, tada pačios rinkinio.
`{{process.env.NAME}}` skaito `.env` failą šalia `bruno.json`, tada paties Navigator aplinką.

*Aplinkos...* išvardija rinkinio aplinkas (`environments/NAME.bru`) ir kiekvienos kintamuosius. Kintamasis,
pažymėtas *Paslaptis*, savo reikšmę laiko darbalaukio raktinėje, niekada ne faile: failas jį tik įvardija, todėl
rinkinys gali būti bendrinamas be jo slaptažodžių ir prieigos raktų. Neturint raktinės, įrašykite paslapties
reikšmę į `.env` failą tuo pačiu pavadinimu.

## Istorija

Kiekviena išsiųsta užklausa išsaugoma kartu su tuo, ką gavo atgal. *Istorija...* jas išvardija; filtras palieka
eilutes, kuriose yra jame įvestas tekstas. `Enter` atveria užklausą tokią, kokia buvo išsiųsta, neįrašytą, su parodytu
atsaku; `F3` parodo atsaką; `Del` ištrina įrašą. *Valyti istoriją* puslapyje *Paleidimas* per *Parinktys > Nustatymai*
ją išvalo kiekvieną kartą paleidus, kaip ir paties Navigator istorijas.

## Skydeliuose

Stulpelis *Metodas*, pažymėtas lange *Stulpelių sąranka*, rodo kiekvienos užklausos metodą šalia jos pavadinimo.
Spustelėjus dešiniuoju pelės mygtuku `.bru` failą, siūloma *Atverti API kliente* ir *Kopijuoti kaip cURL* --
užklausa tokia, kokia parašyta.

## Nustatymai

*Parinktys > Nustatymai > API klientas* turi laukimo laiką, ar sekti peradresavimus ir tikrinti sertifikatus,
didžiausią skaitomą atsako turinį, kiek užklausų laiko istorija ir ar `Enter` ant `.bru` failo atveria jį čia.
Papildiniui reikia `httpx`; be jo niekas nesiunčiama, o užklausos langas nurodo, ką įdiegti.
