# Tīmekļa koplietošana

Tīmekļa koplietošanas spraudnis sūta failus uz tālruni, planšeti vai citu datoru tajā pašā tīklā, bez vadiem, mākoņa
vai lietotnēm: Navigator piedāvā failus pagaidu tīmekļa lapā, un otra ierīce to atver, noskenējot QR kodu.

## Koplietošana

Atlasiet failus (un direktorijas) un izvēlieties `Rīki > Spraudņi > Tīmekļa koplietošana...` vai *Koplietot tīklā...*
konteksta izvēlnē (zem *Spraudņi*). Atveras logs, kurā ir:

- QR kods: noskenējiet to ar tālruņa kameru, lai atvērtu lapu;
- adrese, ko ievadīt cita datora pārlūkā (*Kopēt adresi* to ieliek starpliktuvē);
- cik reižu kas ir lejupielādēts, virsrakstā un blakus adresei.

Lapā ir uzskaitīts, kas tiek koplietots: katrs fails lejupielādei, katra direktorija kā tās satura zip, un, ja to ir
vairāk nekā viens, viss kā viens zip. Aizveriet logu vai nospiediet *Pārtraukt*, lai beigtu koplietošanu; tā beidzas
arī tad, kad Navigator beidz darbu. Kamēr notiek koplietošana, varat turpināt strādāt Navigator.

## Kas jāzina par drošību

- Adresē ir nejaušs kods. Ierīce bez tā — vai ar nepareizu — saņem *not found*, un nekas cits nekad netiek
  piedāvāts: tikai tas, ko atlasījāt, nekad citi datora faili. Saite koplietotā direktorijā, kas ved ārpus tās,
  tās zip netiek iekļauta.
- Koplietošana notiek tikai lokālajā tīklā un ilgst tikai, kamēr tās logs ir atvērts.
- Lapa ir vienkāršs HTTP, nevis HTTPS: jebkurš tajā pašā tīklā, kas redz adresi, varētu paņemt failus. Lietojiet to
  tīklā, kuram uzticaties (mājās, nevis kafejnīcas Wi-Fi).
- Ugunsmūris šajā datorā var nelaist iekšā citas ierīces: atļaujiet portu, kas redzams adresē, vai iestatiet
  noteiktu portu (zemāk) un atļaujiet to.

## Failu saņemšana

Ja `allow_upload` ir ieslēgts, lapā ir arī *Send files here* (sūtiet failus šeit): no tālruņa sūtītie faili nonāk
paneļa direktorijā ar saviem nosaukumiem (ar numuru, ja nosaukums aizņemts), katrs ne lielāks par ierobežojumu. Sākumā
izslēgts.

## Uzstādījumi

Failā `navigator.ini`, sadaļā `[plugin_share]`:

| Uzstādījums | Ko tas dara |
|---|---|
| `allow_upload` | Lapa pieņem tai sūtītos failus (sākumā izslēgts) |
| `max_upload_mib` | Lielākais fails, ko var nosūtīt, MiB (2048) |
| `address` | Adrese, uz kuras koplietot; tukšs — šī datora adrese lokālajā tīklā |
| `port` | Ports; 0 (sākumā) — jebkurš brīvs |

QR kodam vajag Python pakotni `segno`; bez tās logs rāda tikai adresi.
