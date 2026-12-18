# Birkas

Birku spraudnis ļauj piešķirt failiem un direktorijām birkas ar saviem vārdiem ("darbs", "rēķini", "jāizlasa") un vēlāk tos atkal atrast pēc birkas. Birkas ir tās pašas, ko lieto KDE Dolphin: tās glabājas kopā ar katru failu tā paplašinātajā atribūtā `user.xdg.tags`, tāpēc Navigator piešķirta birka redzama Dolphin un otrādi, un tās ceļo līdzi failam, kad to kopē vai pārvieto tāda paša veida diskā.

## Birku apskate

- Nosaukumam ar birkām panelī aiz tā ir `•`.
- Logā *Kolonnu iestatīšana* (`Alt+K`) detalizētajam skatam ir kolonna *Birkas*, sākumā izslēgta, kurā uzskaitītas katra faila birkas.
- `Alt+B` (kārtošana) piedāvā *pēc birkām*: vispirms faili ar birkām, sagrupēti pēc to birkām, beigās faili bez birkām.

## Birku piešķiršana

Atlasiet failus (vai novietojiet kursoru uz viena) un izvēlieties `Rīki > Spraudņi > Birkas > Piešķirt birkas...` vai *Birkas...* paneļa konteksta izvēlnē (zem *Spraudņi*). Logā redzamas birkas, kas visiem šiem failiem ir kopīgas, atdalītas ar komatiem. Mainiet tās un nospiediet `Enter`:

- birka, ko pievienojat, tiek pievienota katram atlasītajam failam;
- birka, ko izņemat, tiek noņemta no katra atlasītā faila;
- pārējās katra faila birkas paliek neskartas.

Notīrot rindu, kopīgās birkas tiek noņemtas. Birkā nevar būt komata.

Birkas tiek rakstītas tāpat kā faila atribūti (`Alt+E`), tāpēc spraudnis, kas sargā jūsu failus, var to atteikt, un tur, kur jums trūkst atļaujas, tiek piedāvāts *Kā root*. `Fails > Atsaukt` (`Ctrl+Z`) atjauno birkas, kādas tās bija.

## Meklēšana pēc birkas

`Rīki > Spraudņi > Birkas > Meklēt pēc birkas...` pajautā birku un uzskaita visus failus un direktorijas zem paneļa direktorijas, kam tā ir, neatkarīgi no burtu reģistra (`Red` atrod `red`). Saraksts ir meklēšanas saraksts: strādājiet ar failiem kā jebkurā panelī, un `..` aizved atpakaļ.

## Kur birkas darbojas

Tikai ar failiem šī datora diskā un tikai tur, kur failu sistēma glabā paplašinātos atribūtus. Linux ierastās failu sistēmas tos glabā (ext4, Btrfs, XFS un tmpfs jaunākos kodolos); FAT un exFAT diski ne, un daži tīkla koplietojumi arī ne. Failam tur vienkārši nav birku. Arhīviem un attālajiem paneļiem to arī nav.
