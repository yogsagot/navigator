# Foto

Foto spraudnis paneļos rāda, ko saka attēla EXIF, pārdēvē attēlus pēc to uzņemšanas laika un pārveido daudzus attēlus
uzreiz. Tam vajag Pillow, Python attēlu apstrādes bibliotēku (`pip install Pillow`); bez tās komandas ir pelēkas un
pasaka, kāpēc.

## Paneļos

Logs *Kolonnu iestatīšana* (`Alt+K`) detalizētajam skatam piedāvā trīs kolonnas, sākumā izslēgtas:

| Kolonna | Ko tā rāda |
|---|---|
| *Uzņemts* | Kad attēls uzņemts, kā to ierakstīja kamera |
| *Kamera* | Kameras ražotāju un modeli |
| *Pikseļi* | Tā platumu un augstumu, kā tas redzams (attēls, ko kamera ierakstīja kā pagrieztu, ir parādīts pagriezts) |

`Alt+B` (kārtošana) piedāvā *pēc uzņemšanas datuma*: attēli no vecākā, tad faili, kas nepasaka, kad tie uzņemti.

Attēli tiek nolasīti tikai tad, kad redzama kāda no šīm kolonnām vai panelis ir sakārtots pēc uzņemšanas datuma, tāpēc
direktorijā, kur tās neizmantojat, spraudnis neko nemaksā. Tiek lasīti JPEG, TIFF, PNG, WebP un (ar Pillow spraudņiem
tiem) HEIC un AVIF attēli.

## Pārdēvēšana pēc uzņemšanas datuma

Atlasiet attēlus un izvēlieties `Rīki > Spraudņi > Foto (EXIF) > Pārdēvēt pēc uzņemšanas datuma...` vai to pašu
vienumu attēla konteksta izvēlnē (zem *Spraudņi*). Tas atver grupas pārdēvēšanas logu (`Alt+A`), kurā katra attēla
uzņemšanas datums ir tā laiks un vārda maska ir `[Y]-[M]-[D]_[h][m][s]`, tāpēc `IMG_4021.jpg` kļūst par
`2026-07-14_183302.jpg`. Viss, ko logs dara, ir pieejams: mainiet masku (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), skatiet katru
jauno nosaukumu, pirms kaut kas tiek pārdēvēts, un atsauciet pārdēvēšanu ar `Ctrl+Z`. Attēls, kas nepasaka, kad tas
uzņemts, izmanto sava faila laiku.

Maska, ar kuru šeit sākāt, netiek saglabāta kā loga paša maska: nākamais `Alt+A` sākas ar to, ko tur izmantojāt
pēdējo.

## Attēlu pārveidošana

Atlasiet attēlus un izvēlieties `Rīki > Spraudņi > Foto (EXIF) > Pārveidot attēlus...`:

| Izvēle | Ko tā dara |
|---|---|
| *Pagriezt stāvus* | Pagriež katru attēlu tā, kā kamera ierakstīja, ka tā tika turēta, lai tas visur būtu redzams pareizi |
| *Samazināt* | Samazina attēlu, kura garākā mala ir vairāk par norādīto pikseļu skaitu; mazāks paliek, kāds ir |
| *Noņemt metadatus* | Izlaiž EXIF (kamera, iestatījumi, uzņemšanas vieta) un krāsu profilu. Dariet to pirms attēlu kopīgošanas |
| *Saglabāt failu laikus* | Jaunie faili saglabā oriģinālu modificēšanas laikus |
| *Faila formāts* | Saglabā kā JPEG, PNG, WebP vai TIFF, vai katru tā paša formātā |
| *Kvalitāte* | JPEG un WebP: 95 gandrīz neatšķiras no oriģināla, zemāka ir mazāka |
| *Rakstīt* | Pāri oriģināliem vai kā jaunus failus, kuru nosaukumiem pievienots sufikss (`photo_edited.jpg`) |

JPEG saglabāšana no jauna katru reizi zaudē nedaudz kvalitātes, lai ko arī izvēlētos. Pārveidošana citā formātā raksta
jaunu failu (`photo.png`) un atstāj oriģinālu. Katrs attēls tiek ierakstīts vesels vai nemaz: tas, kas neizdodas, tiek
uzskaitīts beigās, un pārējie tiek izdarīti.
