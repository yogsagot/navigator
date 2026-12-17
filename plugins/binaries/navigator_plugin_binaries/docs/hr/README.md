# Binarne datoteke

Dodatak binaries pokazuje što je izvršna datoteka ili biblioteka. `F3` na njoj otvara je kao stablo, onako kako `F3`
prikazuje podatke JSON datoteke: granu otvorite tipkom `Enter` ili `Right`, tražite tipkom `F7`, vrijednost kopirajte
s `Ctrl+Shift+C`. `Shift+F3` prelazi na bajtove datoteke, a `Alt+F3` odmah prikazuje bajtove.

Datoteka se prepoznaje po prvim bajtovima, a ne po imenu, pa se otvara i program bez nastavka:

| Vrsta | Odakle dolazi |
|---|---|
| ELF | Linux, BSD-ovi i većina drugih Unix sustava: programi, biblioteke `.so`, objekti `.o`, moduli jezgre |
| PE | Windows i EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS i iOS, uključujući univerzalne datoteke s nekoliko arhitektura |

## Što stablo sadrži

- **Datoteka**: putanja, veličina i vrsta.
- **Zaglavlje**: 32 ili 64 bita, redoslijed bajtova, procesor, vrsta (program, biblioteka, objekt), ulazna točka. Za
  ELF i interpreter programa (dinamički povezivač).
- **Programska zaglavlja**, **Odjeljci** (ELF, PE), **Naredbe učitavanja** i **Segmenti** (Mach-O): gdje se svaki dio
  nalazi u datoteci i u memoriji.
- **Dinamički** (ELF): biblioteke koje su joj potrebne, njezin vlastiti soname i njezine putanje izvođenja.
- **Potrebne biblioteke**: svaka biblioteka koju učitava i gdje bi se pronašla na ovom računalu, ili *nije pronađeno*.
  Za ELF to je ono što bi učinio dinamički povezivač: putanje izvođenja, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` i
  zadane mape, uzimajući samo biblioteku istog procesora i iste veličine. **Sve učitane biblioteke** slijedi i potrebe
  samih biblioteka, kao što to čini `ldd`, bez pokretanja ičega. Za datoteku sustava Windows traži se samo u njezinoj
  vlastitoj mapi.
- **Simboli**, **Dinamički simboli** (ELF, Mach-O), **Uvozi** i **Izvozi** (PE): svako ime, njegova vrsta i adresa,
  ili *nedefinirano* kad ga pruža druga biblioteka.
- **Nizovi**: slijedovi čitljivog teksta u datoteci, onako kako ih pronalazi `strings`, svaki pod svojim pomakom.
- **Problemi**: ono što se nije moglo pročitati, kad je datoteka oštećena ili skraćena. Ono što se moglo pročitati
  ipak se prikazuje.

Velika datoteka čita se uz okvir *Čitanje datoteke*, koji `Esc` prekida. Na taj se način čitaju samo datoteke na
disku; na drugom pogonu `F3` prikazuje bajtove.

Izbornik desnog klika ploče (pod *Dodaci*) na izvršnoj datoteci ili biblioteci ima stavku *Podaci o binarnoj datoteci*, koja
otvara stablo čak i kad je `F3` postavljen da prikazuje bajtove.

## Postavke

`Mogućnosti > Postavke > Binarne datoteke`:

| Postavka | Što radi |
|---|---|
| *F3 otvara podatke o izvršnoj datoteci* | Kad je isključeno, `F3` prikazuje bajtove binarne datoteke kao i kod svake druge datoteke; izbornik desnog klika (pod *Dodaci*) i dalje otvara stablo |
| *Najkraći niz* | Najmanji broj uzastopnih znakova koji se računa kao niz (u početku 6) |
| *Maks. broj nizova* | Najveći broj nizova koje stablo sadrži (u početku 50000); 0 ne navodi nijedan i čita brže |
