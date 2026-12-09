# Tööriistad

## Protsesside loend

*Tööriistad > Protsesside loend* näitab töötavaid protsesse.

![Akna Protsesside loend: kaheksa protsessi koos kasutaja, oleku, protsessori osa, mälu ja käsuga](shots/process-list.svg)

| Klahv | Mida see teeb |
|---|---|
| Tippimine, `F4` | Filtreerib loendi protsessideks, mille käsk, nimi, kasutaja või number sisaldab teksti; `Esc` tühjendab |
| `Ctrl+T` | Näitab protsesse vanemate ja laste puuna |
| `Ctrl+H` | Näitab ainult teie enda protsesse |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sorteerib numbri, kasutaja, oleku, protsessorikoormuse, mälu ja käsu järgi |
| `Left`, `Right` | Kerib pikki käske |
| `F3` | Näitab protsessi üksikasju |
| `F7` | Saadab teie valitud signaali |
| `F8`, `Del` | Lõpetab protsessi pärast küsimist |
| `Ctrl+R` | Loeb loendi uuesti |

Klõps veeru pealkirjal sorteerib selle järgi. Kui signaal lükatakse õiguste puudumise tõttu tagasi, pakutakse
selle saatmist rootina.

## Teenused

*Tööriistad > Teenused* loetleb süsteemi teenused ja juhib neid systemd, OpenRC, runit või SysVinit kaudu.

![Aken Teenused: seitse üksust koos oleku ja sellega, kas need käivituvad algkäivitusel](shots/services.svg)

| Klahv | Mida see teeb |
|---|---|
| `Enter` | Näitab teenuse üksikasju |
| `F3` | Näitab selle logi ja jälgib seda |
| `F4` | Muudab selle seadistust |
| `F5`, `F6`, `F7` | Käivitab, taaskäivitab, laeb uuesti |
| `F8`, `Del` | Peatab pärast küsimist |
| `Ctrl+E`, `Ctrl+D` | Lubab ja keelab algkäivitusel käivitumise |
| `Ctrl+U` | Näitab teie enda teenuseid |
| `Ctrl+A` | Näitab igat tüüpi üksusi |
| `Ctrl+S` | Filtreerib loendit |
| `Ctrl+R` | Loeb loendi uuesti |

Süsteemiteenuse muutmine vajab tavaliselt rooti õigusi, mida teile pakutakse.

## Süsteemimonitor

*Tööriistad > Süsteemimonitor* näitab iga protsessori koormust, kasutatavat mälu ja swapi ning temperatuure ja
ventilaatorite kiirusi, mida masin teatab.

![Aken Süsteemimonitor: tulp iga protsessori, mälu ja swapi kohta ning kaks temperatuuri](shots/system-monitor.svg)

## Keskkonna muutmine

*Tööriistad > Muuda keskkonda* näitab keskkonnamuutujaid, mis antakse Navigatorist käivitatud programmidele, ja
laseb neid muuta.

![Keskkonnamuutujate redaktor: muutujad loendis ja kursori all oleva väärtus](shots/environment.svg)

- *Muutujad* loetleb nimed. Kursori all oleva väärtus on real *Väärtus*, kus saate seda muuta.
- *Nimeta ümber* annab muutujale teise nime.
- *Lisa* lisab uue muutuja.
- *Kustuta* eemaldab kursori all oleva muutuja.
- *OK* jätab muudatused alles; *Loobu* loobub kõigist.

Muudatused jõuavad edaspidi Navigatori käivitatud programmideni: välise vaaturi ja redaktorini, kasutajamenüü
käskudeni ning konsooli kestani. Need kehtivad, kuni Navigatorist väljute.

## Süsteemiteave

*Tööriistad > Süsteemiteave* näitab, mis masin see on: *Emaplaat* ja protsessor, *Kettaseadmed*, *Mälu* ning
jaotises *Muu* süsteem, selle tuum, hosti nimi ja kui kaua see on töötanud.

![Aken Süsteemiteave: emaplaat, kettad, mälu ja süsteem](shots/system-information.svg)

## Kalender

