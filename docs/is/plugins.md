# Viðbætur

Viðbót er kóði sem einhver annar en höfundar Navigator skrifaði og Navigator hleður inn þegar hann ræsist. Viðbót
getur bætt við skipunum, valmyndaratriðum, gluggum, stillingum, dálkum í spjöldum, tengingum og
safnskráasniðum, eða hafnað aðgerð (viðbót getur til dæmis komið í veg fyrir að tilteknum skrám sé eytt). Viðbætur
eru ekki hluti af DOS Navigator, sem hafði engar.

**Viðbót keyrir með þínum réttindum**: hún getur lesið og breytt öllu sem þú getur. Settu upp viðbætur úr safninu,
sem einhver hefur lesið viðbæturnar í, eða frá fólki sem þú treystir.

Allar breytingar á viðbótum taka gildi næst þegar Navigator ræsist. Navigator hleður aldrei inn né út viðbót meðan
hann keyrir.

## Hvar viðbætur bæta við valmyndirnar

Viðbætur lengja ekki valmyndir Navigator. Leikur er í `≡ > Leikir`, sem kemur í stað *Leikur* um leið og leikjaviðbót
er sett upp, og leikur Navigator sjálfs er fyrstur. Það sem viðbót bætir við aðra valmynd er í undirvalmyndinni
*Viðbætur* í þeirri valmynd (`Tól > Viðbætur`, `Diskur > Viðbætur`), eins og það sem hún bætir við hægrismellsvalmynd
er í undirvalmyndinni *Viðbætur* í þeirri valmynd. Hver þeirra birtist aðeins þegar einhver viðbót hefur sett
eitthvað í hana.

