# Széfek

A széfek bővítmény titkosított széfeket nyit meg egy panelen: Ön megadja a jelszót, és a panel megmutatja a benne lévő
fájlokat visszafejtve, hogy úgy dolgozhasson velük, mint bármely könyvtárral. A széf zárása ismét bezárja.

| Fajta | Mi a széf | Mi kell hozzá |
|---|---|---|
| gocryptfs | Egy könyvtár, amely `gocryptfs.conf` fájlt tartalmaz | `gocryptfs` és FUSE |
| CryFS | Egy könyvtár, amely `cryfs.config` fájlt tartalmaz | `cryfs` és FUSE |
| VeraCrypt | Egy kötetfájl, `.hc` (vagy a TrueCrypt `.tc` fájlja) | `veracrypt`, és csatolási jogosultság (sudo útján kéri) |

Az a fajta, amelynek programja nincs telepítve, megmondja, mit kell telepíteni.

## Megnyitás

- `Enter` egy széf `gocryptfs.conf` vagy `cryfs.config` fájlján, vagy egy VeraCrypt köteten.
- `Lemez > Bővítmények > Titkosított széfek > Széf megnyitása...`: a kurzor alatti széf, vagy a széf könyvtára, amelyben
  a panel van.
- *Széf megnyitása...* egy széf jobb gombos menüjében (a *Bővítmények* alatt).

A jelszót egy ablak kéri (újra, ha hibás volt), és bizalmasan kapja meg az eszköz: soha nem jelenik meg olyan
parancssorban, amelyet más felhasználók láthatnak. A széf a Navigator egy privát könyvtárában nyílik meg, és a panel
odaugrik. A nyitott széfek megjelennek az `Alt+F1`/`Alt+F2` listában.

## Zárás

A `Lemez > Bővítmények > Titkosított széfek > Széf zárása` bezárja azt a széfet, amelyben a panel van (vagy megkérdezi,
melyiket, ha több is nyitva van), a *Mind zárása* pedig mindegyiket. Minden benne lévő panel előbb visszalép abba a
könyvtárba, amelyben a széf van, hogy semmi ne tartsa nyitva; egy pillanatig még foglalt széf zárását újra megpróbálja.

Amikor a Navigator kilép, az általa megnyitott széfek bezárulnak. Egy nem rendesen véget ért munkamenet által nyitva
hagyott széfet a következő indításkor rendbe tesz.

## Beállítások

A `navigator.ini` fájlban, a `[plugin_vaults]` alatt:

| Beállítás | Mit csinál |
|---|---|
| `enter_opens_vault` | Az `Enter` egy széf konfigurációs fájlján vagy kötetén megnyitja a széfet (kezdetben be); kikapcsolva az `Enter` bármely fájlként nyitja meg |
| `lock_on_exit` | Bezárja a nyitott széfeket, amikor a Navigator kilép (kezdetben be) |
