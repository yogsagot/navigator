# SMB (Windows dijeljenje)

Dodatak SMB otvara na ploči datoteke Windows ili Samba dijeljenja: pregledavajte ih, prikazujte i uređujte datoteke te ih kopirajte unutra i van tipkom `F5`. Treba mu Python paket `smbprotocol`, koji se instalira zajedno s dodatkom.

## Otvaranje dijeljenja

`Alati > Veza > SMB (Windows dijeljenje)...` (ili *SMB* pod *Veza* u popisu `Alt+F1`/`Alt+F2`) otvara upravitelj veza poput onoga za ostale protokole (stranica *Veze* u Pomoći). Prvo ime u retku *Dijeljenje/mapa* je dijeljenje, a ono što slijedi mapa je unutar njega: `public/docs`. Ako redak ostane prazan, ploča ispisuje dijeljenja poslužitelja.

Lozinka se traži kad je poslužitelj želi, a može se čuvati u privjesku ključeva radne površine. Ako je *Korisnik* prazan, Navigator se spaja kao gost ili s Kerberos ulaznicom koju već imate.

S naredbenog retka: `nav smb://user@server/share/dir`.

## Što radi

Ispis sadržaja, pregled, uređivanje, kopiranje unutra i van, stvaranje mapa, preimenovanje i brisanje rade kao na disku. Windows dozvole se ne prikazuju niti mijenjaju.
