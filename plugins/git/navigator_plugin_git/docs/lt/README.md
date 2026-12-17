# Git

Git papildinys atneša git į Navigator: kiekvieno failo būseną ir šaką skydeliuose bei PyCharm git įrankius --
saugyklos istoriją su jos šakomis, langą pakeitimams paruošti ir komituoti ir šakų langelį. Jis dirba su saugykla,
kurioje yra aktyvus skydelis, ir pats paleidžia komandą `git`, todėl jam tereikia įdiegto git.

| Komanda | Klavišas | Ką atveria |
|---|---|---|
| `Įrankiai > Papildiniai > Git > Istorija` | `Ctrl+Shift+G` | [Istorija](#istorija) |
| `Įrankiai > Papildiniai > Git > Komituoti...` | `Alt+Shift+G` | [Komitavimo langas](#komitavimo-langas) |
| `Įrankiai > Papildiniai > Git > Šakos...` | `Ctrl+Shift+B` | [Šakos](#šakos) |

Klavišas, kurį jau naudoja kitas papildinys ar jūsų pačių klavišų priskyrimai, paliekamas laisvas; `Parinktys >
Konfigūracija > Klavišų priskyrimai` langų klavišus rodo skyriuose *Git istorija* ir *Git komitas*. Už saugyklos ribų
komandos yra pilkos, o meniu pasako kodėl. Skydelio failo kontekstiniame meniu (skyriuje *Papildiniai*) yra *Git: šio
failo istorija*, kuri atveria tik to failo Istoriją.

## Istorija

Kairėje yra šakos: *Visos šakos*, išregistruotoji (*HEAD*), vietinės, nutolusios (pagal nutolusią saugyklą) ir žymės.
`Enter` ant šakos parodo jos istoriją.

Dešinėje yra komitai, naujausi viršuje, kiekvienas su komitų grafu, šakomis ir žymėmis prie jo, tema, autoriumi, data
ir trumpuoju maišu. Rašomas tekstas patenka į virš jų esančią eilutę *Filtras*, kuri palieka tik tuos komitus, kurių
temoje, autoriuje ar maiše yra kiekvienas įvestas žodis. Istorija nuskaito tiek komitų, kiek nurodyta `Parinktys >
Nustatymai > Git` (iš pradžių 1000).

Po komitais rodomas komitas po žymekliu (jo maišas, autorius, data ir visa žinutė) ir failai, kuriuos jis pakeitė.
`Enter` ar `F3` ant failo parodo jį šalia jo versijos prieš komitą.

| Klavišas | Ką daro |
|---|---|
| `Tab`, `Shift+Tab` | Pereina tarp šakų, komitų ir failų |
| `Enter` | Ant šakos parodo jos istoriją; ant komito pereina prie jo failų; ant failo parodo jo pakeitimus |
| `F3` | Failas po žymekliu šalia jo versijos prieš komitą |
| `Ctrl+A` | Visų šakų istorija |
| `Ctrl+R` | Iš naujo nuskaito saugyklą |
| `Esc` | Uždaro langą |

## Komitavimo langas

Darbinio medžio pakeitimai, suskirstyti į *Konfliktai*, *Paruošti*, *Pakeitimai* ir *Nesekami*, kiekvienas failas su
raide, kurią jam suteikia skydeliai: `M` pakeistas, `A` pridėtas, `D` ištrintas, `R` pervadintas, `?` nesekamas, `U`
konflikte. Failas, pakeistas ir paruoštoje dalyje, ir po jos, rodomas du kartus.

| Klavišas | Ką daro |
|---|---|
| `Space`, `Ins` | Paruošia failą po žymekliu arba, jei jis paruoštas, jį išima; ant grupės antraštės – visą grupę. Paruošus konflikte esantį failą, jis pažymimas kaip išspręstas |
| `Gray +`, `Gray -` | Paruošia visus pakeitimus, išima viską |
| `Enter`, `F3` | Failas šalia kitos jo versijos: paruoštas failas šalia HEAD versijos, kiti šalia paruoštos |
| `F4` | Redaguoja failą |
| `Ctrl+Enter` | Komituoja |
| `Ctrl+R` | Iš naujo nuskaito darbinį medį |

Žinutę parašykite eilutėje *Žinutė* arba visą ją Navigator redaktoriuje per *Žinutė...*: išsaugokite ją ten, ir langas
ją paims atgal. Pažymėkite *Taisyti*, kad pakeistumėte paskutinį komitą užuot kūrę naują; tuščia žinutė tada užpildoma
paskutinio komito žinute. *Komituoti* yra pilkas, kol niekas nėra paruošta arba nėra žinutės. *Atšaukti...* paklausęs
atšaukia failo po žymekliu pakeitimus (arba visos grupės, ant jos antraštės); failai, kurių git neseka, nepaliečiami.

Langas iš naujo nuskaito darbinį medį kiekvieną kartą, kai Navigator išsaugo failą ar baigia kopijuoti, perkelti ar
trinti.

Kiti papildiniai gali įtraukti žinutės rašymo būdų į lango meniu *Git*: assistant papildinio *Pasiūlyti žinutę
(Asistentas)...* ją parašo pagal tai, kas paruošta.

## Šakos

Šakų langelis: išregistruotoji šaka yra jo pavadinimas, toliau *Nauja šaka...*, *Perjungti į žymą ar versiją...*,
vietinės šakos ir nutolusios. Pasirinkus šaką, atveriama, ką su ja galima padaryti:

- *Perjungti* persijungia į ją. Nutolusi šaka išregistruojama kaip nauja vietinė šaka, kuri ją seka.
- *Nauja šaka iš čia...* sukuria ten prasidedančią šaką ir persijungia į ją.
- *Sulieti į dabartinę* sulieja ją į išregistruotąją šaką. Kai suliejimas sustoja dėl konfliktų, tai praneša langelis:
  išspręskite juos, paruoškite failus Komitavimo lange ir komituokite.
- *Pervadinti...* pervadina vietinę šaką.
- *Šalinti* paklausęs pašalina vietinę šaką. Šaka, kurios komitų nėra jokioje kitoje šakoje, pašalinama tik po antro
  klausimo.

Kai git atsisako (pavyzdžiui, dėl darbinio medžio pakeitimų, kuriuos perjungimas perrašytų), rodomas jo paties
pranešimas. Po kiekvieno pakeitimo skydeliai ir atverti papildinio langai iš naujo nuskaito saugyklą.

## Būsena skydeliuose

Git darbiniame medyje kiekvienas skydelio rodomas failas ir katalogas baigiasi raide, nuspalvinta `Parinktys > Spalvos`
įrašų *VCS* spalvomis:

| Raidė | Reikšmė |
|---|---|
| `M` | Pakeistas |
| `A` | Pridėtas (paruoštas) |
| `D` | Ištrintas |
| `R` | Pervadintas ar nukopijuotas |
| `?` | Nesekamas |
| `!` | Ignoruojamas |
| `U` | Nesulietas: konfliktas, kurį reikia išspręsti |

Katalogas gauna stipriausią raidę iš to, kas po juo pakeista (`U`, tada `M`, `D`, `R`, `A`, `?`); ignoruojamas failas
apie savo katalogą nieko nepasako. Skydelio antraštėje nurodoma šaka ir kiek ji yra priekyje ir atsilieka nuo savo
upstream šakos (`main ↑2↓1`; atjungtas HEAD rodo savo komitą), o antraštės paaiškinimas tą patį pasako žodžiais. Šaka
užleidžia vietą anksčiau, nei kelias būtų sutrumpintas tiek, kad jo nebebūtų galima perskaityti.

Git nuskaitomas po kiekvieno sąrašo, atskiroje papildinio gijoje, todėl lėtas `git status` niekada nesulaiko skydelio.
Įjungus *Automatinis atnaujinimas* (`Parinktys > Failų tvarkytuvė > Sąranka`), už Navigator ribų atliktas `git add` ar
`git commit` matomas iš karto. Skaitomas tik vietinis diskas, niekada ne archyvas ar sąrašas *Paieška:*.

## Nustatymai

`Parinktys > Nustatymai > Git`:

| Nustatymas | Ką daro |
|---|---|
| *Komitų per kartą* | Kiek komitų nuskaito Istorija |
| *Piešti komitų grafą* | Grafas šalia temų |
| *Atverti istoriją su visomis šakomis* | Istorija pradedama nuo visų šakų istorijos, kitaip nuo išregistruotosios šakos |
| *Git būsena* | Kiekvieno failo raidė ir šaka skydeliuose ([Būsena skydeliuose](#būsena-skydeliuose)) |
