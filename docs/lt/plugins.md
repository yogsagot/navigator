# Papildiniai

Papildinys – tai kodas, kurį parašė ne Navigator autoriai, o kažkas kitas, ir kurį Navigator įkelia paleidžiamas.
Papildinys gali pridėti komandų, meniu punktų, langų, nustatymų, skydelio stulpelių, ryšių ir archyvų formatų arba
atsisakyti atlikti operaciją (pavyzdžiui, papildinys gali neleisti ištrinti tam tikrų failų). Papildiniai nėra DOS
Navigator dalis – jis jų neturėjo.

**Papildinys veikia su jūsų teisėmis**: jis gali skaityti ir keisti viską, ką galite jūs. Diekite papildinius iš
katalogo, kurio papildinius kažkas perskaitė, arba iš žmonių, kuriais pasitikite.

Kiekvienas papildinių pakeitimas įsigalioja, kai Navigator paleidžiamas kitą kartą. Navigator niekada neįkelia ir
neiškelia papildinio veikdamas.

## Kur papildiniai papildo meniu

Papildiniai neilgina Navigator meniu. Žaidimas yra `≡ > Žaidimai`, kuris užima *Žaidimo* vietą, kai tik įdiegiamas
žaidimo papildinys, o paties Navigator žaidimas yra pirmas. Tai, ką papildinys prideda į kitą meniu, yra to meniu
pomeniu *Papildiniai* (`Įrankiai > Papildiniai`, `Diskas > Papildiniai`), kaip ir tai, ką jis prideda į dešiniojo
spustelėjimo meniu, yra to meniu pomeniu *Papildiniai*. Kiekvienas rodomas tik tada, kai kuris nors papildinys į jį
ką nors įdėjo.

