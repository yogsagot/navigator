# Redaktor

`F4` avab kursori all oleva faili redaktoris. Iga käsk on ka menüüs *Redaktor*, mis on menüüribal, kui redaktor on
avatud.

![Redaktor Pythoni failiga: tekst on värvitud ning alumisel raamil on rida, veerg, reavahetus ja kodeering](shots/editor.svg)

## Klahvid

| Klahv | Mida teeb |
|---|---|
| `F2` | Salvestab |
| `Shift+F2` | Salvestab teise nime all |
| `Ctrl+F4` | Sulgeb redaktori; kui teksti on muudetud, küsib enne |
| `Alt+Backspace` | Võtab tagasi |
| `Alt+Shift+Backspace` | Teeb uuesti |
| `Ctrl+Y` | Kustutab rea |
| `Ctrl+Backspace` | Kustutab sõna vasakul |
| `Ctrl+N` | Lisab rea |
| `F7`, `Ctrl+F7` | [Otsing ja asendamine](#otsing-ja-asendamine) |
| `Alt+G` | [Mine reale](#mine-reale) |
| `Alt+PgUp` | Loetleb varem muudetud failid |

## Faili avamine

| Klahv või käsk | Mida avab |
|---|---|
| `F4` | Kursori all oleva faili |
| `Alt+F4`, `Ctrl+K`, *Fail > Muuda > Alternatiivne muutmine* | Kursori all oleva faili teises redaktoris: vt allpool |
| `Shift+F4`, *Fail > Muuda > Muuda uut faili* | Faili, mille nimetate [failikastis](dialogs.md#faili-valimine). Veel olematu nimi luuakse salvestamisel |
| *Fail > Muuda > Ava* | Faili, mille valite failikastis, failihaldurit vajamata. Veel olematu nimi luuakse salvestamisel |
| `Alt+PgUp` | Faili varem muudetud failide loendist |

`F4` kasutab Navigatori redaktorit ja *Alternatiivne muutmine* mõnda muud programmi: seda, mille `editors.ini`
failile nimetab ([failiseosed](user-menu.md#failiseosed)), vastasel juhul terminali paigaldatud redaktorite
loendit, näiteks `vim` või `nano`, ja valitud redaktor töötab omaenda aknas. Kui [sätete](settings.md#süsteem) lehel
Süsteem on *Sisemine redaktor* märkimata, vahetavad kaks klahvi kohad: `F4` käivitab `editors.ini` programmi,
vastasel juhul `$EDITOR`-i, ja *Alternatiivne muutmine* kasutab Navigatori redaktorit. `Ctrl+K` on olemas, sest
paljud aknahaldurid sulgevad `Alt+F4` peale terminali.

`F4` kataloogil avab selle [faili atribuudid](file-operations.md#faili-atribuudid).

Varem muudetud fail avaneb seal, kus selle pooleli jätsite.

## Plokid ja lõikelaud

Ploki märkimiseks hoidke kursorit liigutades all `Shift`-klahvi või lohistage hiirega.

| Klahv | Mida teeb |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopeerib ploki |
| `Shift+Del`, `Ctrl+X` | Lõikab ploki |
| `Shift+Ins`, `Ctrl+V` | Kleebib |
| `Ctrl+Del` | Kustutab ploki |
| `Alt+Shift+I`, `Alt+Shift+O` | Suurendab ja vähendab ploki taanet |
| `Alt+Shift+U`, `Alt+Shift+L` | Teeb ploki suurtähtedeks, väiketähtedeks |
| `Alt+T` | Sorteerib ploki read |
| `Alt+H` | Peidab või näitab ploki |

[Kopeerimine ja kleepimine](clipboard.md) selgitab, millised kopeerimis- ja kleepimisklahvid millises terminalis
töötavad.

Alammenüü *Valikud* lülitab selle akna käitumist, näiteks automaatset taanet, reanumbreid ja süntaksi esiletõstu.
Millega uus redaktor algab, määratakse sätete lehel [Redaktor/vaatur](settings.md#redaktorvaatur).

## Otsing ja asendamine

`F7` otsib teksti ja `Ctrl+F7` asendab selle. `Shift+F7` kordab viimast otsingut, asendamine kaasa arvatud.

Kast avaneb oletusega, mida otsite: märgitud tekst, kui see on ühel real, vastasel juhul sõna kursori all.

![Redaktori asendamise kast: otsitav tekst, uus tekst, valikud, suund, ulatus ja algus](shots/editor-replace.svg)

- *Tekst* on otsitav tekst. `Down` real avab varasemate otsingute ajaloo.
- *Uus tekst* on asendamisel see, mis selle asemele pannakse.

### Valikud

- *Tõstutundlik* eristab suuri tähti väikestest.
- *Ainult terved sõnad* jätab vahele vaste, mis on pikema sõna osa.
- *Küsi asendamisel* küsib enne iga asendamist: *Jah*, *Ei*, *Kõik* selle ja kõigi järgmiste jaoks või *Loobu*.

### Kust otsida

- *Suund*: *Edasi* teksti lõpu poole või *Tagasi* selle alguse poole.
- *Ulatus*: *Kogu tekst* otsib kogu tekstist, *Valitud tekst* ainult märgitud plokist.
- *Algus*: *Kogu ulatus* algab ulatuse algusest, *Kursorist* kursorist.

### Asendamine

*OK* asendab esimese vaste. *Asenda kõik* asendab kõik ja ütleb, mitu asendati. Iga asenduse saab eraldi tagasi
võtta.

### Otsinguriba

`Ctrl+F` ja `Ctrl+R` avavad kasti asemel riba redaktoriakna sees. See otsib trükkimise ajal, valgustab kõik ekraanil
olevad vasted ja oskab otsida regulaaravaldisega.

## Mine reale

![Kast Mine reale, mille real on 120, viimati trükitud number](shots/go-to-line.svg)

`Alt+G` küsib reanumbrit ja paneb kursori sellele reale. Ridu loetakse 1-st. Kast avaneb viimati trükitud numbriga.

## Veerised

![Kast Veerised: vasak veeris 0, parem veeris 72 ja lõigu taane 4](shots/margins.svg)

*Redaktor > Lõik > Veerised* seab kolm numbrit, mille vahel lõigu vormindamine töötab. Need kehtivad ainult sellele
redaktoriaknale; algväärtused tulevad redaktori seadistusest.

- *Vasak veeris* on veerg, kus iga rida algab.
- *Parem veeris* on viimane veerg, milleni rida võib ulatuda.
- *Lõik* on veerg, kus lõigu esimene rida algab.

Lõigu vormindamiseks märkige see plokina ja vajutage `Alt+J` selle joondamiseks mõlemale poole, `Alt+L` vasaku
veerise äärde, `Alt+R` parema äärde või `Alt+C` keskele. Kogu plokki käsitletakse ühe lõiguna.

## Süntaksi esiletõst

Redaktor ja vaatur värvivad programmi, veebilehe, seadistusfaili ja paljude muude teksti selle järgi, mis iga osa
on. Millise värvingu fail saab, otsustatakse selle nime järgi failis `highlight.ini` ja tundmatu laiendiga skripti
puhul selle esimese rea järgi, näiteks `#!/bin/sh`: *Valikud > Muuda esiletõstu faili* avab selle faili
redaktoris.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Iga sektsioon on [failimask](panels.md#failimaskid). Esimene sektsioon, mis failile sobib ja nimetab `lexer`-i,
  valib keele; faili, mida ükski sektsioon ei võta, jäetakse Pygmentsi arvata.
- `lexer` nimetab keele nii, nagu Pygments seda nimetab (`python3 -m pygments -L lexers` loetleb need). `none`
  ei värvi midagi; `auto` laseb Pygmentsil nime ja sisu järgi arvata.
- Sektsioon võib seada ka nende failide redaktorivalikuid nimedega, mis neil on faili `navigator.ini` jaotises
  `[editor]`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` ja teised. Iga valik tuleb esimesest seda seadvast sobivast sektsioonist. Faili enda kommentaarid
  loetlevad need kõik. Varem muudetud fail säilitab valikud, millega see jäeti.

Ühe akna jaoks valib *Redaktor > Failitüüp* (`Ctrl+Shift+H`) teise keele ja *Redaktor > Valikud > Süntaksi
esiletõst* lülitab värvimise välja ja sisse. Värvid on teema omad.

## Jagatud eelvaade

*Redaktor > Valikud > Jagatud eelvaade* (`Ctrl+Shift+P` või `‖` alumisel raamil) näitab Markdowni või HTML-faili
renderdatuna selle teksti paremal pool, nagu `F3` [märgistusvaade](viewer.md#mida-see-eriliselt-näitab) seda näitab,
ja hoiab selle sammu pidamas sellega, mida trükite. Renderdatud pool järgib teksti: selle ülaosa on see osa, milles
on teksti esimene ekraanil olev rida. Lohistage joont kahe poole vahel, et teha kumbki pool laiemaks; topeltklõps
jagab need jälle võrdselt. Kirje on teiste failide puhul hall. Fail avaneb jälle jaotusega, nagu selle jätsite.

![Redaktor Markdowni failiga: tekst vasakul ja samad märkmed renderdatuna paremal](shots/editor-preview.svg)

## Keeleserverid

Keeleserver on programm, mis mõistab ühte keelt -- Python, C, Rust, Go, TypeScript ja teised -- ning ütleb, mis
tekstil kirjutamise ajal viga on. Kui *Redaktor > Valikud > Keeleserver* on sees, avab redaktor teksti selle failitüübi
serveris, saadab sellele, mida trükite, ja allajoonib selle, millest server teatab. Kui *Reanumbrid* on sees, näitab
numbri kõrval märk rida: viga, hoiatus või märkus.

Server teab ka tekstis olevaid nimesid: kus iga on defineeritud, kus seda kasutatakse ja mis see on.

| Klahv | Mida teeb |
|---|---|
| `Alt+Down` | Läheb järgmise probleemi juurde, ringiga esimese juurde; selle teade näidatakse möödaminnes |
| `Alt+Up` | Läheb eelmise juurde |
| `F12` | Läheb kohta, kus kursori all olev nimi on defineeritud, avades selle faili, kui see on teine -- projektis projekti akna kaardil; mitu kohta pakutakse kastis |
| `Shift+F12` | Kõik kohad, kus kursori all olevat nime kasutatakse, kastis; valige üks, et sinna minna |
| `Ctrl+Alt+Left` | Läheb tagasi sinna, kust viimane `F12` või viide võeti; uuesti eelmise juurde |
| `Ctrl+Shift+I` | Mida server kursori all olevast nimest ütleb -- selle tüüp, dokumentatsioon -- selle kõrval, kuni järgmise klahvini |
| `Ctrl+Space` | Nimed, mis kursorile võivad minna, kastis selle all; trükkimine kitsendab loendit, `Enter` paneb valitud nime alustatud nime asemele. Ainus nimi läheb sisse kohe |
| `Ctrl+Shift+Space` | Kutse, milles kursor on: selle parameetrid, trükitav neist esile tõstetud |
| `Ctrl+Alt+L` | Vormindab teksti nii nagu server: taanded, tühikud, reamurdmised. Kui plokk on märgitud, ainult selle read, kui server oskab |
| `Shift+F6` | Nimetab kursori all oleva nime ümber: küsib uue nime ja muudab selle kõikjal, kus seda kasutatakse |
| `Alt+Enter` | Mida server siin teha pakub -- parandada kursori all olev probleem, korrastada impordid -- kastis; valige üks, et see teha |

Mida need muudavad, muudetakse redaktoris, mitte kunagi otse kettal: fail, kuhu muudatus ulatub ja mis pole avatud,
avatakse omaenda aknas, tekst muudetud ja salvestamata, nii et saate seda vaadata ja salvestada -- või seal tagasi
võtta, üks samm iga faili kohta. Lõpetamine, mis vajab importi, toob selle kaasa samas tagasivõtmise sammus.

Mõni neist tuleb trükkimisel iseenesest: pärast `.` avaneb nimede kast ja pärast `(` näitavad kutse parameetrid
kursori kõrval ning järgivad teid ühelt järgmisele, kui trükite komasid -- millised märgid seda teevad, on serveri
valik.

Kõik need on menüüs *Redaktor > Keeleserver* ja teksti peal parema klõpsuga menüüs *Keeleserveri tööriistad*,
koos käsuga *Probleemid...* (`Ctrl+Alt+P`), mis loetleb kõik probleemid kastis, kust üks valida. Hiire hoidmine
allajoonitud sõnal näitab ka selle teadet. `Ctrl+Shift+I` ja
`Ctrl+Shift+Space` jõuavad Navigatorini ainult terminalis, mis oskab kitty klaviatuuriprotokolli; mujal kasutage
menüüd.

Valik on uue redaktori jaoks väljas; *Keeleserver* menüüs *Valikud > Konfiguratsioon > Redaktor/vaatur* lülitab
selle sisse kõigile. See, milline server millise faili jaoks töötab, on `lsp.ini`, mis asub faili `navigator.ini`
kõrval ja mille avab *Valikud > Muuda keeleserverite faili*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Iga sektsioon on [failimask](panels.md#failimaskid); esimene, mis failile sobib, valib serveri.
- `command` on serveri käsurida. Tühi või `none` tähendab, et nende failide jaoks serverit pole.
- `language` on keele nimi, nagu serverid seda tunnevad.
- `roots` nimetab failid või kaustad, mis märgivad projekti ülemist kausta, otsituna faili kaustast ülespoole.
  Server käivitatakse iga projekti jaoks üks kord, seda jagavad kõik selle failid ja see peatatakse minut pärast
  selle viimase faili sulgemist.

Fail loetleb tavalised serverid: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ja `jdtls`. Need pole Navigatori osa: paigaldage need, mida
soovite. Paigaldamata serverist öeldakse üks kord, kui fail seda esimest korda küsib. Serveris avatakse ainult
kettal olevad failid; kaugseadmel või arhiivis olevat faili muudetakse nagu varem.

## Projektid

![Projekt: selle kausta puu vasakul, kaks faili kaartidel ja teise teksti](shots/project.svg)

*Fail > Projektid > Ava...* valib kausta [puust](trees.md#kataloogi-vahetamine) ja avab selle projektina: redaktoriaken,
mille vasakul on kausta failid puus ja teksti kohal iga avatud faili kaart. Kaust võib olla kettal või kus tahes,
kuhu paneel ulatub, näiteks SFTP server, arhiiv või konteiner; teiselt seadmelt pärit fail tuuakse kohale ja
pannakse salvestamisel tagasi, nagu `F4` seal teeb.

| Klahv või hiir | Mida teeb |
|---|---|
| `Enter` või topeltklõps failil puus | Avab selle kaardil või toob selle kaardi ette |
| `Enter` kataloogil, `+`, `-` | Avab või sulgeb haru |
| `Alt+F1` | Liigub puu ja teksti vahel |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Järgmine kaart, eelmine kaart |
| Klõps kaardil | Näitab selle faili |
| Klõps kaardi `×`-il | Sulgeb selle; kui teksti on muudetud, küsib enne |
| Kaardi lohistamine | Liigutab seda mööda riba |
| Parem klõps kaardil | *Sulge*, *Sulge kõik*, *Sulge teised* |
| Joone lohistamine puu ja teksti vahel | Teeb puu laiemaks või kitsamaks; topeltklõps paneb selle tagasi |
| `Ctrl+R`, `Ctrl+H` puus | Loeb puu uuesti; näitab või peidab punktfailid |

Iga kaart hoiab oma kursorit, plokki, märke ja tagasivõtmist ning `F2`, otsing ja menüü *Redaktor* töötavad näidatud
kaardil. `Ctrl+F2` salvestab kõik muudetud kaardid. Akna sulgemine küsib iga muudetud faili kohta järjest.

*Fail > Projektid > Loend...* loetleb varem avatud projektid, uusimad eespool, nagu varem muudetud failide loend
(`Space` kinnitab ühe, `Delete` unustab). Projekt avaneb uuesti nii, nagu selle jätsite: selle kaardid, näidatud
kaart, iga faili koht, puu laius ja selle avatud harud. Viimased viis avatud projekti on loetletud ka menüü
*Projektid* enda lõpus, numbritega `1` kuni `5`.
