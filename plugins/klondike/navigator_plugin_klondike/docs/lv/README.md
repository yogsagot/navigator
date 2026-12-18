# Klondaikas pasjanss

Pasjanss vienam spēlētājam. Izvēlieties `≡ > Spēles > Klondaikas pasjanss`.

## Noteikumi

Kava tiek izdalīta septiņās kolonnās, katras pēdējā kārts ir atklāta; pārējās kārtis ir rezerve augšā pa kreisi.
Visas 52 kārtis jāpārliek uz četrām bāzes kaudzēm augšā pa labi: katra sākas ar dūzi un aug vienā mastā līdz
karalim.

- Kolonnās kārti liek uz otras krāsas kārts, kas ir par vienu vērtību augstāka (sarkanu 7 uz melna 8). Šādi salikta
  virkne pārvietojas kopā.
- Tukšā kolonnā var likt tikai karali (ar visu, kas uz tā salikts).
- Kad kolonnas atklātās kārtis ir pārvietotas prom, zem tām esošā kārts atklājas.
- Rezerve izdala kārtis atklātajā kaudzē blakus tai pa vienai vai pa trim (skatīt Iestatīšana); spēlēt var tikai
  atklātās kaudzes augšējo kārti. Kad rezerve ir tukša, tā paņem atklāto kaudzi atpakaļ un dala no jauna.

## Spēlēšana

Ar peli: noklikšķiniet uz kārts, lai to paceltu kopā ar kārtīm, kas uz tās; noklikšķiniet uz kaudzes, lai tās tur
noliktu. Klikšķis uz rezerves izvelk kārti. Dubultklikšķis sūta kārti uz tās bāzes kaudzi.

| Taustiņš | Ko tas dara |
|---|---|
| `Left`, `Right` | Pārvieto kursoru no kaudzes uz kaudzi |
| `1`–`7` | Pāriet uz šo kolonnu |
| `Up`, `Down` | Kolonnā izvēlas kārti, ko pacelt (un kopā ar to tās, kas zem tās) |
| `Enter` | Paceļ vai noliek uz kursora kaudzes |
| `Esc` | Noliek atpakaļ paceltās kārtis (ja nekas nav pacelts: aizver logu) |
| `Space` | Izvelk kārti no rezerves |
| `F`, `Ins` | Sūta kursora kārti uz tās bāzes kaudzi |
| `Ctrl+Z`, `Alt+Backspace` | Atsaukt |
| `F3` | Pārlikt atlikušās: kad visas kārtis ir atklātas, viss atlikušais pats pāriet uz bāzes kaudzēm |
| `F2` | Jauna izdale |
| `F4` | Rezultāti |
| `F5` | Iestatīšana |

Paceltās kārtis ir parādītas dzeltenā krāsā. Kolonnas aizklātās kārtis ir saliktas vienā kārtī ar to skaitu uz tās.
Gājieni un laiks ir parādīti virs galda; pulkstenis sāk iet ar jūsu pirmo gājienu un stāv, kamēr esat citā logā.

## Rezultāti

Katram vilkšanas veidam: izspēlētās un uzvarētās izdales, ātrākā uzvara un uzvara ar vismazāk gājieniem. Izdale
skaitās izspēlēta, tiklīdz tajā esat izdarījis gājienu.

## Iestatīšana

*Ņemt*: *Pa vienai kārtij* vai *Pa trim kārtīm (grūtāk)*. OK izdala no jauna. Tas tiek glabāts `navigator.ini` kā
`draw` sadaļā `[plugin_klondike]`.