*Tööriistad > Kalender* näitab kuud, tänane päev märgitud. Nädalate all on kursori all olev päev välja
kirjutatud seadete jaotise [Riik](settings.md#riik) kuupäevavormingus.

![Aken Kalender, mis näitab 2026. aasta jaanuari](shots/calendar.svg)

| Klahv | Mida see teeb |
|---|---|
| Nooled | Liiguvad päevast päeva |
| `PgUp`, `PgDn` | Eelmine ja järgmine kuu |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Eelmine ja järgmine aasta |
| `M`, `Y` | Valib kuu või aasta loendist |
| `T` | Läheb tänasele päevale; ka nupp *Mine tänasele kuupäevale* |
| `C` | Vahetab teise kalendri ja Gregoriuse kalendri vahel |
| `Esc` | Sulgeb kalendri |

Menüüs *Kalender* on samad käsud ja veel kaks. *Kalendrisüsteem* näitab kuud mõnes teises kalendris, näiteks
heebrea, islami või pärsia kalendris. *Kalendrivaade* ütleb, mida sellest Gregoriuse kuu kõrval näidatakse: ainult
selle kuud, selles välja kirjutatud päeva Gregoriuse kuu all, selle kuud koos Gregoriuse päeva väljakirjutusega
all või kahte kuud kõrvuti.

## Märgitabel

`Ctrl+B` või *Tööriistad > Märgitabel* leiab märgi ja tipib selle sinna, kus kursor on.

![Aken Märgitabel: vasakul plokid, Basic Latini märgid ning valitud märgi nimi ja koodid](shots/character-table.svg)

- *Otsing* leiab märke nime järgi, näiteks `arrow` või `euro`.
- Vasakul olev loend valib märkide rühma ja selle all olev rida kitsendab rühmi nime järgi.
- Paremal olev ruudustik näitab rühma. Kursori all olevat märki kirjeldatakse all.
- *Lisa* tipib märgi ja *Kopeeri* paneb selle lõikelauale.

Terminalis, mis on seatud lihtsatele ASCII märkidele, on tabel DOS Navigatori *ASCII tabel*: 256 märki, kursori
all oleva märgi kood kümnend- ja hex-kujul.

## SmartPad

`Alt+Q` või `≡` menüü *SmartPad* avab märkmiku, mida hoitakse seansist seansini. Iga avamisel lisab see lõppu
rea kuupäeva ja kellaajaga ning paneb kursori selle alla, nii et märkmik loeb nagu logi. See on
[redaktori](editor.md) aken ja see salvestab ennast sulgemisel.

## Süsteemimenüü

Menüü `≡` menüüriba vasakus otsas sisaldab seda, mis kuulub Navigatorile tervikuna.

| Menüükäsk | Mida see teeb |
|---|---|
| *Teave* | Näitab versiooni, litsentsi ja autorit |
| *Käsupalett* | Leiab mis tahes [käsu](windows.md#käsupalett) mõne selle tähe järgi |
| *Värskenda ekraani* | Joonistab kogu ekraani uuesti üle selle, mille mõni muu programm sinna jättis |
| *Ekraani puhkus* | Käivitab ekraanisäästja kohe |
| *Ekraanihõive*, `Shift+Alt+Ins` | Kopeerib ekraani ristküliku lõikelauale |
| *Kasutajaekraan*, `Alt+F5` | Näitab [konsooli](console.md#konsool), kuni vajutatakse klahvi |
| *Väljundaken*, `Ctrl+O` | Paneb aknad kõrvale, et konsoolis tippida, ja toob need tagasi |
| *SmartPad*, `Alt+Q` | Avab [märkmiku](#smartpad) |
| *Prügikast sees/väljas* | Näitab või peidab prügikasti, millele failid kustutamiseks lohistatakse |
| *Mängud > Tetris ja Pentix*, `Alt+F9` | Avab [mängu](game.md) |

`Alt+X` lahkub Navigatorist. See küsib esmalt; *Ära enam küsi* küsimuses või *Väljumise kinnitus* seadete lehel
[Kinnitused](settings.md#kinnitused) lülitab küsimuse välja.
