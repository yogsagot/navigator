# Ryšiai

Kaip skydelis nukreipiamas į serverį ir kaip saugomi jūsų naudojami ryšiai. Kokia yra kiekviena vieta ir kiti būdai ją pasiekti aprašyti puslapyje [Vietos, ne diskas](drives.md).

## Ryšių tvarkytuvė

Kiekvienas *Įrankiai > Ryšys* punktas, pavyzdžiui, *SSH (SFTP)* (`Alt+F11`), kairėje atveria to protokolo išsaugotus ryšius, o dešinėje vieno ryšio eilutes.

![SSH ryšio langas: kairėje trys išsaugoti ryšiai, dešinėje pirmojo vardas, kompiuteris, naudotojas, prievadas ir katalogas](shots/link-manager.svg)

- Langas atsiveria su tuščiomis eilutėmis. Užpildykite jas ir spauskite *Jungtis*, kai ryšys neišsaugotas.
- Pasirinkite ryšį skiltyje *Įrašyti*, kad jis būtų įdėtas į eilutes. Dukart spustelėjus prisijungiama.
- *Naujas* sukuria išsaugotą ryšį su vardu, kurį galite perrašyti. *Įrašyti* išsaugo tai, ką pakeitėte; pakeistas ryšys pažymimas `*`, o išeinant paklausiama, ar įrašyti. *Šalinti* pašalina ryšį.
- *Jungtis* nukreipia aktyvų skydelį ten. Iš *Įrankiai > Nuotolinis apvalkalas* vietoj to apvalkalas atveriamas lange.

Eilutės yra [ryšio](#ryšys) eilutės. Kiekviena prisimena, ką turėjo anksčiau; `Down` eilutėje atveria jos istoriją.

SSH tvarkytuvė turi dar tris:

- *ssh parinktys* perduodamos `ssh`, kai atveriamas nuotolinis apvalkalas.
- *Peradresavimai* nustato ryšio [prievadų peradresavimus](#prievadų-peradresavimai).
- *Kopijuoti raktą* įdeda vieną jūsų viešųjų raktų į serverį, kad vėlesniems ryšiams nereikėtų slaptažodžio.

rclone tvarkytuvės *Konfigūruoti* paleidžia `rclone config` nuotolinėms vietoms nustatyti.

## Ryšys

![Užpildytas SSH ryšio langas: kompiuteris, naudotojas, prievadas, katalogas ir vardas bei Įrašyti į ryšių sąrašą](shots/connect.svg)

| Eilutė | Kas tai |
|---|---|
| *Kompiuteris* | Serverio vardas arba adresas. SSH atveju tinka `Host` vardas iš `~/.ssh/config`, o tai, ką sako failas, užpildo tuščiai palikto naudotojo ir prievado reikšmes |
| *Naudotojas* | Naudotojas, kuriuo jungiamasi |
| *Prievadas* | Prievadas, kai jis nėra įprastas protokolo prievadas |
| *Katalogas* | Kur skydelis prasideda serveryje |
| *Vardas* | Vardas, kuriuo ryšys saugomas |

Eilutės įvairiuose protokoluose šiek tiek skiriasi: FTP ryšys turi *Šifruoti TLS*, kuris paverčia jį FTPS, o GVfs/KIO vieta turi tik *Vardas* ir *URI*.

*Įrašyti į ryšių sąrašą* išsaugo ryšį jo vardu, kad vėl prisijungtumėte vienu žingsniu.

## Slaptažodžiai ir slaptafrazės

Serverio slaptažodžio arba privataus rakto slaptafrazės paprašoma, kai jos ryšiui reikia. *Įrašyti į raktinę* prisimena ją darbalaukio raktinėje, todėl vėl neklausiama. Ji rodoma tik ten, kur yra raktinė jai laikyti.

## Nežinomas kompiuterio raktas

Pirmą kartą jungiantis prie SSH serverio, jo kompiuterio rakto nėra `~/.ssh/known_hosts`, ir jūsų paklausiama, ar tęsti, kaip klausia `ssh`.

![Klausimas apie nežinomą SSH kompiuterį: kompiuteris, jo rakto tipas ir kontrolinis kodas bei mygtukai Priimti, Įrašyti ir Atšaukti](shots/host-key.svg)

- *Priimti* pasitiki raktu tik šiam ryšiui.
- *Įrašyti* taip pat įrašo jį į `~/.ssh/known_hosts`, kad nebūtumėte klausiami vėl.
- *Atšaukti* neprisijungia.

Prieš priimdami palyginkite rodomą kontrolinį kodą su tuo, kurį gavote iš serverio administratoriaus.

## Prievadų peradresavimai

*Peradresavimai* SSH tvarkytuvėje išvardija ryšio prievadų peradresavimus. *Pridėti*, *Keisti* ir *Šalinti* keičia sąrašą, kuris išsaugomas su ryšiu, kai jį įrašote.

![Prievadų peradresavimų langas: du vietiniai peradresavimai, vienas nuotolinis ir vienas dinaminis SOCKS, su Pridėti, Keisti ir Šalinti](shots/port-forwards.svg)

| Rūšis | Ką daro |
|---|---|
| *Vietinis (-L)* | Šio kompiuterio prievadas veda į paskirtį, pasiekiamą iš serverio |
| *Nuotolinis (-R)* | Serverio prievadas veda į paskirtį, pasiekiamą iš šio kompiuterio |
| *Dinaminis, SOCKS (-D)* | Šio kompiuterio prievadas yra SOCKS tarpinis serveris per serverį |

*Klausymo adresas* ir *Klausymo prievadas* yra galas, laukiantis ryšių, o *Tikslo kompiuteris* ir *Tikslo prievadas* -- kur jie siunčiami. Dinaminis peradresavimas paskirties neturi.

## Įrašyti ryšiai

*Įrankiai > Įrašyti ryšiai* viename lange išvardija visų protokolų išsaugotus ryšius. *Jungtis* atveria ryšį po žymekliu, *Keisti* jį keičia, *Pridėti* sukuria naują, o *Šalinti* jį pašalina. Pakeitimai išsaugomi, kai išeinate su *OK*.

![Langas Įrašyti ryšiai: penki ryšiai per SFTP, FTP, SMB ir S3, kiekvienas su vardu, protokolu ir serveriu](shots/saved-links.svg)

*Įrankiai > Atsijungti*, `Alt+H`, užveria ryšį; skydelis, kuris jį rodė, grįžta į diską.
