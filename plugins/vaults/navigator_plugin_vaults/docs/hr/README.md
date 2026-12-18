# Trezori

Dodatak za trezore otvara šifrirane trezore u ploči: vi upišete lozinku, a ploča prikazuje datoteke unutra, dešifrirane,
da s njima radite kao s bilo kojom mapom. Zaključavanje trezora ponovno ga zatvara.

| Vrsta | Što je trezor | Potrebno |
|---|---|---|
| gocryptfs | Mapa koja sadrži `gocryptfs.conf` | `gocryptfs` i FUSE |
| CryFS | Mapa koja sadrži `cryfs.config` | `cryfs` i FUSE |
| VeraCrypt | Datoteka volumena, `.hc` (ili TrueCryptova `.tc`) | `veracrypt` i dopuštenje za montiranje (traži ga putem sudo) |

Vrsta čiji program nije instaliran kaže što treba instalirati.

## Otvaranje

- `Enter` na trezorovoj datoteci `gocryptfs.conf` ili `cryfs.config`, ili na VeraCrypt volumenu.
- `Disk > Dodaci > Šifrirani trezori > Otvori trezor...`: trezor pod pokazivačem ili mapa trezora u kojoj je ploča.
- *Otvori trezor...* u izborniku desnog klika na trezoru (pod *Dodaci*).

Lozinka se traži u okviru (ponovno, ako je bila pogrešna) i alatu se predaje privatno: nikad se ne pojavljuje u
naredbenom retku koji bi drugi korisnici mogli vidjeti. Trezor se otvara u Navigatorovoj privatnoj mapi, a ploča odlazi
onamo. Otvoreni trezori navedeni su u popisu `Alt+F1`/`Alt+F2`.

## Zaključavanje

`Disk > Dodaci > Šifrirani trezori > Zaključaj trezor` zaključava trezor u kojem je ploča (ili pita koji, kad ih je
otvoreno nekoliko), a *Zaključaj sve* zaključava svaki. Svaka ploča unutar njega najprije se vraća u mapu u kojoj je
trezor, tako da ga ništa ne drži otvorenim; trezor koji je na trenutak još zauzet pokušava se ponovno.

Kad Navigator završi, trezori koje je otvorio zaključavaju se. Trezor koji je ostavila otvorenim sesija koja nije
normalno završila pospremi se pri sljedećem pokretanju.

## Postavke

U `navigator.ini`, pod `[plugin_vaults]`:

| Postavka | Što radi |
|---|---|
| `enter_opens_vault` | `Enter` na trezorovoj konfiguracijskoj datoteci ili volumenu otvara trezor (u početku uključeno); kad je isključeno, `Enter` ga otvara kao bilo koju datoteku |
| `lock_on_exit` | Zaključava otvorene trezore kad Navigator završi (u početku uključeno) |
