# Failų operacijos

Kopijavimas, perkėlimas, nuorodų kūrimas, skaidymas ir kodavimas veikia su pažymėtais failais: aktyvaus skydelio pažymėtais failais arba failu po žymekliu, kai nieko nepažymėta. Daugelis operacijų kaip rezultato vietą pasiūlo kito skydelio katalogą.

## Kopijavimas ir perkėlimas

`F5` nukopijuoja pažymėtus failus, o `F6` juos pervadina arba perkelia. Abu atveria tą patį langą: eilutę, kurioje nurodoma, kur kopijuoti, kopijavimo veiksenas ir keturias parinktis.

![Kopijavimo langas: kur kopijuoti, ką daryti su jau esamais failais ir keturios parinktys](shots/copy.svg)

### Kur

Tai, ką įvedate eilutėje, lemia, kas įvyks:

| Įvedate | Ką tai reiškia |
|---|---|
| Esamą katalogą arba vardą, besibaigiantį `/` | Failai dedami į tą katalogą |
| Vardą su `*` arba `?` | Kiekvienas failas pervadinamas pagal tą kaukę ten, kur jis keliauja |
| Bet kokį kitą vardą, kai pažymėtas vienas failas | Naujas failo vardas |
| Bet kokį kitą vardą, kai pažymėta keli failai | Katalogas, kurį reikia sukurti ir į jį kopijuoti |

Kaukė taikoma vardui ir plėtiniui atskirai: `*.bak` visiems failams suteikia plėtinį `bak`. Kaukė be taško apima visą vardą, todėl `*` palieka kiekvieną vardą nepakeistą.

`F10` arba mygtukas *Medis* leidžia pasirinkti katalogą iš medžio. `Down` eilutėje atveria istoriją vietų, į kurias kopijavote anksčiau.

### Ką daryti su jau esamais failais

| Veiksena | Ką daro |
|---|---|
| *Perrašyti visus esamus failus* | Pakeičia juos nieko neklausdama |
| *Papildyti visus esamus failus* | Prideda kiekvieną failą prie jau esamo failo galo |
| *Klausti perrašant* | Klausia dėl kiekvieno. Atsakymą galima pritaikyti visiems likusiems |
| *Praleisti visus esamus* | Palieka juos ramybėje ir nukopijuoja kitus |
| *Atnaujinti senus failus* | Pakeičia failą tik tada, kai kopijuojamas yra naujesnis |

Kai klausiama, *Pervadinti* leidžia kopijai suteikti kitą vardą.

### Parinktys

- *Tikrinti laisvą vietą* sustabdo prieš kopijuojant, jei paskirties vietoje per mažai vietos.
- *Išsaugoti atributus* išsaugo kopijų leidimus, savininką ir laikus. Tai, ko išsaugoti nepavyko, pranešama; pati kopija vis tiek sėkmingai sukuriama.
- *Sekti nuorodas* nukopijuoja tai, į ką rodo nuoroda, o ne pačią nuorodą.
- *Šalinti šaltinius* po nukopijavimo ištrina originalus, todėl kopijavimas tampa perkėlimu.

Veiksena ir parinktys įsimenamos, kol išeisite iš Navigator.

### Kol tai vyksta

Eigos lange rodomas greitis ir likęs laikas. *Fonas* nusiunčia kopijavimą į foną, kad galėtumėte dirbti toliau: meniu juostoje atsiranda procentai, o spustelėjus juos langas grįžta. Jei kopijavimui reikia atsakymo, kol jis fone, procentai rodo `?` ir laukia jūsų. *Stabdyti* prieš nutraukdamas kopijavimą paklausia.

Nukopijuoti failai netenka žymėjimo; praleisti failai jį išlaiko.

