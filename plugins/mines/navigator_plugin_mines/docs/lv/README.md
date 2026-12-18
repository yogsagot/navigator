# Mīnas

Mīnu lauka spēle: dažos lauka lauciņos ir paslēptas mīnas. Atveriet visus lauciņus, kas nav mīnas; atvērts lauciņš
rāda, cik mīnu tam pieskaras. Atverot mīnu, spēle ir zaudēta. Izvēlieties `≡ > Spēles > Mīnas`.

## Spēlēšana

Jūsu pirmais lauciņš nekad nav mīna, un tas atver apgabalu, no kura sākt. Lauciņš, kam apkārt nav mīnu, atver arī
savus kaimiņus. Lauciņu, par kuru esat drošs, atzīmējiet ar karodziņu; skaitītājs virs lauka rāda atlikušās mīnas,
atskaitot jūsu karodziņus.

| Pele | Ko tas dara |
|---|---|
| Kreisā poga | Atver lauciņu. Uz atvērta skaitļa, kuram visi karodziņi ir izlikti, atver visus pārējos lauciņus ap to |
| Labā poga | Atzīmē lauciņu ar karodziņu; vēlreiz – jautājuma zīme (sk. Iestatīšana); vēlreiz – nekas |
| Vidējā poga | Atver ap atvērtu skaitli, kā to dara kreisā poga uz tā |

| Taustiņš | Ko tas dara |
|---|---|
| Bultiņas, `Home`, `End`, `PgUp`, `PgDn` | Pārvieto kursoru |
| `Space`, `Enter` | Atver lauciņu vai ap atvērtu skaitli |
| `F`, `Ins` | Karodziņš, jautājuma zīme, nekas |
| `F2` | Jauna spēle |
| `F4` | Labākie laiki |
| `F5` | Iestatīšana |
| `Esc` | Aizver logu |

Pulkstenis sāk iet ar pirmo lauciņu un stāv, kamēr esat citā logā.

## Labākie laiki

Katram laukam tiek glabāti desmit labākie laiki. Laiks, kas ir pietiekami labs sarakstam, prasa jūsu vārdu.

## Iestatīšana

| Izvēle | Ko tas dara |
|---|---|
| Lauks | Iesācējs (9 × 9, 10 mīnas), Vidējs (16 × 16, 40 mīnas), Eksperts (30 × 16, 99 mīnas) vai Cits |
| Platums, Augstums, Mīnas | Cits lauks: platumā no 5 līdz 30, augstumā no 5 līdz 16, vismaz viena mīna un viens brīvs lauciņš |
| Jautājuma zīmes | Otrais labais klikšķis uz karodziņa izliek jautājuma zīmi; ja izslēgts, tas noņem karodziņu |

OK sāk jaunu spēli. Tie tiek glabāti `navigator.ini` sadaļā `[plugin_mines]`.
