# rclone

rclone papildinys skydelyje atveria bet kurią nuotolinę saugyklą, kurią pažįsta `rclone`: Google Drive, OneDrive,
Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV serverį ir dar maždaug septyniasdešimt kitų. Jas galima naršyti,
failus peržiūrėti ir redaguoti, o failus kopijuoti į ten ir iš ten su `F5`. Reikia komandos `rclone`; be jos punktas
yra pilkas.

## Nuotolinės saugyklos atvėrimas

`Įrankiai > Ryšys > rclone nuotolinis...` (arba *rclone nuotolinis* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`)
atveria ryšių tvarkytuvę, tokią pat kaip kitų protokolų (Pagalbos puslapis *Ryšiai*). Po jūsų išsaugotais ryšiais ji
išvardija visas nuotolines saugyklas, kurias nustatė `rclone config`, su jų rūšimi; pasirinkite vieną ir spauskite
*Jungtis*. `Ctrl+R` perskaito sąrašą iš naujo.

- *Nuotolinis* yra nuotolinės saugyklos vardas, tiksliai toks, kokį jai davė `rclone config`.
- *Katalogas* yra vieta, kur skydelis pradeda; tuščias reiškia nuotolinės saugyklos šaknį.
- *Konfigūruoti...* paleidžia `rclone config` lange, kad nuotolines saugyklas galėtumėte nustatyti, pakeisti arba
  pašalinti.

Šifruotai laikoma rclone konfigūracija slaptažodžio paklausia vieną kartą, ir jį galima laikyti darbalaukio
raktinėje.

Iš komandų eilutės: `nav rclone://REMOTE/dir`.

## Kas veikia

Sąrašo gavimas, peržiūra, redagavimas, kopijavimas į ten ir iš ten, katalogų kūrimas, pervadinimas ir šalinimas
veikia kaip diske, kiek leidžia paslauga: nuotolinėje saugykloje, kuri negali pervadinti katalogo, katalogas
nukopijuojamas, o originalas pašalinamas.
