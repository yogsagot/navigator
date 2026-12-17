# Bitarrak

binaries osagarriak exekutagarri bat edo liburutegi bat zer den erakusten du. Horietako baten gainean `F3` teklak
zuhaitz gisa irekitzen du, `F3` teklak JSON fitxategi baten datuak erakusten dituen bezala: ireki adar bat `Enter` edo
`Right` teklarekin, bilatu `F7` teklarekin, kopiatu balio bat `Ctrl+Shift+C` teklekin. `Shift+F3` teklak fitxategiaren
byteetara aldatzen du, eta `Alt+F3` teklak hasieratik erakusten ditu byteak.

Fitxategia bere lehen byteengatik ezagutzen da, ez bere izenagatik; beraz, luzapenik gabeko programa bat ere irekitzen
da:

| Mota | Nondik dator |
|---|---|
| ELF | Linux, BSDak eta beste Unix sistema gehienak: programak, `.so` liburutegiak, `.o` objektuak, nukleoaren moduluak |
| PE | Windows eta EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS eta iOS, hainbat arkitektura dituzten fitxategi unibertsalak barne |

## Zer dago zuhaitzean

- **Fitxategia**: bidea, tamaina eta mota.
- **Goiburua**: 32 edo 64 bit, byte-ordena, prozesadorea, mota (programa, liburutegia, objektua), sarrera-puntua. ELFen
  kasuan, programaren interpretatzailea (estekatzaile dinamikoa).
- **Programaren goiburuak**, **Atalak** (ELF, PE), **Karga-komandoak** eta **Segmentuak** (Mach-O): zati bakoitza
  fitxategian eta memorian non dagoen.
- **Dinamikoa** (ELF): behar dituen liburutegiak, bere soname propioa eta bere exekuzio-bideak.
- **Behar diren liburutegiak**: kargatzen duen liburutegi bakoitza, eta ordenagailu honetan non aurkituko litzatekeen,
  edo *ez da aurkitu*. ELFen kasuan, estekatzaile dinamikoak egingo lukeena da: exekuzio-bideak, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` eta karpeta lehenetsiak, prozesadore eta tamaina bereko liburutegia bakarrik onartuta.
  **Kargatutako liburutegi guztiak** adarrak liburutegien beren beharrak ere jarraitzen ditu, `ldd` tresnak bezala,
  ezer exekutatu gabe. Windows fitxategi baten kasuan, bere karpetan bakarrik bilatzen da.
- **Ikurrak**, **Ikur dinamikoak** (ELF, Mach-O), **Inportazioak** eta **Esportazioak** (PE): izen bakoitza, bere mota
  eta bere helbidea, edo *definitu gabea* beste liburutegi batek ematen duenean.
- **Kateak**: fitxategiko testu irakurgarriaren segidak, `strings` tresnak aurkitzen dituen bezala, bakoitza bere
  desplazamenduaren azpian.
- **Arazoak**: irakurri ezin izan dena, fitxategia hondatuta edo moztuta dagoenean. Irakurri ahal izan dena erakusten
  da hala ere.

Fitxategi handi bat *Fitxategia irakurtzen* koadro baten azpian irakurtzen da, eta `Esc` teklak bertan behera uzten du.
Diskoko fitxategiak bakarrik irakurtzen dira horrela; beste unitate batean `F3` teklak byteak erakusten ditu.

Panel baten laster-menuak (eskuineko klikarekin), *Osagarriak* azpian, *Bitar-informazioa* du fitxategi exekutagarri
edo liburutegi baten gainean, eta zuhaitza irekitzen du `F3` byteak erakusteko ezarrita dagoenean ere.

## Ezarpenak

`Aukerak > Ezarpenak > Bitarrak`:

| Ezarpena | Zer egiten du |
|---|---|
| *F3-k exekutagarri baten informazioa irekitzen du* | Desaktibatuta, `F3` teklak bitar baten byteak erakusten ditu edozein fitxategirenak bezala; laster-menuak (*Osagarriak* azpian) zuhaitza irekitzen du oraindik |
| *Kate laburrena* | Kate gisa zenbatzen den jarraian dauden karaktere kopuru txikiena (hasieran 6) |
| *Zerrendatutako kate gehienez* | Zuhaitzak gordetzen dituen kate kopuru handiena (hasieran 50000); 0 balioak ez du bat ere zerrendatzen eta azkarrago irakurtzen du |
