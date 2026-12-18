# Reversi

Galda spēle divām pusēm, tumšajiem un gaišajiem. Spēlējiet pret datoru vai pret citu cilvēku pie tās pašas
tastatūras. Izvēlieties `≡ > Spēles > Reversi`.

## Noteikumi

Ar katru gājienu jūsu krāsas disku liek tukšā lauciņā tā, lai starp to un kādu citu jūsu disku taisnā līnijā
(horizontāli, vertikāli vai pa diagonāli) ieslēgtu otras puses diskus. Katrs ieslēgtais disks apgriežas jūsu krāsā.
Pirmie iet tumšie. Puse, kurai nav gājiena, izlaiž gājienu; kad neviena puse nevar iet, spēle beidzas, un uzvar puse,
kurai ir vairāk disku.

## Spēlēšana

Lauciņi, kuros varat iet, ir atzīmēti ar mazu punktu.

| Taustiņš | Ko tas dara |
|---|---|
| Bultiņas | Pārvieto kursoru |
| `Enter`, `Space` | Iet kursora lauciņā |
| `Ctrl+Z`, `Alt+Backspace` | Atsaukt: spēlē pret datoru – līdz jūsu pēdējam gājienam |
| `F2` | Jauna spēle |
| `F4` | Jūsu rezultāti pret datoru |
| `F5` | Iestatīšana |
| `Esc` | Aizver logu |

Klikšķis uz lauciņa iet tajā. Katras puses diski ir saskaitīti virs galdiņa. Zem tā logs rāda, kuram ir gājiens, kurā
lauciņā gāja dators, kad kāda puse izlaiž gājienu un kas uzvarēja. Datora pēdējais gājiens ir parādīts uz citas
krāsas fona.

## Rezultāti

Pret datoru uzvarētās, zaudētās un neizšķirti beigtās spēles tiek glabātas katram stiprumam atsevišķi.

## Iestatīšana

| Izvēle | Ko tas dara |
|---|---|
| Pretinieks | Dators vai cits cilvēks (pie tastatūras jūs mijaties) |
| Stiprums | Viegls (skatās vienu gājienu uz priekšu un ne vienmēr ir pareizs), Parasts (trīs gājienus uz priekšu), Stiprs (domā līdz sekundei par gājienu, tik tālu uz priekšu, cik paspēj) |
| Jūs spēlējat | Tumšie, kas iet pirmie, vai Gaišie |

OK sāk jaunu spēli. Tie tiek glabāti `navigator.ini` sadaļā `[plugin_reversi]`.
