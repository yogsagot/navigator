# HTTP mape

Dodatak HTTP mape otvara na ploči popis mape web-poslužitelja: stranice koje Apache, nginx, lighttpd, Caddy ili `python -m http.server` naprave od mape, poput zrcala neke distribucije, preuzimanja s poslužitelja za izgradnju ili kolegine dijeljene mape. Njihove se datoteke navode kao datoteke mape. `F3` prikazuje jednu, `F5` kopira datoteke van na drugu ploču, a `Enter` ulazi u mapu.

## Otvaranje

- `Alati > Veza > HTTP mapa...` ili *HTTP mapa...* pod *Veza* u popisu `Alt+F1`/`Alt+F2`: upišite adresu, primjerice
  `https://mirror.example.org/pub/`.
- Na naredbenom retku pri pokretanju: `nav https://mirror.example.org/pub/`.

`Alt+H` (*Prekini vezu*) zatvara je, kao i svaku vezu.

## Što se prikazuje

Imena dolaze iz poveznica na stranici: svaka poveznica na nešto u toj mapi jest stavka, a ona koja završava s `/` jest mapa. Poveznice drugamo, poveznice stranice za razvrstavanje i njezina nadređena mapa izostavljaju se. Vrijeme i veličina su ono što stranica prikazuje. Mnogi poslužitelji zaokružuju veličinu (`12K`), pa veličine na ploči mogu biti približne; veličina koja se koristi pri pregledu ili kopiranju točna je veličina s poslužitelja.

`F3` čita veliku datoteku dio po dio kad poslužitelj to dopušta, pa se velika datoteka otvara odmah. Inače se datoteka najprije dohvaća cijela. Ništa se ne može zapisati: kopiranje na ploču, brisanje, preimenovanje i stvaranje mapa zasivljeni su.

## Lozinke

Poslužitelj koji traži lozinku treba korisničko ime u adresi: `https://ann@files.example.org/private/`. Navigator tada traži lozinku, a *Spremi u privjesak ključeva* čuva je u privjesku ključeva radne površine. Šalje se samo tom poslužitelju i ne prosljeđuje se onamo kamo poslužitelj preusmjeri.

Za sve što traži lozinku radije koristite adrese `https://`: preko `http://` lozinka putuje nešifrirana.