Funkcija, kuri buvo Navigator dalis, kol netapo vienu iš [paties Navigator papildinių](#paties-navigator-papildiniai), lieka savo senoje
vietoje: *Failas > Projektai*, *Failas > Koduotė > Šifravimas*, *Redaguoti > Parinktys > Padalyta peržiūra*, *Redaguoti > Kalbos serveris*, *Diskas > Katalogų dydžiai* ir *Įrankiai > Ryšys*
bei *Įrankiai > Nuotolinis apvalkalas* punktai.

## Paties Navigator papildiniai

Šiuos papildinius taip pat rašo Navigator autoriai, tačiau jie nėra Navigator paketų dalis: įdiekite papildinį iš
[katalogo](#katalogas) arba komanda `nav plugin install ID`. Įdiegto papildinio vadovas rodomas skyriuje
*Papildiniai* pagalbos turinio pabaigoje.

| Papildinys | Ką jis prideda |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP ir FTPS serverius, Windows ir Samba bendruosius aplankus, Amazon S3 ir suderinamas saugyklas bei kiekvieną rclone nuotolinę saugyklą |
| `containers`, `k8s` | Docker ir Podman konteinerius, Android įrenginius per adb, Kubernetes podus |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument ir kitus, kuriuos `F3` rodo kaip puslapį |
| `encryption` | *Failas > Koduotė > Šifravimas*, su GnuPG arba age |
| `dirsizes` | *Diskas > Katalogų dydžiai*: kas užima vietą kataloge |
| `preview` | *Redaguoti > Parinktys > Padalyta peržiūra*: Rodyti Markdown ar HTML tekstą atvaizduotą šalia jo paties |
| `lsp` | *Redaguoti > Kalbos serveris*: Teksto atvėrimas kalbos serveryje, kurį jam nurodo lsp.ini |
| `api` | *Įrankiai > Papildiniai > API klientas*: HTTP užklausos, siunčiamos ir laikomos taip, kaip jas laiko Bruno, su aplinkomis ir istorija; Postman, OpenAPI ir cURL importas |
| `irc` | *Įrankiai > Papildiniai > IRC klientas*: IRC taip, kaip jį kalba mIRC, kortelė kiekvienam kanalui ir privačiam pokalbiui, su žurnalais ir DCC failų persiuntimu |
| `projects` | *Failas > Projektai*: aplanko medis šalia redaktoriaus, jo failai kortelėse |
| `processes`, `services` | Procesų sąrašą ir sistemos monitorių; sistemos tarnybas |
| `git`, `vcs` | git žurnalą, įrašus ir šakas; būsenos raides git, Mercurial, Subversion ir Jujutsu |

Kitus išvardija katalogas: atsargines kopijas, momentines kopijas, seifus, žymes, nuotraukas, muziką, PDF įrankius,
muzikos grotuvą, cron užduotis, žiniatinklio bendrinimą, asistentą ir žaidimus.

## Langas Papildiniai

`Parinktys > Papildiniai` išvardija kiekvieną papildinį su jo versija ir būsena:

| Būsena | Ką ji reiškia |
|---|---|
| Veikia | Įkeltas ir veikia |
| Išjungta | Išjungtas; Navigator jo neįkelia |
| Nepavyko | Įkeliant arba paleidžiant jis sukėlė klaidą ir buvo praleistas. Eilutės po sąrašu pirmiausia pasako kodėl; [`Kodėl`](#kai-papildinys-nepavyksta) parodo visą ataskaitą |
| Ne šiam Navigator | Jis parašytas kitai Navigator arba jo papildinių sąsajos versijai ir neįkeliamas |
| Įjungtas perkrovus, Išjungtas perkrovus, Pašalintas perkrovus, *versija* perkrovus | Pakeitimas, laukiantis, kol Navigator bus paleistas iš naujo |

Eilutės po sąrašu yra apie papildinį po žymekliu: kodėl jis nepavyko ar yra praleistas, jei taip, tada jo aprašas,
kategorija ir žymės, o tada iš kur jis: įdiegtas Navigator, įdiegtas su pip arba katalogas `plugins/` šalia
`navigator.ini`.

| Mygtukas | Ką jis daro |
|---|---|
| Įjungti, Išjungti | Įjungia arba išjungia papildinį nuo kito paleidimo. Tai įrašoma į `navigator.ini`, skyriuje `[plugins]` |
| Šalinti | Pašalina Navigator įdiegtą papildinį ir klausia, ar pašalinti ir jo nustatymus, jo lenteles duomenų bazėje bei jo failus. Su pip įdiegtas papildinys šalinamas su pip; esantis `plugins/` – ištrinant jo katalogą |
| Įdiegti | Įdiegia papildinį iš failo arba adreso (žr. toliau) |
| Katalogas | Atveria [katalogą](#katalogas) |
| Nustatymai | Atveria papildinio puslapį `Parinktys > Nustatymai`, jei veikiantis papildinys jį turi |
| Kodėl | Nepavykusiam arba praleistam papildiniui: [kodėl](#kai-papildinys-nepavyksta), visa |
| Perkrauti | Iš naujo paleidžia Navigator, išlaikydamas langus darbalaukyje, kad pakeitimai įsigaliotų. Apie neįrašytus tekstus ir darbą fone jis klausia taip pat, kaip išeinant |
| Užverti | Užveria langą. Tai, ką padarė mygtukai, išlieka |

## Kai papildinys nepavyksta

`Kodėl` atveria langą su priežastimi, dėl kurios papildinys nepavyko, o po ja – ataskaita, kurią Navigator įrašė į
`errors.log` (šalia savo duomenų bazės), kai papildinys sukėlė klaidą, kol buvo importuojamas, registruojamas arba
paleidžiamas: klaida ir kodo eilutės, iš kurių ji kilo, paskutinė eilutė – pati klaida. `Kopijuoti` padeda priežastį
ir ataskaitą į iškarpinę, kad galėtumėte nusiųsti papildinio prižiūrėtojui. Papildinys, praleistas dar prieš
paleidžiant bet kurį jo kodą (nepavyko perskaityti jo `plugin.toml` arba jis skirtas kitam Navigator), ataskaitos
neturi: priežastis yra viskas, kas yra.

Dažnos priežastys:

| Priežastis | Ką daryti |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Papildiniui reikia neįdiegtos bibliotekos. Įdiekite jį iš naujo iš katalogo, kuris įdiegia tai, ko reikia, arba įdiekite biblioteką |
| `... is not an installed package` | Įėjimo taškas nurodo paketą, kurio Python neranda: su pip pašalintas, bet ne iki galo papildinys. Įdiekite jį iš naujo arba pašalinkite su pip |
| `... has the id` | Du papildiniai turi tą patį ID; įkeliamas pirmas rastas, o kitas praleidžiamas |

## Katalogas

`Katalogas` perskaito papildinių indeksą – Navigator prižiūrėtojų perskaitytų papildinių sąrašą – ir rodo juos tokio
dydžio tinklelyje, kokį leidžia ekranas. Rašykite į `Paieška` (arba tiesiog rašykite tinklelyje), kad liktų
papildiniai, kurių pavadinime, apraše arba žymėse yra kiekvienas įvestas žodis. `Kategorija` palieka vienos rūšies
papildinius: failai ir diskai, žiūryklės ir dokumentai, programavimas, sistema, daugialypė terpė, produktyvumas, DI,
žaidimai arba visi. Kiekviena eilutė rodo:

| Stulpelis | Ką jis rodo |
|---|---|
| Būsena | *Įdiegta*, *Atnaujinimas* (išleista naujesnė nei jūsų laida), *Nepasiekiama* (jokia laida netinka šiam Navigator, Python ar kompiuteriui) arba nieko: neįdiegta |
| Papildinys, Vardas | Papildinio ID ir jo pavadinimas |
| Kategorija | Kokios rūšies tai papildinys (pakankamai plačiame ekrane; kitaip rodoma po tinkleliu) |
| Naujausia | Jo naujausia laida, tinkanti šiam Navigator, Python ir kompiuteriui |
| Įdiegta | Jūsų turima versija, jei tokia yra |
| Aprašas | Ką jis daro (pakankamai plačiame ekrane; kitaip rodoma po tinkleliu) |

Įdiegti papildiniai piešiami sąrašo paryškinimo spalva, atnaujinimai – pusjuodžiu šriftu, o nepasiekiami – blyškiai.
Spustelėkite stulpelio pavadinimą, kad rikiuotumėte pagal jį, ir dar kartą, kad apverstumėte tvarką. Eilutė virš
tinklelio skaičiuoja išvardytus papildinius, kiek jų įdiegta ir kiek turi atnaujinimą. Po tinkleliu yra papildinio po
žymekliu aprašas, jo kategorija ir žymės bei tai, kas iš jo įdiegta.

Mygtukas šalia pasako, ką jis padarys: `Įdiegti` įdiegia naujausią tinkamą laidą, `Atnaujinti` ja pakeičia jūsų
versiją, o kai turite naujausią, ant jo parašyta `Įdiegta` (ir jis nieko nedaro). Dukart spustelėjus eilutę arba
paspaudus Enter ant jos, nutinka tas pats. Katalogas lieka atvertas, o jo eilutė tampa *Įdiegta*, tad galite pereiti
prie kito papildinio. `Naujinti visus`, viršuje, atnaujina kiekvieną papildinį, turintį atnaujinimą, vieną po kito po
eigos juosta; `Atšaukti` sustoja, kai baigiamas diegiamas papildinys, o nepavykęs papildinys nurodomas pabaigoje, kol
kiti vis tiek atnaujinami. Tai, kas įdiegta, veikia nuo kito Navigator paleidimo: užvėrus katalogą grįžtama į langą
Papildiniai, kur tai padaro `Perkrauti`.

Kiekvienas papildinys ir kiekviena jam reikalinga biblioteka atsiunčiami ir patikrinami pagal indekso pateiktą
kontrolinę sumą; besiskiriantis failas atmetamas. Indeksas pasirašytas, ir Navigator tikrina parašą, kai įdiegta
`gpg`. Kai eilutė katalogo apačioje sako, kad indeksas nepatikrintas, Navigator negalėjo jo patikrinti ir pasikliauja
saugiu ryšiu bei kontrolinėmis sumomis.

## Diegimas iš failo

`Įdiegti` paprašo papildinio wheel (`.whl` failo), jo paketo `.zip` arba bet kurio iš jų `https://` adreso. Niekas
neperžiūrėjo taip įdiegto papildinio, todėl Navigator prieš diegdamas paklausia.

## Iš komandinės eilutės

Komanda `nav plugin` daro tą patį neatverdama Navigator:

```
nav plugin list                    kiekvienas papildinys ir jo būsena
nav plugin search WORDS            katalogo papildiniai su tais žodžiais (--category ID: vienos rūšies)
nav plugin install NAME            papildinys iš katalogo (NAME==VERSION vienai laidai)
nav plugin install FILE.whl        papildinys iš failo arba https:// adreso, paklausus
nav plugin update                  naujesnės laidos to, ką įdiegė katalogas
nav plugin disable NAME            ir enable
nav plugin remove NAME             --purge pašalina ir jo nustatymus, lenteles bei failus
nav plugin info NAME               ką papildinys sako apie save ir kur jis yra
```

`nav --no-plugins` paleidžia Navigator be jokio papildinio – tai padeda, kai papildinys neleidžia Navigator veikti.

## Kur laikomi papildiniai

Navigator savo įdiegtus papildinius laiko `~/.local/share/navigator/plugins/` (po `$XDG_DATA_HOME`, kai jis
nustatytas), o paties papildinio failus – `~/.local/share/navigator/plugin-data/`. Navigator neįkelia jokio papildinio
iš katalogo, kurį gali keisti kitas naudotojas. Papildinio pagalbos puslapiai išvardyti šios pagalbos turinio puslapyje,
skyriuje *Papildiniai*.
