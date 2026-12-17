# Binarne datoteke

Vtičnik binaries pokaže, kaj je izvršljiva datoteka ali knjižnica. `F3` na njej jo odpre kot drevo, tako kot `F3`
prikaže podatke datoteke JSON: vejo odprete z `Enter` ali `Right`, iščete z `F7`, vrednost kopirate s `Ctrl+Shift+C`.
`Shift+F3` preklopi na bajte datoteke, `Alt+F3` pa bajte prikaže že na začetku.

Datoteka se prepozna po prvih bajtih, ne po imenu, zato se odpre tudi program brez končnice:

| Vrsta | Od kod prihaja |
|---|---|
| ELF | Linux, sistemi BSD in večina drugih sistemov Unix: programi, knjižnice `.so`, objekti `.o`, moduli jedra |
| PE | Windows in EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS in iOS, vključno z univerzalnimi datotekami z več arhitekturami |

## Kaj vsebuje drevo

- **Datoteka**: pot, velikost in vrsta.
- **Glava**: 32 ali 64 bitov, vrstni red bajtov, procesor, tip (program, knjižnica, objekt), vstopna točka. Pri ELF
  še tolmač programa (dinamični povezovalnik).
- **Programske glave**, **Odseki** (ELF, PE), **Ukazi nalaganja** in **Segmenti** (Mach-O): kje je vsak del v
  datoteki in v pomnilniku.
- **Dinamično** (ELF): knjižnice, ki jih potrebuje, njen lastni soname in njene poti iskanja.
- **Potrebne knjižnice**: vsaka knjižnica, ki jo naloži, in kje bi bila najdena na tem računalniku, ali *ni najdeno*.
  Pri ELF je to tisto, kar bi naredil dinamični povezovalnik: poti iskanja, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` in
  privzete mape, pri čemer vzame le knjižnico za isti procesor in iste velikosti. **Vse naložene knjižnice** sledijo
  tudi potrebam samih knjižnic, kot to počne `ldd`, ne da bi kar koli zagnale. Pri datoteki za Windows se išče le v
  njeni lastni mapi.
- **Simboli**, **Dinamični simboli** (ELF, Mach-O), **Uvozi** in **Izvozi** (PE): vsako ime, njegova vrsta in
  naslov, ali *nedoločeno*, kadar ga zagotavlja druga knjižnica.
- **Nizi**: zaporedja berljivega besedila v datoteki, kot jih najde `strings`, vsako pod svojim odmikom.
- **Težave**: kar ni bilo mogoče prebrati, kadar je datoteka poškodovana ali odrezana. Kar je bilo mogoče prebrati,
  je vseeno prikazano.

Velika datoteka se bere pod oknom *Branje datoteke*, ki ga `Esc` prekliče. Tako se berejo le datoteke na disku; na
drugem pogonu `F3` prikaže bajte.

Priročni meni plošče (pod *Vtičniki*) ima na izvršljivi datoteki ali knjižnici *Podatki o binarni datoteki*, ki odpre
drevo tudi takrat, ko je `F3` nastavljen na prikaz bajtov.

## Nastavitve

`Možnosti > Nastavitve > Binarne datoteke`:

| Nastavitev | Kaj naredi |
|---|---|
| *F3 odpre podatke o izvršljivi datoteki* | Ko je izklopljeno, `F3` prikaže bajte binarne datoteke kot pri vsaki datoteki; priročni meni (pod *Vtičniki*) še vedno odpre drevo |
| *Najkrajši niz* | Najmanjše število zaporednih znakov, ki šteje za niz (sprva 6) |
| *Maks. število nizov* | Največ nizov, ki jih drevo vsebuje (sprva 50000); 0 ne navede nobenega in bere hitreje |