`Ctrl+Z` atšaukia kopiją; žr. [Anuliavimas](#anuliavimas).

## Katalogo sukūrimas

`F7` sukuria katalogą aktyviame skydelyje. Įveskite kelią, pavyzdžiui `a/b/c`, kad būtų sukurti visi katalogai pakeliui, arba keletą vardų, atskirtų `;`, kad būtų sukurta keletas katalogų.

![Katalogo kūrimo langas su vardo eilute](shots/make-directory.svg)

## Greitas pervadinimas

`Shift+F6` arba *Failas > Pervadinimo įrankiai > Greitas pervadinimas* mažame lange paprašo naujo failo po žymekliu vardo. Jis pervadina vieną failą ten, kur jis yra; norėdami failą perkelti arba pervadinti kelis pagal kaukę, naudokite `F6`.

## Grupinis pervadinimas

`Alt+A` arba *Failas > Pervadinimo įrankiai > Grupinis pervadinimas* pervadina pažymėtus failus pagal vieną šabloną. Apatinėje pusėje esantis sąrašas parodo kiekvieną naują vardą, kol dar nieko nepadaryta, o po juo esanti eilutė pasako, kas negerai, kai vardo naudoti negalima: tuščias vardas, vardas su `/`, du failai su tuo pačiu vardu arba jau užimtas vardas.

![Grupinio pervadinimo langas: kaukės, paieška ir keitimas, parinktys, skaitiklis ir senų bei naujų vardų sąrašas](shots/multi-rename.svg)

Naujas vardas sudaromas trimis žingsniais.

**Kaukės.** *Vardo kaukė* sudaro vardą, o *Plėtinio kaukė* plėtinį. Tekstas paimamas kaip yra, o laužtiniuose skliaustuose esantis pakaitos simbolis pakeičiamas:

| Pakaitos simbolis | Ką reiškia |
|---|---|
| `[N]` | Senas vardas be plėtinio |
| `[N3]` | Jo trečias simbolis |
| `[N2-5]` | Jo nuo antro iki penkto simboliai |
| `[N2-]` | Nuo antro simbolio iki galo |
| `[N2,4]` | Keturi simboliai, pradedant nuo antro |
| `[N-3-]` | Paskutiniai trys simboliai |
| `[E]` | Senas plėtinys, iškarpomas tais pačiais būdais |
| `[P]` | Katalogo, kuriame yra failas, vardas, iškarpomas tais pačiais būdais |
| `[C]` | Skaitiklis pagal *Skaitiklis*, *Žingsnis* ir *Skaitmenys* |
| `[C10+5:3]` | Skaitiklis, prasidedantis nuo 10, didėjantis po 5 ir turintis tris skaitmenis: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Failo keitimo data ir laikas |
| `[[]` `[]]` | Simboliai `[` ir `]` |

Tuščia plėtinio kaukė palieka vardą be taško.

**Paieška ir keitimas.** *Ieškoti* ir *Pakeisti į* veikia su visu vardu, kurį sudarė kaukės.

- *Reguliarusis reiškinys* paiešką laiko reguliariuoju reiškiniu; tada pakeitime galima naudoti `\1` grupei.
- *Raidžių dydis* skiria didžiąsias raides nuo mažųjų.
- *Tik pirmas atitikmuo* pakeičia vieną atitikmenį kiekviename varde, o ne visus.

**Raidžių dydis.** *Nekeisti*, *mažosios*, *DIDŽIOSIOS*, *Žodžiai iš Didžiosios* arba *Tik pirmoji*.

*Tvarkyti vardus* sutvarko vardus prieš tuos tris žingsnius: ne UTF-8 baitai skaitomi pasirinktame *Kodų puslapis*, valdymo simboliai tampa `_`, o to paties katalogo vardai, besiskiriantys tik raidžių dydžiu, sunumeruojami.

Failas, kurio vardas lieka toks pat, paliekamas ramybėje. Vardai, kurie sukeičiami tarp failų, `a` į `b` ir `b` į `a`, pervadinami teisingai.

### Vardai, kuriuos reikia sutvarkyti

*Failas > Pervadinimo įrankiai > Žymėti blogus vardus* pažymi kiekvieną skydelio failą, kurio vardą pakeistų *Tvarkyti vardus*: vardą, kuris nėra tinkamas UTF-8, parašytą išskaidyta Unicode forma, turintį valdymo simbolį, ir vardus, kurie nuo kito skiriasi tik didžiosiomis raidėmis. Tada `Alt+A` su įjungta parinktimi *Tvarkyti vardus* juos pervadina.

## Šalinimas

`F8` arba `Del` su tuščia komandų eilute po klausimo pašalina pažymėtus failus. `Shift+F8`, `Shift+Del` arba *Failas > Šalinti vieną failą* pašalina failą po žymekliu, kad ir kas būtų pažymėta.

![Šalinimo langas, klausiantis, ar šalinti failą, su parinktimi Šalinti rekursyviai](shots/erase.svg)

- *Šalinti rekursyviai* pašalina katalogus su visu jų turiniu nesiteiraudama dėl kiekvieno.
- *Perkelti į šiukšlinę* rodoma, kai naudojama [Šiukšlinė](drives.md#šiukšlinė). Kai nepažymėta, failai pašalinami visam laikui.

Be *Šalinti rekursyviai* būsite paklausti apie netuščią katalogą ir apie failus, į kuriuos negalite rašyti; į kiekvieną klausimą galima atsakyti visiems likusiems. Kokie klausimai apskritai užduodami, nustatoma nustatymų puslapyje [Patvirtinimai](settings.md#patvirtinimai).

Ilgą šalinimą, kaip ir kopijavimą, galima nusiųsti į foną.

## Anuliavimas

`Ctrl+Z` arba *Failas > Anuliuoti failų operaciją* atšaukia paskutinę failų operaciją, o pakartotinai paspaudus ir ankstesnę, iki penkiasdešimties. Jis pasako, ką ketina daryti, ir pirma paklausia.

| Operacija | Ką daro anuliavimas |
|---|---|
| Kopija, `F5` arba įdėjimas | Pašalina tai, ką sukūrė kopija, bet tik failus, kurių nuo to laiko niekas nepakeitė: diske į šiukšlinę, kitur visam laikui |
| Perkėlimas, `F6` arba iškirpimas ir įdėjimas | Perkelia failus atgal |
| Pervadinimas, `F6`, `Alt+F6`, `Shift+F6` arba `Alt+A` | Grąžina senus vardus |
| Šalinimas į [Šiukšlinė](drives.md#šiukšlinė) | Atkuria failus iš šiukšlinės |
| `F7` sukurtas naujas katalogas | Pašalina jį, jei jis vis dar tuščias |

Failas, kurį pakeitė kopija ar perkėlimas, dingsta visam laikui, ir klausime nurodoma, kiek jų buvo. Šalinimo visam laikui, atributų ir nuorodų atšaukti negalima, kaip ir kopijavimo ar perkėlimo į archyvą arba iš jo. Operacijų sąrašas gyvuoja, kol Navigator išjungiamas, ir bendras visiems failų tvarkytuvės langams. Kol komandų eilutėje yra teksto, `Ctrl+Z` paliekamas komandų eilutei.

## Failo atributai

`Alt+E` pakeičia pažymėtų failų atributus. Taikoma tik tai, ką pakeitėte, todėl failai, besiskiriantys kitais atžvilgiais, išlaiko savo skirtumus. *Rekursyv.* pakeitimą taiko ir viskam katalogų viduje.

![Failo atributų langas puslapyje Režimas: leidimų bitai, aštuntainis režimas, naudotojas, grupė ir data](shots/file-attributes.svg)

- *Režimas* turi leidimus: skaitymo, rašymo ir vykdymo tinklelį savininkui, grupei ir kitiems, tą patį kaip aštuntainis skaičius, savininką ir grupę, datą ir laiką. Tinklelyje `R`, `W` ir `X` pažymi visą eilutę.
- *ACL* išvardija prieigos kontrolės įrašus, esančius virš režimo, ir leidžia juos pridėti, keisti bei šalinti.
- *Xattrs* išvardija išplėstinius atributus.
- *Vėliavėlės* turi failų sistemos vėliavėles, pavyzdžiui, nekeičiamas ir tik pridedamas.

Langelis, rodantis `?`, reiškia, kad failai ten skiriasi; palikite jį ramybėje, kad kiekvienas failas liktų kaip yra.

### ACL įrašai

*Pridėti* ir *Keisti* puslapyje *ACL* atveria vieną įrašą. *Tipas* nurodo, ar jis įvardija naudotoją, ar grupę, *Vardas* parenka kurį, o *Teisės* yra *Skaityti*, *Rašyti* ir *Vykdyti*. *Numatytasis, naujiems failams* paverčia jį katalogo numatytuoju įrašu: tai, kas sukuriama katalogo viduje, jį paveldi.

### Išplėstiniai atributai

*Pridėti* ir *Keisti* puslapyje *Xattrs* atveria vieną atributą, jo *Vardas* ir *Reikšmė*. Reikšmė yra tekstas, arba `0x` su šešioliktainiais skaitmenimis, arba `0s` su base64. Kabutės aplink reikšmę palieka ją tekstu.

## Nuorodos

`Shift+F5` sukuria nuorodas į pažymėtus failus jūsų nurodytame kataloge.

![Nuorodos kūrimo langas: kur dėti nuorodą, simbolinė ar kieta, ir parinktis Santykinė nuoroda](shots/links.svg)

- *Simbolinė nuoroda* sukuria mažą failą su originalo keliu. Ji gali rodyti į katalogą ir į kitą diską.
- *Kieta nuoroda* suteikia failui antrą vardą. Ji veikia tik failams ir tik toje pačioje failų sistemoje.
- *Santykinė nuoroda* įrašo kelią santykinai nuorodos atžvilgiu, todėl nuorodą ir originalą galima perkelti kartu. Ji taikoma tik simbolinėms nuorodoms.

*Failas > Nuorodos* turi daugiau: nuorodos tikslo keitimą, nuorodų darymą santykinėmis ar absoliučiomis, nutrūkusių nuorodų žymėjimą ir kiekvieno kietai susietos failo vardo rodymą.

### Nuorodų tikslo keitimas

*Failas > Nuorodos > Nuorodos tikslo keitimas* pakeičia pasirinktas simbolines nuorodas.

- Pasirinkus vieną nuorodą, eilutėje rodomas jos tikslas, kurį galite keisti. *Santykinė nuoroda* naują tikslą įrašo santykinai nuorodos atžvilgiu.
- Pasirinkus kelias, *Ieškoti* ir *Pakeisti į* pakeičia tą pačią kiekvieno tikslo dalį, ko ir reikia, kai medis buvo perkeltas.

*Paversti santykine* ir *Paversti absoliučia* perrašo kiekvienos pasirinktos nuorodos tikslą kitu būdu, nurodant tą patį failą. *Žymėti nutrūkusias nuorodas* pažymi kiekvieną skydelio nuorodą, kuri niekur nerodo: tos, kurios sąraše pažymėtos `!`, kai jame nerodoma piktogramų.

### Visi failo vardai

Failas su kietomis nuorodomis turi kelis vardus, galbūt skirtinguose kataloguose. *Failas > Nuorodos > Rodyti kietas nuorodas* suranda kiekvieną failo po žymekliu vardą jo failų sistemoje ir išvardija juos skydelyje, kaip [Failų paieška](panels.md#failo-paieška) išvardija tai, ką rado; `Enter` ant `..` grąžina atgal. Katalogai, kurių negalite skaityti, praleidžiami, todėl vardų gali būti rasta mažiau, nei failas turi. Išsamaus rodinio stulpelis *Ryšiai* rodo, kiek vardų turi failas.

## Skaidymas ir sujungimas

*Failas > Skaidymas/sujungimas* veikia su failu po žymekliu, o failo vardas nulemia, kurį iš dviejų veiksmų jis atlieka.

### Skaidymas

Bet kuris paprastas failas skaidomas į dalis, pavadintas `NAME.001`, `NAME.002` ir t. t., jūsų nurodytame kataloge.

![Failo skaidymo langas: kur dedamos dalys, dalies dydis ir kontrolinės sumos failo parinktis](shots/split.svg)

- *Dalies dydis* yra kiekvienos dalies dydis: baitų skaičius arba skaičius su `K`, `M` ar `G`, pavyzdžiui, `100M` arba `1.44M`.
- *Įrašyti kontrolinės sumos failą (.crc)* taip pat įrašo `NAME.crc`, kuriame yra failo vardas, dydis ir kontrolinė suma. Su juo sujungtą failą galima patikrinti.

Failas, ne didesnis už vieną dalį, neskaidomas. Šias dalis gali sujungti Total Commander, Double Commander ir 7-Zip.

### Sujungimas

Ant dalies (`NAME.001`) arba rinkinio `NAME.crc` komanda sudeda failą atgal jūsų nurodytame kataloge. Ji skaito dalis iš eilės, kol kurios nors trūksta. Su `.crc` failu ji taip pat patikrina rezultatą; jei kontrolinė suma nesutampa, failas paliekamas ir jums pranešama.

## UU kodavimas ir dekodavimas

UU kodavimas paverčia bet kurį failą paprastu tekstu, kurį galima siųsti ten, kur leidžiamas tik tekstas.

### Kodavimas

`Ctrl+F7` užkoduoja failą po žymekliu į `NAME.uue`. Didelis failas rašomas skyriais, po failą kiekvienam.

![UU kodavimo langas: įrašomas failas, priešdėliai, kontrolės lygis, eilučių skaičius skyriuje ir eilučių pabaigos](shots/uu-encode.svg)

- *Priešdėliai* prideda eilutes prieš duomenis: failo datą ir laiką, naudotą simbolių lentelę ir statistiką.
- *Kontrolės lygis* prideda kontrolines sumas, kad dekoduojant būtų galima rasti pažeidimus: jokios, viso failo, kiekvieno skyriaus, kiekvienos eilutės arba 64 bitų.
- *Eilučių skyriuje* nurodo, kiek duomenų eilučių patenka į vieną skyrių.
- *Paskirties formatas* parenka eilučių pabaigas: kaip DOS arba kaip UNIX.

### Dekodavimas

`Ctrl+F8` dekoduoja failą po žymekliu į jūsų nurodytą katalogą. Viename faile gali būti keli užkoduoti failai ir jų skyriai bet kokia tvarka.

- *Tikrinti esamus failus* paklausia prieš pakeičiant jau esantį failą.
- *Rodyti klaidas* parodo kiekvieną duomenyse rastą klaidą.
- *Palikti sugadintus failus* įrašo failą net tada, kai jo duomenys buvo sugadinti.

## Kontrolinės sumos

Kontrolinių sumų sąraše yra kiekvieno failo santrauka, kad vėliau failus būtų galima patikrinti dėl pažeidimo ar pakeitimo.

![Kontrolinių sumų skaičiavimo langas: penki algoritmai, vienas sąrašas ar sąrašas kiekvienam failui ir sąrašo vardas](shots/checksums.svg)

*Failas > Koduotė > Kontrolinės sumos > Skaičiuoti* apskaičiuoja pažymėtų failų ir visko pažymėtų katalogų viduje santraukas.

- *Algoritmas* yra *MD5*, *SHA-1*, *SHA-256*, *SHA-512* arba *BLAKE2b*.
- *Vienas sąrašas visiems failams* įrašo vieną sąrašą, pavadintą eilutėje *Sąrašas*. *Kiekvienam failui sąrašas* įrašo sąrašą prie kiekvieno failo.

*Tikrinti* perskaito pažymėtus sąrašus arba sąrašą po žymekliu, iš naujo apskaičiuoja juose nurodytų failų santraukas ir praneša, kiek sutapo. Failai, kurie nesutapo arba nerasti, išvardijami skiltyje *Problemos*.

Sąrašai yra tokie, kokius įrašo ir tikrina `md5sum`, `sha256sum` ir jų giminaičiai, todėl viena pusė gali patikrinti kitos darbą. Sąrašo algoritmą nurodo jo vardas, pavyzdžiui, `.sha256sum`, `.sha256` arba `SHA256SUMS`, o kitu atveju santraukų ilgis.

## Šifravimas

*Failas > Koduotė > Šifravimas* šifruoja ir išifruoja failus naudodamas GnuPG (`gpg`) arba `age`. Neįdiegta programa pilkinama.

![Failų šifravimo langas: programa, slaptafrazė arba gavėjų raktai ir dvi parinktys](shots/encryption.svg)

*Šifruoti* veikia su pažymėtais failais ir visu pažymėtų katalogų turiniu. Kiekvienas failas įrašomas šalia savęs kaip `NAME.gpg` arba `NAME.age`.

- *Programa* yra *GnuPG (gpg)* arba *age*.
- *Šifruoti kam*: *Slaptafrazė*, įvedama du kartus, arba *Gavėjų raktai*. Gavėjai skiriami tarpais: gpg atveju raktų ID ar kontroliniai kodai, age atveju raktai ar raktų failai. *Raktai...* parenka iš gpg raktų.
- *ASCII armor* įrašo užšifruotus failus kaip tekstą; gpg juos pavadina `NAME.asc`.
- *Šalinti originalus* pašalina kiekvieną failą, kai įrašoma jo užšifruota kopija.

*Išifruoti* veikia su pažymėtais užšifruotais failais arba failu po žymekliu ir kiekvieną įrašo šalia savęs be galūnės esančiu vardu. Slaptafrazės paprašoma tik tada, kai failui jos reikia, ir vieną kartą visiems.

## Teksto konvertavimas

*Failas > Koduotė > Teksto konvertavimas* perrašo pažymėtus tekstinius failus arba failą po žymekliu kita koduote arba kitomis eilučių pabaigomis. Kiekvienas failas keičiamas vietoje.

![Teksto failų konvertavimo langas: koduotė, kuria rašoma, kaip skaityti kitus failus ir eilučių pabaigos](shots/convert-text.svg)

- *Koduotė* yra koduotė, kuria failai įrašomi.
- *Ne UTF-8 skaityti kaip* yra koduotė, kuri laikoma esančia failui, kuris nėra UTF-8 ir neturi baitų tvarkos žymės. Jei nepasirinkta jokia, toks failas paliekamas ramybėje.
- *Eilučių pabaigos*: *Palikti kiekv. eilutės*, *LF (Unix)*, *CRLF (DOS, Windows)* arba *CR (klasikinis Mac)*.
- *Išsaugoti laikus* kiekvienam perrašytam failui grąžina jo turėtą laiką.

Failas, atrodantis dvejetainis, failas, kurio teksto pasirinkta koduotė negali įrašyti, ir labai didelis failas paliekami ramybėje, o jums pasakoma kodėl. Failas, kuris liktų nepakitęs, neįrašomas.

## Atverti su

*Failas > Atverti su* atveria failą po žymekliu viena iš darbalaukio programų, parinkta iš sąrašo tų, kurios tvarko jo tipą, įprastinė pirmoji.

- *Kitos programos* išvardija visas kitas įdiegtas programas.
- *Nustatyti numatytąją* parenka programą, kuria šio tipo failai atveriami nuo šiol, ir nieko neatveria.
- *Komanda...* paprašo jūsų pačių komandų eilutės. `!.!` joje reiškia failą; be jo failo vardas dedamas gale. Komanda vykdoma konsolėje, o kiekvienas plėtinys saugo naudotų komandų istoriją.

Tam reikia darbalaukio `gio` arba KDE įrankių; žr. *Darbalaukio integracija* nustatymų puslapyje [Ryšiai](settings.md#ryšiai). Failas serveryje pirma parsiunčiamas. To, ką pakeičia programa, atgal nesiunčiama; to, ką pakeičia *Komanda...*, siunčiama, kai komanda baigiasi.

`Enter` ant failo, kurio nepriima joks `extensions.ini` įrašas, taip pat atveria jį darbalaukio programa, kai nustatymų puslapyje [Failų skydeliai](settings.md#failų-skydeliai) pažymėta *Kitus failus darbalaukiui*.

## Spausdinimas

`Ctrl+F9` arba *Failas > Spausdinti* po klausimo išspausdina pažymėtus failus. Jie siunčiami į sistemos spausdintuvą per `lp` arba `lpr`, kai `lp` nėra; jie spausdina į `$PRINTER` arba numatytąjį spausdintuvą. Katalogai praleidžiami, o kiekvienam failui išėjus į spausdintuvą žymėjimas nuimamas. Redaktorius savo tekstą spausdina su `F8`.