Eiginleiki sem var hluti af Navigator áður en hann varð ein af [eigin viðbótum
Navigator](#eigin-viðbætur-navigator) heldur sínum gamla stað: *Skrá > Verkefni*, *Skrá > Kóðun > Dulkóðun*,
*Ritill > Valkostir > Skipt forskoðun*,
*Ritill > Tungumálaþjónn*,
*Diskur > Möppustærðir* og færslurnar í *Tól > Tenging* og *Tól > Fjarskel*.

## Eigin viðbætur Navigator

Höfundar Navigator skrifa líka þessar viðbætur, en þær eru ekki hluti af pökkum Navigator: settu eina upp úr
[safninu](#safnið) eða með `nav plugin install ID`. Þegar hún er uppsett er handbók hennar talin upp undir
*Viðbætur* aftast í efnisyfirliti hjálparinnar.

| Viðbót | Hverju hún bætir við |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- og FTPS-þjónum, Windows- og Samba-deilingum, Amazon S3 og samhæfðri gagnageymslu, og öllum fjarhýsingum sem rclone hefur |
| `containers`, `k8s` | Docker- og Podman-gámum, Android-tækjum gegnum adb, Kubernetes-pod-um |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument og fleiru, sem `F3` sýnir sem síðu |
| `encryption` | *Skrá > Kóðun > Dulkóðun*, með GnuPG eða age |
| `dirsizes` | *Diskur > Möppustærðir*: hvað tekur plássið undir möppu |
| `preview` | *Ritill > Valkostir > Skipt forskoðun*: Sýna Markdown- eða HTML-texta unninn við hlið sér |
| `lsp` | *Ritill > Tungumálaþjónn*: Opna textann á tungumálaþjóninum sem lsp.ini tilgreinir fyrir hann |
| `api` | *Tól > Viðbætur > API-biðlari*: HTTP-beiðnir sendar og geymdar eins og Bruno geymir þær, með umhverfum og ferli; innflutningur úr Postman, OpenAPI og cURL |
| `irc` | *Tól > Viðbætur > IRC-biðlari*: IRC eins og mIRC talar það, flipi fyrir hverja rás og hvert einkaspjall, með annálum og skráaflutningi um DCC |
| `projects` | *Skrá > Verkefni*: tré möppu við hlið ritilsins, skrár hennar í flipum |
| `processes`, `services` | Ferlalistanum og kerfisvaktinni; þjónustum kerfisins |
| `git`, `vcs` | Annál, innfærslum og greinum git; stöðustöfum fyrir git, Mercurial, Subversion og Jujutsu |

Safnið telur upp afganginn: afrit, skyndimyndir, hólf, merki, ljósmyndir, tónlist, PDF-tól, tónlistarspilara,
cron-verk, vefdeilingu, aðstoðarmann og leiki.

## Viðbótaglugginn

`Valkostir > Viðbætur` telur upp hverja viðbót, með útgáfu hennar og stöðu:

| Staða | Hvað hún merkir |
|---|---|
| Keyrandi | Hlaðin inn og virk |
| Af | Óvirk; Navigator hleður henni ekki inn |
| Mistókst | Hún olli villu við innhleðslu eða ræsingu og var sleppt. Línurnar undir listanum segja fyrst hvers vegna; [`Ástæða`](#þegar-viðbót-bregst) sýnir alla skýrsluna |
| Fyrir annan Navigator | Hún var skrifuð fyrir aðra útgáfu af Navigator, eða af viðbótaviðmóti hans, og er ekki hlaðin inn |
| Á eftir endurræsingu, Af eftir endurræsingu, Eytt við endurræsingu, *útgáfa* við endurræsingu | Breyting sem bíður þess að Navigator ræsist aftur |

Línurnar undir listanum eiga við viðbótina undir bendlinum: hvers vegna hún brást eða var sleppt, ef svo fór, síðan
lýsing hennar, flokkur og merki, síðan hvaðan hún kemur: sett upp af Navigator, sett upp með pip, eða mappa í
`plugins/` við hlið `navigator.ini`.

| Hnappur | Hvað hann gerir |
|---|---|
| Virkja, Óvirkja | Kveikir eða slekkur á viðbótinni frá næstu ræsingu. Það er skrifað í `navigator.ini`, undir `[plugins]` |
| Fjarlægja | Fjarlægir viðbót sem Navigator setti upp og spyr hvort einnig eigi að fjarlægja stillingar hennar, töflur hennar í gagnagrunninum og skrár hennar. Viðbót sem sett var upp með pip er fjarlægð með pip; viðbót í `plugins/` með því að eyða möppu hennar |
| Setja upp | Setur upp viðbót úr skrá eða af vistfangi (sjá hér að neðan) |
| Safn | Opnar [safnið](#safnið) |
| Stillingar | Opnar síðu viðbótarinnar í `Valkostir > Stillingar`, fyrir keyrandi viðbót sem hefur slíka |
| Ástæða | Fyrir viðbót sem brást eða var sleppt: [hvers vegna](#þegar-viðbót-bregst), í heild |
| Endurræsa | Ræsir Navigator aftur og heldur gluggunum á skjáborðinu, svo að breytingarnar taki gildi. Hann spyr um óvistaða texta og vinnu í bakgrunni eins og þegar hætt er |
| Loka | Lokar glugganum. Það sem hnapparnir gerðu helst |

## Þegar viðbót bregst

`Ástæða` opnar glugga með ástæðunni fyrir því að viðbótin brást og, undir henni, skýrsluna sem Navigator skrifaði í
`errors.log` (við hlið gagnagrunns síns) þegar viðbótin olli villu meðan hún var flutt inn, skráð eða ræst: villuna
og kóðalínurnar sem hún kom frá, en síðasta línan er villan sjálf. `Afrita` setur ástæðuna og skýrsluna á
klippiborðið, til að senda þeim sem viðheldur viðbótinni. Viðbót sem var sleppt áður en nokkur kóði hennar keyrði
(ekki var hægt að lesa `plugin.toml` hennar, eða hún er fyrir annan Navigator) hefur enga skýrslu: ástæðan er allt
sem til er.

Algengar ástæður:

| Ástæða | Hvað skal gera |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Viðbótin þarf safn (library) sem er ekki uppsett. Settu hana upp aftur úr viðbótasafninu, sem setur upp það sem hún þarf, eða settu safnið upp |
| `... is not an installed package` | Inngangspunktur nefnir pakka sem Python finnur ekki: viðbót sem var fjarlægð með pip en ekki að fullu. Settu hana upp aftur eða fjarlægðu hana með pip |
| `... has the id` | Tvær viðbætur hafa sama id; sú sem finnst fyrst er hlaðin inn og hinni er sleppt |

## Safnið

`Safn` les viðbótaskrána, listann yfir viðbætur sem umsjónarmenn Navigator hafa lesið, og sýnir þær í töflu sem er
eins stór og skjárinn leyfir. Sláðu inn í `Finna` (eða sláðu bara inn í töflunni) til að halda eftir þeim viðbótum
sem hafa hvert innslegið orð í nafni, lýsingu eða merkjum. `Flokkur` heldur eftir þeim af einni tegund: skrár og
drif, skoðarar og skjöl, hugbúnaðarþróun, kerfi, margmiðlun, framleiðni, gervigreind, leikir, eða öllum. Hver lína
sýnir:

| Dálkur | Hvað hann sýnir |
|---|---|
| Staða | *Uppsett*, *Uppfærsla* (nýrri útgáfa en þín er komin út), *Ekki tiltæk* (engin útgáfa hentar þessum Navigator, Python eða tölvu), eða ekkert: ekki uppsett |
| Viðbót, Nafn | id viðbótarinnar og nafn hennar |
| Flokkur | Hvers konar viðbót þetta er (á nógu breiðum skjá; annars er það sýnt undir töflunni) |
| Nýjasta | Nýjasta útgáfa hennar sem hentar þessum Navigator, Python og tölvu |
| Uppsett | Útgáfan sem þú hefur, ef einhver |
| Lýsing | Hvað hún gerir (á nógu breiðum skjá; annars er það sýnt undir töflunni) |

Uppsettar viðbætur eru teiknaðar í áherslulit listans, uppfærslur feitletraðar og þær sem ekki eru tiltækar daufar.
Smelltu á heiti dálks til að raða eftir honum, og aftur til að snúa röðinni við. Línan fyrir ofan töfluna telur
viðbæturnar sem eru taldar upp, hversu margar eru uppsettar og hversu margar hafa uppfærslu. Undir töflunni er
lýsing viðbótarinnar við bendilinn, flokkur hennar og merki, og hvað af henni er uppsett.

Hnappurinn við hliðina segir hvað hann mun gera: `Setja upp` setur upp nýjustu hentugu útgáfuna, `Uppfæra` setur hana
í stað þinnar útgáfu, og á honum stendur `Uppsett` (og hann gerir ekkert) þegar þú hefur þá nýjustu. Tvísmellur á
línu, eða `Enter` á henni, gerir það sama. Safnið helst opið og lína þess verður *Uppsett*, svo þú getur haldið
áfram með næstu viðbót. `Uppfæra allar`, efst, uppfærir hverja viðbót sem hefur uppfærslu, eina af annarri undir
framvindustiku; `Hætta við` stöðvar þegar viðbótin sem verið er að setja upp er búin, og viðbót sem bregst er nefnd
í lokin á meðan hinar uppfærast samt. Það sem er sett upp keyrir frá næstu ræsingu Navigator: þegar safninu er lokað
er farið aftur í viðbótagluggann, þar sem `Endurræsa` gerir það.

Hver viðbót og hvert safn sem hún þarf er sótt og athugað gegn gátsummunni sem skráin gefur; skrá sem víkur frá er
hafnað. Skráin er undirrituð og Navigator athugar undirskriftina þegar `gpg` er uppsett. Þegar línan neðst í
safninu segir að skráin sé ekki staðfest gat Navigator ekki athugað hana og treystir á öruggu tenginguna og
gátsummurnar.

## Uppsetning úr skrá

`Setja upp` biður um wheel viðbótar (`.whl`-skrá), `.zip` af pakka hennar, eða `https://`-vistfang annars hvors.
Enginn hefur yfirfarið viðbót sem sett er upp á þennan hátt, svo Navigator spyr áður en hann setur hana upp.

## Af skipanalínunni

Skipunin `nav plugin` gerir það sama án þess að opna Navigator:

```
nav plugin list                    hver viðbót og staða hennar
nav plugin search WORDS            viðbætur safnsins með þessum orðum (--category ID: af einni tegund)
nav plugin install NAME            viðbót úr safninu (NAME==VERSION fyrir eina útgáfu)
nav plugin install FILE.whl        viðbót úr skrá eða af https://-vistfangi, eftir að hafa spurt
nav plugin update                  nýrri útgáfur af því sem safnið setti upp
nav plugin disable NAME            og enable
nav plugin remove NAME             --purge fjarlægir líka stillingar hennar, töflur og skrár
nav plugin info NAME               það sem viðbótin segir um sjálfa sig, og hvar hún er
```

`nav --no-plugins` ræsir Navigator án nokkurrar viðbótar, sem hjálpar þegar viðbót kemur í veg fyrir að Navigator
virki.

## Hvar viðbætur eru geymdar

Navigator geymir viðbæturnar sem hann setur upp í `~/.local/share/navigator/plugins/` (undir `$XDG_DATA_HOME` þegar
hún er skilgreind), og eigin skrár viðbótar í `~/.local/share/navigator/plugin-data/`. Navigator hleður engri viðbót
inn úr möppu sem annar notandi getur breytt. Hjálparsíður viðbótar eru taldar upp á efnisyfirlitssíðu þessarar
hjálpar, undir *Viðbætur*.
