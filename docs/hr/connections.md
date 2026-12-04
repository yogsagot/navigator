# Veze

Kako se ploča postavlja na poslužitelj i kako se čuvaju veze koje koristite. Što je svaka vrsta mjesta i koje
druge načine ima da se do njega dođe, nalazi se u [Mjesta osim diska](drives.md).

## Upravitelj veza

Svaka stavka izbornika *Alati > Veza*, poput *SSH (SFTP)* (`Alt+F11`), otvara lijevo spremljene veze za taj
protokol, a desno retke jedne veze.

![Okvir SSH veze: tri spremljene veze lijevo, naziv, host, korisnik, port i mapa prve desno](shots/link-manager.svg)

- Okvir se otvara s praznim recima. Ispunite ih i pritisnite *Poveži* za vezu koja se ne sprema.
- Izaberite vezu pod *Spremljeno* da je stavite u retke. Dvostruki klik povezuje na nju.
- *Novo* stvara spremljenu vezu pod nazivom koji možete prepisati. *Spremi* sprema što ste promijenili;
  promijenjena veza označena je znakom `*`, a pri napuštanju se pita želite li spremiti. *Izbriši* uklanja vezu.
- *Poveži* šalje aktivnu ploču tamo. Iz *Alati > Udaljena ljuska* umjesto toga otvara ljusku u prozoru.

Reci su oni [veze](#veza). Svaki pamti što je prije sadržavao; `Down` u retku otvara njegovu povijest.

SSH upravitelj ima još tri:

- *ssh mogućnosti* prosljeđuju se programu `ssh` kada se otvara udaljena ljuska.
- *Prosljeđivanja* određuju [prosljeđivanja portova](#prosljeđivanja-portova) veze.
- *Kopiraj ključ* stavlja jedan od vaših javnih ključeva na poslužitelj, tako da kasnije veze ne trebaju lozinku.

*Konfiguriraj* u rclone upravitelju pokreće `rclone config` za postavljanje udaljenih lokacija.

## Veza

![Ispunjen okvir SSH veze: host, korisnik, port, mapa i naziv te Zadrži na popisu veza](shots/connect.svg)

| Redak | Što je |
|---|---|
| *Host* | Naziv ili adresa poslužitelja. Za SSH radi naziv `Host` iz `~/.ssh/config`, a ono što datoteka kaže popunjava korisnika i port koji su ostavljeni prazni |
| *Korisnik* | Korisnik pod kojim se povezuje |
| *Port* | Port, kada nije uobičajeni za protokol |
| *Mapa* | Gdje ploča počinje na poslužitelju |
| *Naziv* | Naziv pod kojim se veza sprema |

Reci se malo razlikuju među protokolima: FTP veza ima *Šifriraj s TLS-om*, što je čini FTPS-om, a GVfs/KIO mjesto
ima samo *Naziv* i *URI*.

*Zadrži na popisu veza* sprema vezu pod njezinim nazivom, za ponovno povezivanje jednim korakom.

## Lozinke i zaporke

Lozinka poslužitelja ili zaporka privatnog ključa traži se kada je vezi treba. *Spremi u privjesak ključeva*
pamti je u privjesku ključeva radne površine, pa se više ne traži. Prikazuje se samo gdje postoji privjesak u
koji se može spremiti.

## Nepoznati ključ hosta

Pri prvom povezivanju na SSH poslužitelj, njegov ključ hosta nije u `~/.ssh/known_hosts` i pita se želite li
nastaviti, kao što to pita `ssh`.

![Pitanje Nepoznati SSH host: host, vrsta i otisak njegova ključa te gumbi Prihvati, Spremi i Odustani](shots/host-key.svg)

- *Prihvati* vjeruje ključu samo za ovu vezu.
- *Spremi* ga također zapisuje u `~/.ssh/known_hosts`, pa se više ne pita.
- *Odustani* ne povezuje.

Prije prihvaćanja usporedite prikazani otisak s onim koji ste dobili od administratora poslužitelja.

## Prosljeđivanja portova

*Prosljeđivanja* u SSH upravitelju navode prosljeđivanja portova veze. *Dodaj*, *Uredi* i *Izbriši* mijenjaju
popis, koji se čuva s vezom kada je spremite.

![Okvir Prosljeđivanja portova: dva lokalna prosljeđivanja, jedno udaljeno i jedno dinamičko SOCKS, s gumbima Dodaj, Uredi i Izbriši](shots/port-forwards.svg)

| Vrsta | Što radi |
|---|---|
| *Lokalno (-L)* | Port na ovom računalu vodi do odredišta, koje se dosiže s poslužitelja |
| *Udaljeno (-R)* | Port na poslužitelju vodi do odredišta, koje se dosiže s ovog računala |
| *Dinamičko, SOCKS (-D)* | Port na ovom računalu je SOCKS proxy preko poslužitelja |

*Adresa slušanja* i *Port slušanja* su kraj koji čeka veze, a *Odredišni host* i *Odredišni port* kamo se šalju.
Dinamičko prosljeđivanje nema odredišta.

## Spremljene veze

*Alati > Spremljene veze* navodi spremljene veze svih protokola u jednom okviru. *Poveži* otvara onu pod
pokazivačem, *Uredi* je mijenja, *Dodaj* stvara novu, a *Izbriši* je uklanja. Promjene se čuvaju kada izađete s
*OK*.

![Okvir Spremljene veze: pet veza preko SFTP-a, FTP-a, SMB-a i S3-a, svaka sa svojim nazivom, protokolom i poslužiteljem](shots/saved-links.svg)

*Alati > Prekini vezu*, `Alt+H`, zatvara vezu; ploča koja ju je prikazivala vraća se na disk.
