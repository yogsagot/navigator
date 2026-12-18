# Teiklavītys kūplītuošona

Teiklavītys kūplītuošonys spraudnis syuta failus iz telefona, planšetis voi cyta datora tymā pošā teiklā, bez vadu,
mōkuoņa voi aplikaceju: Navigator pīduovoj failus pagaidu teiklavītys lopā, a ūtra īreice jū attaisa, nūskanejūt QR
kodu.

## Kūplītuošona

Atlaseit failus (i direktorejis) i izalaseit `Reiki > Spraudni > Teiklavītys kūplītuošona...` voi *Kūplītuot teiklā...*
konteksta izvieļnē (zam *Spraudni*). Attaiseisīs lūgs, kurā ir:

- QR kods: nūskanej jū ar telefona kameru, kab attaiseitu lopu;
- adress, kū īvadeit cyta datora puorlyukā (*Kopēt adresi* jū līk storpliktuvē);
- cik reižu kas ir lejupīluodāts, viersrokstā i blakam adresei.

Lopā ir uzskaiteits, kas teik kūplītuots: kotrs fails lejupīluodei, kotra direktoreja kai juos satura zip, i, ka jūs ir
vairuok kai vīns, vyss kai vīns zip. Aiztaisi lūgu voi nūspīd *Puortraukt*, kab beigtu kūplītuošonu; tei beidzās ari
tod, kod Navigator beidz dorbu. Kamār kūplītuoj, var turpynuot struoduot Navigator.

## Kas juzzyna par drūšeibu

- Adresē ir navīnaids kods. Īreice bez juo — voi ar napareizu — daboun *not found*, i nikas cyts nikod natiek
  pīduovuots: tik tys, kū esi atlaseijs, nikod cyti datora faili. Saite kūplītuotā direktorejā, kura vad uz uorpusi
  nu jūs, jūs zip natiek īlykta.
- Kūplītuošona ir tik lokalajā teiklā i ilgst tik, cikom juos lūgs ir attaiseits.
- Lopa ir vīnkuoršs HTTP, na HTTPS: kurs kurais tymā pošā teiklā, kurs redz adresi, varātu pajimt failus. Lītoj jū
  teiklā, kuram uztici (sātā, na kafejneicys Wi-Fi).
- Ugunsmyurs itymā datorā var naīlaist cytys īreicis: atļaun portu, kurs redzams adresē, voi īstotej nūteiktu portu
  (zamuok) i atļaun tū.

## Failu sajimšona

Ka `allow_upload` ir īslāgts, lopā ir ari *Send files here* (syuti failus ite): nu telefona syuteitī faili nūkliust
paneļa direktorejā ar sovim nūsaukumim (ar numeru, ka nūsaukums aizjimts), kotrs na leluoks par robežu. Suokumā
izslāgts.

## Īstatejumi

Failā `navigator.ini`, sadaļā `[plugin_share]`:

| Īstatejums | Kū tys dora |
|---|---|
| `allow_upload` | Lopa pījam failus, kurī uz jū syuteiti (suokumā izslāgts) |
| `max_upload_mib` | Leluokais fails, kū var nūsyuteit, MiB (2048) |
| `address` | Adress, iz kuruo kūplītuot; tukšs — itī datora adress lokalajā teiklā |
| `port` | Ports; 0 (suokumā) — kurs kurais breivs |

QR kodam vajag Python pakūtis `segno`; bez juos lūgs ruoda tik adresi.
