# Billentyűk és színek

## Billentyűkiosztás

A *Beállítások > Konfiguráció > Billentyűkiosztás* azt módosítja, melyik billentyű mit tesz. A billentyűk
szakaszokban vannak felsorolva, mindegyik egy-egy helyhez, ahol működnek: mindenhol, a fájlkezelőben, a
szerkesztőben, a megjelenítőben, a párbeszédablakokban és így tovább.

![A Billentyűkiosztás párbeszédablak: bal oldalon a szakaszok, egyikük parancsai a billentyűikkel, jobb oldalon a gombok](shots/key-bindings.svg)

Válasszon ki egy parancsot, és nyomja meg a hozzá kívánt billentyűt.

A *Mentés* fájlba írja a teljes készletet, a *Betöltés* beolvas egyet. A Navigator négy készlettel érkezik: a saját
alapértelmezettjével, valamint a WordStar, a DOS Navigator 1.51 és az Emacs mintájára készültekkel.

A kiosztást a konfigurációs könyvtár `keybindings.ini` fájlja tárolja. A kurzort a listákban és a szövegben mozgató
billentyűk rögzítettek.

## Színek

A *Beállítások > Színek* a használt téma színeit módosítja.

![A Színek párbeszédablak: a kiválasztott Fájlpanel csoport, az elemei, az előtér- és háttérszínek, az attribútumok és egy szövegminta](shots/colors.svg)

- A *Csoport* és az *Elem* választja ki, mit színezzen.
- Az *Előtér* és a *Háttér* a tizenhat szín közül választ; a mellettük lévő sorok bármilyen színt elfogadnak,
  névként vagy `#rrggbb` alakban.
- Az öt négyzet a félkövér, halvány, dőlt, aláhúzott és fordított megjelenést állítja. A `?`-et mutató négyzet az
  attribútumot úgy hagyja, ahogy az elem örökli.

A képernyő a változtatásokkal együtt frissül. Az *OK* megtartja a változtatásokat ehhez a témához; a *Mégse* mindent
visszaállít.

A *Paletta tárolása* saját témaként menti a színeket, amelyet aztán a `--theme` és a *Paletta betöltése* megtalál.
A *Paletta betöltése* egy másik téma színeit veszi át.

Másik téma használatához indítsa a Navigatort a `--theme NAME` kapcsolóval; a `--list-themes` felsorolja őket.
