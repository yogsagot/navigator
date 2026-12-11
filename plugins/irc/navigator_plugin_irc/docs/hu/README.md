# IRC-kliens

![Egy IRC-hálózat ablaka: lap az állapotának, minden csatornának és minden privát beszélgetésnek, egy csatorna sorai a tagjaival mellettük, és a beírósor](shots/irc-channel.svg)

Az IRC-kliens úgy beszél az IRC-n, ahogy az mIRC: minden hálózatnak saját ablaka van, benne egy lap a hálózat
állapotának, és egy-egy minden csatornának és minden privát beszélgetésnek (*query*). Egy csatorna tagjai a sorai
mellett látszanak, és amit az alsó sorba beír, az a látható lapon hangzik el, vagy végrehajtódik, ha `/command`.
Az *Eszközök > Bővítmények > IRC-kliens* menüben:

| Menüpont | Mit csinál |
|---|---|
| *Csatlakozás...* | Egy tárolt hálózat vagy egy beírt kiszolgáló (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) a felveendő becenévvel |
| *Hálózatok...* | A tárolt hálózatok: kiszolgálóik, beceneveik, jelszavaik és a csatornák, amelyekbe belépnek |
| *Átvitelek* | A DCC-n fogadott és küldött fájlok: hol tart mindegyik, vagy hogyan végződött |

A már megnyitott hálózat előtérbe kerül, nem nyílik meg újra. A port nélkül beírt kiszolgálót TLS-sel, a 6697-es
porton éri el; a port előtti `+` TLS-t kér azon a porton, a 6697 és a 7000 pedig mindig TLS-es.

## Az IRC-ablak

A lapok a felső sorban vannak: elöl a hálózat állapota, utána a csatornák és a privát beszélgetések, megnyitásuk
sorrendjében. Az új tartalmú lap meg van jelölve; az a csatorna, amelyben a kliens már nincs bent, zárójelben
látszik. A lapok alatti sor a csatorna témája, az állapotlapon pedig a kiszolgáló és a késése.

| Billentyű | Mit csinál |
|---|---|
| `Enter` | Elmondja a beírtat, vagy végrehajtja a `/command`-ot |
| `Up`, `Down` | Amit korábban ezen a lapon beírt |
| `Tab` | Kiegészíti a kurzor előtti szót: becenévre (elöl azok, akik utoljára szóltak; a sor elején utána `: `), `#channel`-re vagy `/command`-ra. Újabb `Tab` a következőt kínálja |
| `PgUp`, `PgDn` | A sorok görgetése; felgörgetve a jobb alsó sarokban számolja, ami közben érkezik |
| `Ctrl+End` | Vissza a legújabb sorhoz |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A következő lap, az előző |
| `Alt+1`...`Alt+9` | Az adott számú lap |
| `Ctrl+W` | Bezárja a lapot: a csatornát elhagyja, a privát beszélgetést elfelejti; az állapotlapon az ablakot zárja be |

Minden lap megőrzi, amit félig beírtak benne. Az ablak *IRC* menüjében van *Belépés...*, *Beszélgetés indítása...*,
*Becenév...*, *Távol*, *Csatornalista*, a lapok, a lista kurzora alatti becenévre a *Privát beszélgetés* és a *Whois
becenév*, továbbá *Újracsatlakozás*, *Bontás* és *Bezárás*; a listában egy becenéven az `Enter` privát beszélgetést
nyit vele. Csatlakozott ablak bezárása előbb rákérdez, aztán a kilépési üzenettel elhagyja a hálózatot.

A nem `/` jellel kezdődő sor a lapnak szól. Az alábbi parancsok a kliens sajátjai; minden mást úgy küld el a
kiszolgálónak, ahogy beírták (`/knock #channel` az `KNOCK #channel`), a `//text` pedig kimondja a szöveget, perjellel
együtt.

