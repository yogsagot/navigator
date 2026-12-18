# Momentuzņēmumi

Momentuzņēmumu spraudnis rāda direktorijas vai faila agrākās versijas no momentuzņēmumiem, ko jūsu failu sistēma jau
glabā:

| Veids | No kurienes tie nāk |
|---|---|
| snapper | Btrfs momentuzņēmumi, ko veido snapper (openSUSE, Fedora un citās), ar to datumiem un aprakstiem |
| Timeshift | Timeshift momentuzņēmumi Btrfs režīmā un rsync režīmā (arī citā diskā) |
| ZFS | ZFS datu kopas momentuzņēmumi |
| `.snapshot` | Momentuzņēmumi, ko NetApp vai cits failu serveris piedāvā caur NFS vai SMB |

Nekas netiek mainīts: momentuzņēmumi tiek tikai lasīti, un kaut kā atgūšana ir parasta kopēšana.

## Iepriekšējās versijas

`Disks > Spraudņi > Iepriekšējās versijas...` uzskaita momentuzņēmumus, kuros ir aktīvā paneļa direktorija, jaunākos
vispirms, ar datumu, veidu, nosaukumu un aprakstu. Pie momentuzņēmuma, kas uzņemts, pirms direktorija pastāvēja,
rakstīts *(toreiz nebija)*. Izvēlieties vienu: aktīvais panelis pāriet uz direktoriju tādu, kāda tā bija šajā
momentuzņēmumā, bet otrs panelis — uz direktoriju tādu, kāda tā ir tagad. Lai atjaunotu failu, nokopējiet to pāri ar
`F5`.

Ja panelis jau atrodas momentuzņēmumā, saraksts sākas ar *Pašreizējā versija*, kas to atgriež direktorijā tādā, kāda
tā ir tagad.

## Salīdzināt ar momentuzņēmumu

`Disks > Spraudņi > Salīdzināt ar momentuzņēmumu...` tāpat liek izvēlēties momentuzņēmumu, novieto paneļus blakus un
atver logu *Sinhronizēt*: katru failu, kas atšķiras starp momentuzņēmumu un tagadni, abos kokos visā dziļumā. Tā `F5`
nokopē izvēlēto pusi pāri, kā `Salīdzināt direktorijas`.

## Faila versijas

*Šī faila versijas* faila konteksta izvēlnē (zem *Spraudņi*) uzskaita šī faila kopiju katrā momentuzņēmumā, kurā tā
ir, jaunākās vispirms. Pēc izmēriem un datumiem redzams, kuras atšķiras. `F3` vienu apskata, `F5` to nokopē atpakaļ,
un `..` atgriežas direktorijā.

## Kad nekas netiek atrasts

- Direktorija ir failu sistēmā bez momentuzņēmumiem (ext4, XFS bez LVM momentuzņēmumiem): nav ko rādīt.
- Momentuzņēmumi pieder root. openSUSE sistēmā `/.snapshots` var lasīt tikai root, un spraudnis to pasaka, nevis
  vienkārši neko neatrod. Palaidiet Navigator kā root vai ļaujiet savam lietotājam lasīt momentuzņēmumus, lai tos
  redzētu.
- ZFS momentuzņēmumi tiek uzskaitīti pēc nosaukuma, tajos neieskatoties, tāpēc momentuzņēmums, kas uzņemts, pirms
  direktorija pastāvēja, atklājas tikai tad, kad to atverat.
