# Laguntzailea

assistant osagarriak Claude-ri, Anthropic-en AA ereduari, eskatzen dio fitxategiak azaltzeko, zuk deskribatzen duzunerako shell komando bat idazteko eta commit mezuak idazteko. Zerbait bidaltzen du soilik zuk bere komandoetako bat aukeratzen duzunean, eta saio bateko lehen eskaeraren aurretik esaten du zer bidaltzen duen.

Anthropic API gako bat behar duzu, Claude Console-tik lortua (`console.anthropic.com`). Ezarri `Aukerak > Ezarpenak > Laguntzailea` atalean *API gakoa...* botoiarekin, edo `ANTHROPIC_API_KEY` ingurune-aldagaian. Anthropic-en komando-lerroko tresnak saioa hasita badu (`ant auth login`), hura erabiltzen da gakorik ezarri ez denean. Eskaerak gakoaren kontuari kobratzen zaizkio.

## Komandoak

| Komandoa | Non | Zer egiten du |
|---|---|---|
| *Azaldu fitxategi hau* | `Tresnak > Osagarriak > Laguntzailea`, fitxategiaren laster-menua (eskuineko klikarekin, *Osagarriak* azpian) | Kurtsorearen azpiko fitxategia bidaltzen du eta Claude-ren azalpena ikustailean irekitzen du: zer den fitxategia, nola dagoen osatuta, zer nabarmentzen den |
| *Laburtu fitxategi hau* | Leku berberetan | Fitxategiaren funtsa esaldi gutxitan eta haren puntu nagusiak |
| *Komandoa deskribapenetik...* | `Tresnak > Osagarriak > Laguntzailea` | Komandoak zer egin behar duen galdetzen du, eta Claude-k idatzitako komandoa komando-lerroan jartzen du, zer egiten duen esaten duen ohar batekin. **Ez da exekutatzen**: irakurri, aldatu behar baduzu, eta sakatu `Enter` zuk zeuk |
| *Iradoki mezua (Laguntzailea)...* | git osagarriaren Commit leihoa, `Git` menua | Prestatuta dagoena bidaltzen du (`git diff --cached`) eta Claude-k idatzitako mezua mezuaren lerroan jartzen du. Editatu commit-a egin aurretik |

*Azaldu* eta *Laburtu* komandoen erantzunak Markdown orriak dira, Navigator-en cache karpetan gordeak, eta beraz `Ikuspen-historia` aukeratik berriro ireki ditzakezu.

## Zer bidaltzen den

- *Azaldu* eta *Laburtu*: fitxategiaren izena eta haren testua. Ezarpenetako muga (hasieran 256 KiB) baino handiagoa den fitxategi baten kasuan galdetu egiten da: haren lehen zatia bidal dezakezu edo ezer ez. Fitxategi bitarrak ez dira bidaltzen.
- *Komandoa deskribapenetik*: zuk idatzitakoa, panel aktiboaren karpetaren bidea, zure shell-aren izena eta zure sistema eragilearena. Fitxategi-izenik eta fitxategi-edukirik ez.
- *Iradoki mezua*: prestatutako aldaketak, muga berbera arte.

Navigator-en saio bakoitzeko lehen eskaerak galdetu egiten du bidali aurretik, zer bidaltzen den eta eredua zein den esanez. Ez da ezer bidaltzen Navigator abiaraztean, karpeta bat zerrendatzean edo fitxategi bat ikustean.

Ereduak erantzuteari uko egiten dionean, jakinarazi egiten zaizu. Opus eta Sonnet ereduekin, eskaerak Anthropic-en zerbitzari aldeko ordezko aukera darama: eredu batek segurtasun arrazoiengatik uko egiten badio, Anthropic-ek aukeratutako beste batek erantzuten du haren ordez, eskaera berean.

## Ezarpenak

`Aukerak > Ezarpenak > Laguntzailea`:

| Ezarpena | Zer egiten du |
|---|---|
| *Eredua* | Claude Opus 5.5 (gaitasun handiena duena, hasieran), Sonnet 5.5 (azkarragoa, prezio erdian) edo Haiku 5.5 (azkarrena eta merkeena) |
| *Ahalegina* | Ereduak erantzun aurretik zenbat pentsatzen duen. Hasieran *Ertainoa*; *Altua* motelagoa eta garestiagoa da, *Baxua* azkarragoa |
| *Fitxategitik bidalitako gehienez* | Zein mugatik gora galdetzen den fitxategi bati buruz, KiB-tan |
| *Galdetu saioaren lehen eskaeraren aurretik* | Desaktibatuta: ez da ezer galdetzen, fitxategi bat handiegia ez bada |
| *API gakoa...* | Gakoa ezartzen du; mahaigaineko gako-sortan gordetzen da *Gorde gako-sortan* markatuta dagoenean, bestela `navigator.ini` fitxategian testu arrunt gisa. Gako hutsak ezabatu egiten du. Ondoko lerroak esaten du erabiltzen ari den gakoa nondik datorren |
