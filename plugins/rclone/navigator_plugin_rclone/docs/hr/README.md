# rclone

Dodatak rclone otvara na ploči bilo koje udaljeno spremište koje `rclone` poznaje: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV poslužitelj i još sedamdesetak drugih. Pregledavajte ih, prikazujte i uređujte datoteke te ih kopirajte unutra i van tipkom `F5`. Treba mu naredba `rclone`; bez nje je njegova stavka zasivljena.

## Otvaranje udaljenog spremišta

`Alati > Veza > rclone udaljeno...` (ili *rclone udaljeno* pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara upravitelj veza poput onoga za ostale protokole (stranica *Veze* u Pomoći). Ispod vaših spremljenih veza navodi svako udaljeno spremište koje je `rclone config` postavio, s njegovom vrstom; odaberite jedno i pritisnite *Poveži*. `Ctrl+R` ponovno čita popis.

- *Udaljeno* je ime udaljenog spremišta, točno onako kako ga je `rclone config` nazvao.
- *Mapa* je mjesto gdje ploča počinje; prazno je korijen udaljenog spremišta.
- *Konfiguriraj...* pokreće `rclone config` u prozoru, za postavljanje, mijenjanje ili uklanjanje udaljenih
  spremišta.

Šifrirana konfiguracija rclonea jednom traži svoju lozinku, a ona se može čuvati u privjesku ključeva radne površine.

S naredbenog retka: `nav rclone://REMOTE/dir`.

## Što radi

Ispis sadržaja, pregled, uređivanje, kopiranje unutra i van, stvaranje mapa, preimenovanje i brisanje rade kao na disku, koliko god usluga dopušta: na udaljenom spremištu koje ne može preimenovati mapu, mapa se kopira, a izvornik briše.
