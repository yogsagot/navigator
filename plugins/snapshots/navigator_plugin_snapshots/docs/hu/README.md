# Pillanatképek

A pillanatképek bővítmény egy könyvtár vagy egy fájl korábbi változatait mutatja meg, azokból a pillanatképekből,
amelyeket a fájlrendszere már amúgy is őriz:

| Fajta | Honnan származik |
|---|---|
| snapper | A snapper által készített Btrfs-pillanatképek (openSUSE, Fedora és mások), dátumukkal és leírásukkal |
| Timeshift | A Timeshift pillanatképei, Btrfs módban és rsync módban (másik lemezen is) |
| ZFS | Egy ZFS-adathalmaz pillanatképei |
| `.snapshot` | A pillanatképek, amelyeket egy NetApp vagy más fájlkiszolgáló NFS-en vagy SMB-n kínál |

Semmi sem változik: a bővítmény a pillanatképeket csak olvassa, és valaminek a visszaszerzése közönséges másolás.

## Korábbi változatok

A `Lemez > Bővítmények > Korábbi változatok...` felsorolja azokat a pillanatképeket, amelyek tartalmazzák az aktív
panel könyvtárát, a legújabbal kezdve, dátummal, fajtával, névvel és leírással. A könyvtár létrejötte előtt készült
pillanatkép mellett *(akkor nem létezett)* áll. Válasszon egyet: az aktív panel a könyvtárba lép úgy, ahogy abban a
pillanatképben volt, a másik panel pedig úgy, ahogy most van. Egy fájl visszaállításához másolja át a másik oldalra
az `F5` billentyűvel.

Ha a panel már egy pillanatképen belül van, a lista a *Jelenlegi változat* sorral kezdődik, amely visszaviszi a
könyvtárba úgy, ahogy most van.

## Összehasonlítás pillanatképpel

A `Lemez > Bővítmények > Összehasonlítás pillanatképpel...` ugyanígy kér egy pillanatképet, egymás mellé teszi a
paneleket, és megnyitja a *Szinkronizálás* ablakot: minden fájlt, amely eltér a pillanatkép és a jelen között, mindkét
fában lefelé. Az ablak `F5` billentyűje a kiválasztott oldalt átmásolja a másikra, mint a
`Könyvtárak összehasonlítása` esetében.

## Egy fájl változatai

A fájl jobb gombos menüjében (a *Bővítmények* alatt) *A fájl változatai* felsorolja a fájl másolatát minden olyan
pillanatképben, amelyben van, a legújabbal kezdve. A méretük és a dátumuk mutatja, melyek térnek el. Az `F3`
megjelenít egyet, az `F5` visszamásolja, a `..` pedig visszatér a könyvtárba.

## Ha semmi sem található

- A könyvtár pillanatképek nélküli fájlrendszeren van (ext4, XFS LVM-pillanatképek nélkül): nincs mit mutatni.
- A pillanatképek a root tulajdonában vannak. openSUSE-n a `/.snapshots` könyvtárat csak a root olvashatja, és a
  bővítmény ezt meg is mondja ahelyett, hogy semmit sem találna. A megtekintésükhöz futtassa a Navigatort rootként,
  vagy engedje meg a felhasználójának, hogy olvassa a pillanatképeket.
- A bővítmény a ZFS-pillanatképeket név szerint sorolja fel, beléjük nézés nélkül, így a könyvtár létrejötte előtt készült
  pillanatképről csak akkor derül ki, amikor megnyitja.