| Parancs | Mit csinál |
|---|---|
| `/join #channel [key]` | Belépés egy csatornába (a `#` elhagyható); vesszővel több is |
| `/part [#channel] [reason]` | A csatorna elhagyása |
| `/msg nick text`, `/query nick [text]` | Privát üzenet; a `/query` megnyitja a lapját |
| `/me text` | Cselekvés: *\* me integet* |
| `/notice target text`, `/ctcp nick command` | Értesítés, CTCP-lekérdezés (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | A becenév módosítása |
| `/topic [text]` | A csatorna témájának megjelenítése vagy beállítása |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kirúgás, kitiltás (a becenévből `nick!*@*` lesz), mindkettő |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` és `+` adása vagy elvétele |
| `/mode [target] modes`, `/invite nick [#channel]` | Módok; meghívás |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Ki valaki; ki van egy csatornában; a kiszolgáló csatornái |
| `/away [text]`, `/back` | Távol egy üzenettel, és vissza |
| `/dcc send nick [file]`, `/dcc chat nick` | Fájl küldése, csevegés felajánlása (lásd lent: *DCC*) |
| `/clear`, `/close` | A lap kiürítése (itt, nem a naplójában); bezárása |
| `/quit [reason]` | A hálózat elhagyása; az ablak marad |
| `/raw line` | Egy sor küldése a kiszolgálónak, ahogy van |

A mások által küldött félkövért és színeket úgy mutatja, ahogy az mIRC (az *mIRC-színek mutatása* beállítás
kikapcsolja őket). Küldésükhöz írja be: `%B` félkövér, `%C` és egy színszám a színhez (`%C4red`), `%I` dőlt, `%U`
aláhúzott, `%R` fordított, `%O` mindet lezárja, `%%` pedig százalékjel: a `Ctrl+B` és a `Ctrl+K` a Navigator saját
billentyűi.

Az a sor, amely megnevezi a becenevet vagy valamelyik *Kiemelt szavak* egyikét, kiemelés: ennek megfelelően festi
meg, a lapját megjelöli, a terminál csenget, és amíg a terminál nincs előtérben, asztali értesítés szól róla. A privát
üzenet is kiemelésnek számít.

## Hálózatok

A *Hálózatok...* a tárolt hálózatokat sorolja fel, amelyek a bővítmény adatkönyvtárában, a `networks.toml` fájlban
vannak (`~/.local/share/navigator/plugin-data/irc/`). A *Hozzáadás...* és a *Szerk...* egy hálózatot nyit meg:

- *Kiszolgálók*: sorra kipróbálva, vesszővel elválasztva, úgy írva, ahogy a *Csatlakozás...* fogadja őket.
- *Becenév* és *Tartalék becenevek*: a felvett becenév, és azok, amelyeket akkor próbál, ha foglalt (aztán a becenév
  `_` jellel kiegészítve). Üresen hagyva a becenév a *Becenév* beállításé.
- *Felhasználónév*, *Valódi név*: amit a `WHOIS` mutat.
- *SASL*: bejelentkezés a hálózat szolgáltatásaiba, mielőtt bárhová belépne -- *PLAIN* a *Fiók* nevével (különben a
  becenévvel) és jelszavával, vagy *EXTERNAL* a kliens *Tanúsítvány* fájljával (egy PEM-fájl a kulcsával, amelyet a
  TLS is bemutat).
- A *Kiszolgáló*-, *SASL* és *NickServ* jelszó: az asztal kulcstartójában tárolódik, sosem a fájlban. Kulcstartó
  nélkül semmi sem tárolódik, a SASL és a NickServ jelszót pedig a hálózathoz csatlakozáskor kéri.
- *Automatikus belépés*: a csatlakozás után belépett csatornák, vesszővel elválasztva; kulcsos csatornához
  `#channel key`.
- *Parancsok*: csatlakozás után, a belépések előtt beírva: `/mode me +x; /msg HostServ ON`, `;` jellel elválasztva.
- *Azonosítás a NickServnél*: csatlakozás után `IDENTIFY` megy a NickServnek, SASL nélküli hálózathoz.
- *Csatlakozás induláskor*: a Navigator indulásakor csatlakozik (ha a *Csatlakozás induláskor* beállítás be van
  kapcsolva).

A megszakadt kapcsolatot újra felépíti, minden alkalommal hosszabb várakozás után, és újra belép a korábbi
csatornákba. A két percig hallgató kiszolgálót megkérdezi, ott van-e még; ha további két percig hallgat, elhagyja, és
újra csatlakozik. Amit küld, a kiszolgáló ütemében megy ki, így egy hosszú beillesztést nem tekintenek floodnak.

A *Beállítások > Asztal mentése* megőrzi minden hálózat ablakát és lapjait: az asztal betöltése újra csatlakozik, és
újra belép a csatornákba.

## Naplók

Minden lap sorai a bővítmény adatkönyvtárában a `logs/NETWORK/TAB/YYYY-MM-DD.log` fájlba íródnak, egyszerű szövegként,
soronként -- `12:00:05 <ada> morning all` --, amit az `F3` megmutat. Ha egy lap újra megnyílik, utolsó sorait
visszaolvassa a naplóiból, egy *Sorok a naplóból* sor fölé. A *Napló minden lapról* kikapcsolja a naplókat.

## DCC

A DCC fájlokat és csevegést visz át közvetlenül két kliens között, a kiszolgáló nélkül.

- A felajánlott fájlról rákérdez, nevével és méretével. Elfogadva a *Letöltési könyvtár* könyvtárba kerül --
  különben az asztal letöltési könyvtárába, különben a bővítmény adatkönyvtárának `downloads` könyvtárába --, saját
  néven, ha már van ott ilyen; ha ott egy ilyen nevű rövidebb fájl van, a maradékát kéri.
- A `/dcc send nick file`, vagy egy fájlon a panel jobbgombos menüjének *Küldés IRC DCC-vel...* pontja felajánl egy
  fájlt; a `/dcc send nick` magában megkérdezi, melyiket, elsőként a panel kurzora alatti fájlt kínálva.
- A `/dcc chat nick`, vagy egy felajánlott és elfogadott csevegés `=nick` nevű lapot nyit, ahol a beírt szöveg
  egyenesen a másik félhez megy.
- Az *Átvitelek* minden átvitelt felsorol: fogadott (`<-`) vagy küldött (`->`), mennyi van meg belőle, milyen gyors,
  vagy hogyan végződött. A `Del` a kurzor alattit megszakítja.

Router mögött a másik kliensnek kell elérnie ezt: állítsa be a *DCC portok* értékét (`5000-5010`), és továbbítsa
őket erre a számítógépre, a *DCC cím* értékét pedig arra a címre, amelyet a külvilág lát.

## Beállítások

A *Beállítások > Beállítások > IRC-kliens* lapon van az alapértelmezett *Becenév* és *Valódi név*, a *Kilépési
üzenet*, a *Kiemelt szavak* (vesszővel elválasztva), hogy miként látszik minden sor ideje (*Idő formátuma*, mint
`%H:%M`; üresen semmi), hány sort őriz meg minden lap, és a kapcsolók: *mIRC-színek mutatása*, *Hangjelzés
kiemeléskor*, *Értesítés kiemeléskor*, *Napló minden lapról* és *Csatlakozás induláskor*; valamint a DCC *Letöltési
könyvtár*, *DCC portok* és *DCC cím* beállítása.
