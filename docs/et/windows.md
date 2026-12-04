# Aknad

Failihaldurid, vaturid, redaktorid ja tööriistad avanevad igaüks oma aknas töölaual. Menüü *Aken* korraldab neid.

## Töö akendega

| Klahv | Mida ta teeb |
|---|---|
| `F9` | Läheb järgmisele aknale |
| `Shift+F9` | Läheb eelmisele aknale |
| `Alt+0` | Loetleb aknad |
| `Alt+Z` | Suurendab akna kogu töölauale ja tagasi |
| `Ctrl+F5` | Liigutab akent nooltega või muudab selle suurust `Shift`-i ja nooltega; `Enter` jätab selle, `Esc` paneb tagasi |
| `Ctrl+F4` | Sulgeb akna |

*Aken > Paani* ja *Kaskaad* korraldavad kõik aknad korraga ning *Sulge kõik* sulgeb need kõik. Hiirega lohistage
akent ülaserva pidi, muutke selle suurust alumisest parempoolsest nurgast ja klõpsake akent, et tuua see ette.

Igal aknal on number, mida näidatakse akende loendis.

## Kaks vaadet ühele tekstile

*Aken > Uus vaade* või *Redaktor > Fail > Uus vaade* avab teise akna ees oleva redaktori tekstile. Mõlemad näitavad
sama teksti: mida ühes tipite, ilmub teises, ja neil on üks tagasivõtmise ajalugu ning üks salvestus. Mõlemal on
oma kursor, kerimine ja plokk, nii et saate töötada pika faili kahes kohas korraga.

## Taustatoimingud

Kopeerimise, teisaldamise või kustutamise saab saata taustale nupuga *Taust* selle edenemiskastis. Protsent
menüüribal näitab siis, kui kaugel see on, ja `?` seda, et see ootab vastust. *Aken > Taustatoiming* või klõps
protsendil toob edenemiskasti tagasi; kui töötab rohkem kui üks toiming, loetleb see kõigepealt need, vanim
esimesena, kursoriga ühel, mis ootab vastust.

## Töölaua salvestamine

*Valikud > Salvesta töölaud* jätab meelde avatud aknad: iga failihalduri koos paneelide kataloogide, vaadete ja
sorteerimisega, iga redaktori oma faili ja kohaga, iga vaturi oma faili ja kohaga, iga tabeli oma kirjega, puu
akna, köidete akna, kalkulaatori, kalendri ja selle, kus iga aken asub. *Valikud > Laadi töölaud* sulgeb praegu
avatud aknad ja paneb meeldejäetud tagasi; aktiivne paneel jääb kataloogi, milles see praegu on, välja arvatud
juhul, kui seadete lehel [Käivitus](settings.md#käivitus) on märgitud *Säilita kataloog*. Kui seal on märgitud
*Salvesta töölaud automaatselt*, salvestatakse töölaud väljumisel ja pannakse tagasi järgmisel käivitamisel;
[käsureal](command-line.md) antud kataloogid on salvestatutest ees.

## Akende loend

`Alt+0` või *Aken > Loend* loetleb avatud aknad, ees olev esimesena.

![Aknahalduri kast, kus on loetletud neli akent: redaktor, vaatur, kalkulaator ja failihaldur](shots/window-list.svg)

- *OK* või `Enter` läheb kursori all olevale aknale.
- Number läheb otse selle numbriga aknale.
- *Sulge* sulgeb kursori all oleva akna. Loend jääb lahti, nii et saate sulgeda mitu.
- *Loobu* jätab kõik nii, nagu oli.

## Käsupalett

`Alt+Shift+P` või *Käsupalett* menüüs `≡` loetleb kõik käsud, mis kehtivad seal, kus olete: menüüde kirjed, nende
hulgas aktiivse akna omad, ja käsud, mida käivitab ainult klahv. Igaühel on näidatud selle klahv ja käsk, mida
praegu käivitada ei saa, on hall.

![Käsupalett, kuhu on tipitud copy, ja kolm sobivat käsku](shots/command-palette.svg)

Tippige mõned käsu tähed järjekorras, et loendit kitsendada. `Enter` käivitab kursori all oleva käsu ja `Esc`
sulgeb loendi.
