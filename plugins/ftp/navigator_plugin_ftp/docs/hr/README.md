# FTP

Dodatak FTP otvara na ploči datoteke FTP ili FTPS poslužitelja: pregledavajte ih, prikazujte i uređujte datoteke te ih kopirajte unutra i van tipkom `F5`. Ne treba ništa instalirati: FTP je dio Pythona.

## Otvaranje poslužitelja

`Alati > Veza > FTP...` (ili *FTP* pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara upravitelj veza poput onoga za ostale protokole (stranica *Veze* u Pomoći), s jednim retkom više:

- *Šifriraj s TLS-om (FTPS)*: kad je označeno, sesija i podaci idu preko TLS-a (`ftps://`); kad nije, običan FTP
  (`ftp://`). Nova veza počinje neoznačena.

Prazan *Korisnik* prijavljuje se kao anonimni korisnik. Lozinka se traži kad je poslužitelj želi, a može se čuvati u privjesku ključeva radne površine.

S naredbenog retka: `nav ftp://user@host/dir` ili `nav ftps://host/`.

## Što radi

Ispis sadržaja, pregled, uređivanje, kopiranje unutra i van, stvaranje mapa, preimenovanje, brisanje i mijenjanje dozvola rade kao na disku. Poslužitelj koji svoje datoteke navodi naredbom `MLSD` daje njihova točna vremena; `LIST` starijeg poslužitelja čita se najbolje što se može. Veza koju poslužitelj prekine ponovno se uspostavlja.
