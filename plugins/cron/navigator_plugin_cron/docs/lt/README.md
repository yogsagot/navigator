# Cron

Papildinys cron viename lange rodo viską, kas šiame kompiuteryje vykdoma pagal tvarkaraštį: jūsų pačių crontab,
sistemos crontab failus (`/etc/crontab` ir `/etc/cron.d`) ir systemd laikmačius, tiek sistemos, tiek jūsų.

## Langas

Jį atveria `Įrankiai > Papildiniai > Cron užduotys ir laikmačiai...`. Kiekviena eilutė yra užduotis arba laikmatis,
pirmiausia tas, kuris bus vykdomas anksčiausiai:

| Stulpelis | Ką rodo |
|---|---|
| *Kitas* | Kada jis bus vykdomas kitą kartą, apskaičiuota pagal tvarkaraštį (laikmačio – kaip sako systemd); `@reboot` užduočiai, vykdomai paleidžiant sistemą |
| *Tvarkaraštis* | Cron tvarkaraštis (`*/15 * * * *`, `@daily`) arba *laikmatis* |
| *Naudotojas* | Kaip kuris naudotojas jis vykdomas |
| *Šaltinis* | `crontab` jūsų užduotims, sistemos failo pavadinimas arba laikmačio vienetas (jūsų pačių – *(jūsų)*) |
| *Komanda* | Kas vykdoma, arba paslauga, kurią paleidžia laikmatis |

Eilutės paaiškinimas nurodo, kada laikmatis buvo vykdytas paskutinį kartą ir kurio failo kurioje eilutėje yra užduotis.
Užduotis, kuri pagal savo tvarkaraštį daugiau nebus vykdoma, rodoma blyškiai. `Ctrl+R` iš naujo perskaito viską.

## Klavišai

| Klavišas | Ką daro |
|---|---|
| `F4`, `Enter` | *Keisti*: jūsų crontab arba sistemos failas, kuriame yra užduotis, Navigator redaktoriuje |
| `Ins` | *Naujas*: jūsų crontab redaktoriuje su eilute, paaiškinančia, kaip rašoma užduotis |
| `F3` | *Žurnalas*: laikmačio paslaugos žurnalas, sekamas peržiūroje (cron savo užduočių išvestį rašo į sistemos žurnalą arba siunčia paštu) |
| `F5` | *Paleisti dabar*: laikmačio paslauga paleidžiama dabar; cron užduoties komanda įdedama į komandų eilutę, kad ją perskaitytumėte ir paleistumėte |

## Jūsų crontab redagavimas

`F4` ant vienos iš jūsų užduočių (arba `Ins`) atveria jūsų crontab redaktoriuje. Kai jį įrašote (`F2`), jis įdiegiamas
su `crontab`, ir langas jį perskaito iš naujo. Jei cron jį atmeta (klaida tvarkaraštyje), parodoma, ką pasakė cron, ir
niekas nesikeičia: pataisykite eilutę ir įrašykite dar kartą.

Sistemos crontab failai atveriami tokie, kokie yra; jiems įrašyti reikia root teisių, kurias pasiūlo redaktorius
(*Kaip root*). Laikmatis yra systemd vienetas: redaguokite jį per `Įrankiai > Papildiniai > Paslaugos` (`F4`).
