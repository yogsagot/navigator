# HTTP direktorijas

Spraudnis HTTP direktorijas atver panelī tīmekļa servera direktorijas sarakstu: lapas, ko Apache, nginx, lighttpd,
Caddy vai `python -m http.server` veido no direktorijas, piemēram, distributīva spoguli, būvēšanas servera
lejupielādes vai kolēģa koplietoto mapi. To faili tiek uzskaitīti tāpat kā direktorijas faili. `F3` skata vienu, `F5`
kopē failus uz otru paneli, un `Enter` ieiet direktorijā.

## Atvēršana

- `Rīki > Savienojumi > HTTP direktorija...` vai *HTTP direktorija...* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`:
  ierakstiet adresi, piemēram, `https://mirror.example.org/pub/`.
- Komandrindā, startējot: `nav https://mirror.example.org/pub/`.

`Alt+H` (Atvienot) to aizver, tāpat kā jebkuru savienojumu.

## Kas tiek rādīts

Nosaukumi nāk no lapas saitēm: katra saite uz kaut ko šajā direktorijā ir ieraksts, un tā, kas beidzas ar `/`, ir
direktorija. Saites uz citām vietām, lapas kārtošanas saites un tās vecākdirektorija tiek izlaistas. Laiks un izmērs
ir tādi, kādus rāda lapa. Daudzi serveri izmēru noapaļo (`12K`), tāpēc paneļa izmēri var būt aptuveni; skatot vai
kopējot izmanto servera precīzo izmēru.

`F3` lielu failu lasa pa daļām, ja serveris to atļauj, tāpēc liels fails atveras uzreiz. Citādi fails vispirms tiek
ielādēts viss. Neko nevar ierakstīt: kopēšana panelī, dzēšana, pārdēvēšana un direktoriju veidošana ir pelēkoti.

## Paroles

Serverim, kas prasa paroli, adresē vajag lietotājvārdu: `https://ann@files.example.org/private/`. Tad Navigator
prasa paroli, un *Saglabāt atslēgu saišķī* to saglabā darbvirsmas atslēgu saišķī. Tā tiek sūtīta tikai šim serverim
un netiek nodota tālāk uz vietu, kurp serveris pāradresē.

Visam, kam vajag paroli, dodiet priekšroku `https://` adresēm: pa `http://` parole ceļo nešifrēta.
