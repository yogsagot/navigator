# Asistents

Asistenta spraudnis lūdz Claude, Anthropic mākslīgā intelekta modeli, paskaidrot failus, uzrakstīt čaulas komandu
tam, ko jūs aprakstāt, un uzrakstīt iesūtījumu ziņojumus. Tas kaut ko nosūta tikai tad, kad izvēlaties kādu no tā
komandām, un pirms sesijas pirmā pieprasījuma pasaka, ko tas nosūtīs.

Vajadzīga Anthropic API atslēga no Claude Console (`console.anthropic.com`). Iestatiet to
`Iestatījumi > Uzstādījumi > Asistents` ar *API atslēga...* vai vides mainīgajā `ANTHROPIC_API_KEY`. Ja Anthropic
komandrindas rīkā ir veikta pieteikšanās (`ant auth login`), tas tiek izmantots, kad atslēga nav iestatīta.
Pieprasījumi tiek apmaksāti no atslēgas konta.

## Komandas

| Komanda | Kur | Ko tā dara |
|---|---|---|
| *Paskaidrot šo failu* | `Rīki > Spraudņi > Asistents`, faila labā klikšķa izvēlne (zem *Spraudņi*) | Nosūta failu zem kursora un atver Claude paskaidrojumu skatītājā: kas tas ir par failu, kā tas uzbūvēts, kas tajā izceļas |
| *Kopsavilkt šo failu* | Tas pats | Faila būtība dažos teikumos un tā galvenie punkti |
| *Komanda pēc apraksta...* | `Rīki > Spraudņi > Asistents` | Pajautā, kas komandai jādara, un ieliek Claude uzrakstīto komandu komandrindā ar piezīmi, kas tā dara. **Tā netiek palaista**: izlasiet to, ja vajag, mainiet un nospiediet `Enter` paši |
| *Ieteikt ziņojumu (Asistents)...* | Git spraudņa iesūtīšanas loga izvēlne `Git` | Nosūta pievienoto (`git diff --cached`) un ieliek Claude uzrakstīto ziņojumu ziņojuma rindā. Pirms iesūtīšanas to labojiet |

Atbildes uz *Paskaidrot* un *Kopsavilkt* ir Markdown lapas, kas glabājas Navigator kešatmiņas direktorijā, tāpēc tās
var atvērt vēlreiz no `Skatīšanas vēsture`.

## Kas tiek nosūtīts

- *Paskaidrot* un *Kopsavilkt*: faila nosaukums un tā teksts. Par failu, kas lielāks par uzstādījumos noteikto
  robežu (sākumā 256 KiB), tiek pajautāts: var nosūtīt tā pirmo daļu vai neko. Binārie faili netiek nosūtīti.
- *Komanda pēc apraksta*: tas, ko ierakstījāt, aktīvā paneļa direktorijas ceļš, jūsu čaulas un operētājsistēmas
  nosaukums. Nekādu failu nosaukumu un nekāda failu satura.
- *Ieteikt ziņojumu*: pievienotās izmaiņas, līdz tai pašai robežai.

Katras Navigator sesijas pirmais pieprasījums pirms nosūtīšanas pajautā, nosaucot, kas tiks nosūtīts un kurš modelis.
Nekas netiek nosūtīts, kad Navigator startē, kad tiek nolasīts direktorijas saraksts vai kad skatāties failu.

Kad modelis atsakās atbildēt, jums to pasaka. Ar Opus un Sonnet pieprasījumā ir Anthropic servera puses rezerves
variants: ja viens modelis atsakās drošības apsvērumu dēļ, tā vietā tajā pašā pieprasījumā atbild cits, Anthropic
izvēlēts modelis.

## Uzstādījumi

`Iestatījumi > Uzstādījumi > Asistents`:

| Uzstādījums | Ko tas dara |
|---|---|
| *Modelis* | Claude Opus 5.5 (spējīgākais, sākumā), Sonnet 5.5 (ātrāks, par pusi lētāks) vai Haiku 5.5 (ātrākais un lētākais) |
| *Piepūle* | Cik daudz modelis domā, pirms atbild. Sākumā *Vidēja*; *Augsta* ir lēnāka un maksā vairāk, *Zema* ir ātrāka |
| *Lielākā nosūtāmā faila daļa* | Robeža KiB, virs kuras par failu tiek pajautāts |
| *Jautāt pirms sesijas pirmā pieprasījuma* | Izslēgts: nekas netiek jautāts, ja vien fails nav par lielu |
| *API atslēga...* | Iestata atslēgu, kas glabājas darbvirsmas atslēgu saišķī, kad atzīmēts *Saglabāt atslēgu saišķī*, citādi `navigator.ini` kā vienkāršs teksts. Tukša atslēga to noņem. Rinda blakus pasaka, no kurienes nāk izmantotā atslēga |
