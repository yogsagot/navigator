# API klient

![Päring API kliendis: meetod ja URL, keskkond, päringu lehed ja tagasi saadud JSON](shots/api-request.svg)

API klient saadab HTTP-päringuid ja näitab, mis tagasi tuleb, nagu Postman ja Bruno. Päringuid hoiab see samamoodi
nagu Bruno: **kollektsioon** on kaust, milles on fail `bruno.json`, ja iga päring selles on `.bru` tekstifail, nii et kollektsiooni
saab paneelis sirvida, gitis hoida ja ka Brunos avada.

`Enter` `.bru` failil avab päringu selle aknas. Ülejäänu on menüüs *Tööriistad > Pluginad > API klient*:

| Kirje | Mida teeb |
|---|---|
| *Uus päring...* | Päring paneeli kataloogis, nimi küsitakse kastis. Kataloog, mis pole üheski kollektsioonis, tehakse kollektsiooniks |
| *Impordi cURL...* | Kleebitud `curl`-käsk, avatud uue päringuna |
| *Impordi Postman...* | Postmani kollektsioon (v2.1), tehtud kollektsiooniks uues kaustas paneeli kataloogis |
| *Impordi OpenAPI...* | OpenAPI 3 dokument (JSON või YAML), tehtud kollektsiooniks: päring iga operatsiooni jaoks, kaust iga sildi jaoks, keskkond iga serveri jaoks |
| *Keskkonnad...* | Selle kollektsiooni keskkonnad, milles paneel on |
| *Ajalugu...* | Mis on saadetud, uusimad eespool |

## Päringu aken

Ülemisel real on meetod, URL ja *Saada*; selle all olev rida on **keskkond**, millest täidetakse päringu
`{{variables}}`. Nende all on päringu lehed:

- *Parameetrid*: päringustring. See järgib URL-i ja URL järgib seda.
- *Päised*: päringu enda päised. Selle kaustade ja kollektsiooni päised (`folder.bru`, `collection.bru`) lisatakse
  saatmisel, kusjuures päringu enda omad on ülimuslikud.
- *Sisu*: selle liik -- puudub, JSON, tekst, XML, URL-kodeeritud vorm või multipart-vorm -- ja selle tekst redaktoris
  või selle väljad. Multipart-väli, mille väärtus on `@file(path)`, saadab selle faili.
- *Autentimine*: puudub, *inherit* (kausta või kollektsiooni oma), Basic, Bearer, API-võti päises või päringustringis või
  OAuth2 kliendi mandaadid, mille luba hangitakse üks kord ja hoitakse, kuni see aegub.
- *Muutujad*: päringu enda muutujad.

Ridadega lehel lisab `Ins` rea, `Enter` redigeerib seda, `Del` kustutab selle ja `Space` lülitab selle saadetava ning
hoitud, kuid saatmata vahel, nagu ka nupud loendi kõrval.

Lehtede all on see, mis tagasi tuli: olek, kui kaua see aega võttis ja suurus, siis sisu -- JSON taandatud ja
värvitud, Markdown ja HTML nii, nagu `F3` neid näitab -- ja päised. Muutuja, mida miski ei määra, nimetatakse
keskkonna kõrval ja saadetakse nii, nagu see on kirjutatud.

| Klahv | Mida teeb |
|---|---|
| `Ctrl+Enter` | Saadab päringu. *Päring > Peata* peatab selle |
| `F2` | Salvestab päringu selle `.bru` faili. Kunagi salvestamata päring küsib nime |
| `F3` | Vastuse sisu vaaturi aknas |
| `Shift+F3` | JSON-sisu `F3` andmepuuna |
| `Shift+F2` | Salvestab vastuse sisu faili |

*Päring > Kopeeri cURL-ina* paneb päringu lõikelauale `curl`-käsuna, muutujad täidetud ja autentimine lisatud.
Salvestamine säilitab ka selle, mida aken ei näita: Brunos tehtud kollektsioon säilitab oma skriptid ja testid, mida API
klient ei käivita.

## Muutujad ja keskkonnad

`{{name}}` URL-is, päises, väljal või sisus täidetakse päringu saatmisel esimesest neist, mis selle määrab: päringu
enda muutujad, selle kaustade omad (lähim esimesena), valitud keskkond, siis kollektsiooni enda omad.
`{{process.env.NAME}}` loeb `.env` faili `bruno.json` kõrval, siis Navigatori enda keskkonda.

*Keskkonnad...* loetleb kollektsiooni keskkonnad (`environments/NAME.bru`) ja igaühe muutujad. Muutuja, mis on märgitud
*Saladus*, hoiab oma väärtust töölaua võtmerõngas, mitte kunagi failis: fail ainult nimetab seda, nii et kollektsiooni saab
jagada ilma selle paroolide ja lubadeta. Võtmerõngata pange saladuse väärtus `.env` faili sama nime alla.

## Ajalugu

Iga saadetud päring hoitakse alles koos sellega, mis tagasi tuli. *Ajalugu...* loetleb need; filter jätab alles read,
milles on sellesse trükitud tekst. `Enter` avab päringu sellisena, nagu see saadeti, salvestamata, vastus näidatud;
`F3` näitab vastust; `Del` kustutab kirje. *Tühjenda ajalugu* (*Valikud > Seaded*, leht *Käivitus*) tühjendab selle
igal käivitamisel, nagu ka Navigatori enda ajalood.

## Paneelides

Veerg *Meetod*, kui see on märgitud aknas *Veergude seadistus*, näitab iga päringu meetodit selle nime kõrval. Parem
klõps `.bru` failil pakub *Ava API kliendis* ja *Kopeeri cURL-ina* -- päringut nii, nagu see on kirjutatud.

## Seaded

*Valikud > Seaded > API klient* sisaldab ootamisaega, kas ümbersuunamisi järgitakse ja sertifikaate kontrollitakse,
suurimat loetavat vastuse sisu, mitu päringut ajalugu hoiab ja kas `Enter` `.bru` failil avab selle siin. Plugin
vajab `httpx`-i; ilma selleta ei saadeta midagi ja päringu aken ütleb, mida installida.
