# Oznake

Vtičnik za oznake vam omogoča, da datotekam in mapam dodelite oznake z lastnimi besedami (»delo«, »računi«,
»za branje«) in jih nato po oznaki znova najdete. To so iste oznake, kot jih uporablja KDE-jev Dolphin: shranjene so
ob vsaki datoteki v njenem razširjenem atributu `user.xdg.tags`, zato je oznaka, dodeljena v Navigatorju, vidna
v Dolphinu in obratno, z datoteko pa potujejo, ko jo kopirate ali premaknete na disk iste vrste.

## Prikaz oznak

- Za imenom datoteke z oznakami je na ploščah `•`.
- Okno *Nastavitev stolpcev* (`Alt+K`) ima za podroben pogled stolpec *Oznake*, sprva izklopljen, ki našteje oznake
  vsake datoteke.
- `Alt+B` (vrstni red razvrščanja) ima *po oznakah*: najprej datoteke z oznakami, združene po svojih oznakah,
  datoteke brez oznak na koncu.

## Označevanje

Izberite datoteke (ali postavite kazalec na eno) in izberite `Orodja > Vtičniki > Označevanje > Označi...` ali
*Oznake...* v kontekstnem meniju plošče (pod *Vtičniki*). Okno prikaže oznake, ki so skupne vsem datotekam, ločene
z vejicami. Spremenite jih in pritisnite `Enter`:

- oznaka, ki jo dodate, se doda vsaki izbrani datoteki;
- oznaka, ki jo odstranite, se odstrani z vsake izbrane datoteke;
- druge oznake posamezne datoteke ostanejo nedotaknjene.

Če vrstico izpraznite, se skupne oznake odstranijo. Oznaka ne sme vsebovati vejice.

Oznake se zapisujejo tako kot atributi datotek (`Alt+E`), zato jih vtičnik, ki varuje vaše datoteke, lahko zavrne,
kjer nimate dovoljenja, pa se ponudi *Kot root*. `Datoteka > Razveljavi` (`Ctrl+Z`) vrne oznake, kakršne so bile.

## Iskanje po oznaki

`Orodja > Vtičniki > Označevanje > Išči po oznaki...` vpraša za oznako in našteje vse datoteke in mape pod mapo
plošče, ki jo imajo, ne glede na velike in male črke (`Red` najde `red`). Seznam je seznam najdenih datotek:
z datotekami delajte kot na kateri koli plošči, `..` pa vas vrne nazaj.

## Kje oznake delujejo

Samo pri datotekah na disku tega računalnika in samo tam, kjer datotečni sistem hrani razširjene atribute. Običajni
datotečni sistemi v Linuxu jih hranijo (ext4, Btrfs, XFS in tmpfs na novejših jedrih); pogoni FAT in exFAT jih ne,
prav tako ne nekatere omrežne skupne rabe. Datoteka tam preprosto nima oznak. Tudi arhivi in oddaljene plošče jih
nimajo.
