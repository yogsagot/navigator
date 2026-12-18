# Sudoku

Aizpildiet režģi tā, lai katrā rindā, katrā kolonnā un katrā 3 × 3 blokā katrs cipars no 1 līdz 9 būtu tieši vienreiz.
Izvēlieties `≡ > Spēles > Sudoku`. Katra mīkla tiek izveidota no jauna, un tai ir tieši viens atrisinājums.

## Spēlēšana

| Taustiņš | Ko tas dara |
|---|---|
| Bultiņas | Pārvieto kursoru (pāri malai – apkārt uz otru pusi) |
| `1`–`9` | Ieraksta ciparu; tas pats cipars vēlreiz to notīra |
| `Del`, `Backspace`, `0` | Notīra rūtiņu |
| `Ins`, `P` | Ieslēdz vai izslēdz zīmuļa režīmu: tad cipari kļūst par piezīmēm |
| `Alt+1`–`Alt+9` | Piezīme jebkurā režīmā |
| `F3` | Padoms |
| `F6` | Pārbaudīt |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Atsaukt / Atkārtot |
| `F2` | Jauna mīkla |
| `F4` | Labākie laiki |
| `F5` | Iestatīšana |
| `Esc` | Aizver logu |

Klikšķis izvēlas rūtiņu. Mīklas dotie cipari ir treknrakstā, un tos nevar mainīt. Cipars, kas sadurās ar citu tādu
pašu savā rindā, kolonnā vai blokā, ir parādīts sarkanā krāsā, un ir iezīmēta katra rūtiņa, kurā ir kursora rūtiņas
cipars.

**Piezīmes** ir mazi cipari rūtiņā (redzami līdz trim; rinda zem režģa uzskaita visas kursora rūtiņas piezīmes).
Ierakstot ciparu, tas tiek izņemts no apkārtējo rūtiņu piezīmēm.

**Padoms** aizpilda vienu rūtiņu un pasaka, kāpēc: tas ir vienīgais cipars, kas tajā der, vai vienīgā vieta, kas
ciparam palikusi tā rindā, kolonnā vai blokā. **Pārbaudīt** iezīmē nepareizi ierakstītās rūtiņas līdz jūsu nākamajam
gājienam.

## Atgriešanās pie mīklas

Ja aizverat logu vai izejat no Navigator, kamēr mīkla nav pabeigta, tā atgriežas tieši tāda, kādu to atstājāt (ar
piezīmēm, laiku un visu pārējo), kad nākamreiz atverat Sudoku. `F2` tā vietā sāk jaunu.

## Labākie laiki

Katram līmenim tiek glabāti desmit labākie laiki. Mīkla, kas atrisināta ar padomu, sarakstā netiek ierakstīta.

## Iestatīšana

| Līmenis | Kas vajadzīgs tās atrisināšanai |
|---|---|
| Viegls | Tikai rūtiņas, kurās der viens vienīgs cipars; doti vismaz 36 cipari |
| Vidējs | Arī cipari, kam rindā, kolonnā vai blokā palikusi viena vieta |
| Grūts | Vairāk par to: pāri, ķēdes vai cipara izmēģināšana |

OK izveido jaunu mīklu. Tas tiek glabāts `navigator.ini` kā `difficulty` sadaļā `[plugin_sudoku]`.
