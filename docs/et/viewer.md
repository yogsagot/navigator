# Vaatur

`F3` näitab kursori all olevat faili seda muutmata. See avaneb kohe, olgu fail kui tahes suur.

![Vaatur Pythoni failil: tekst on värvitud ja koht failis on näha alumisel raamil](shots/viewer.svg)

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Kerib |
| `F2` | Murrab pikad read või lõpetab murdmise |
| `F4` | Vahetab teksti, hex- ja dumpvaate vahel |
| `F5` | Läheb aadressile |
| `F6` | Muudab märgifiltrit |
| `F7` | Otsib; `Shift+F7` otsib uuesti, `Ctrl+F7` tagurpidi |
| `Shift+F3` | Näitab Markdowni, HTML-i või muud sellist faili renderdatuna või lähtetekstina |
| `Shift+F4` | Muudab faili |
| `Shift+F5` | Salvestab faili teise nime all |
| `Shift+F6` | Valib kodeeringu, milles teksti loetakse |
| `Ctrl+T` | Jälgib kasvava faili lõppu |
| `Ctrl+G` | Näitab ainult ridu, mis vastavad tekstile |
| `Alt+PgDn` | Loetleb varem vaadatud failid |
| `Esc`, `F3` | Sulgeb vaaturi |

![Sama fail hex-režiimis: nihe, baidid ja märgid, mida need kujutavad](shots/viewer-hex.svg)

Samad käsud on menüüs *Vaata*, mis on menüüribal, kui vaatur on avatud.

Hex-režiimis saab baite muuta: tippige nende peale hex-numbreid või vajutage `Tab` ja tippige märke. `Shift+F2`
kirjutab muudatused faili.

## Faili avamine

| Klahv või menüükäsk | Mida see teeb |
|---|---|
| `F3`, *Fail > Vaata > Nagu on* | Näitab kursori all olevat faili nii, nagu selle liiki on kõige parem näidata (vt allpool) |
| `Alt+F3`, *Fail > Vaata > Alternatiivne vaade* | Näitab seda Navigatori vaaturis, mitte kunagi tabelina, arhiivina ega `viewers.ini` programmiga |
| *Fail > Vaata > Tekstina*, *Hex-ina* | Avab vaaturi tekst- või hex-režiimis |
| *Fail > Vaata > Andmebaasina* | Avab dBase'i või SQLite'i faili [tabelina](#tabelid), olenemata selle nimest |
| *Fail > Vaata > Tabelarvutusena* | Avab CSV- või TSV-faili tabelina |
| *Fail > Vaata > Ava* | Näitab teie valitud faili [failivalikuaknast](dialogs.md#faili-valimine), failihaldurit pole vaja |
| `Alt+PgDn` | Näitab faili varem vaadatud failide loendist |

`F3` avab dBase'i, SQLite'i või CSV-faili tabelina ja läheb arhiivi sisse, nagu `Enter`. Muul juhul, kui
`viewers.ini` nimetab failile programmi, näitab seda see programm ([failiseosed](user-menu.md#failiseosed));
vastasel juhul Navigatori vaatur. Kui seadete lehel [Süsteem](settings.md#süsteem) on märkeruut *Sisemine vaatur*
tühjendatud, käivitab `F3` `viewers.ini` programmi, muidu `$PAGER`-i.

`F3` kataloogil loeb kokku kõige selles oleva suuruse.

## Mida see eriliselt näitab

Mõnda faili näidatakse muul kujul kui nende tekst. `Shift+F3` või *Vaata > Märgistuse vaade* vahetab selle ja
faili enda teksti vahel; alumisel raamil olev märk, näiteks `{Markdown}`, on läbi kriipsutatud, kui näete
teksti, ja sellele klõpsamine vahetab samuti.

![Markdowni fail lehena: allajoonitud pealkiri, lõik, täppidega loend ja tabel ning alumisel raamil {Markdown}](shots/markup-view.svg)

- **Markdown ja HTML** kuvatakse lehena: pealkirjad, loendid, tabelid, tsitaadid ja koodiplokid
  on paigutatud ning lõigud murtud akna laiusele. Teie terminal võib lehel oleva lingi avada. Otsing `F7`-ga
  otsib faili enda teksti ja näitab kohta lehel.
- [Lisamooduliga](plugins.md) *documents* kuvatakse lehena ka **reStructuredTexti-, EPUB-, Wordi- ja OpenDocumenti-failid** ning
  **PDF** tekstina, lehekülgede kaupa: selles olevad pildid jäetakse välja ja `F7` ei leia PDF-i teksti, sest see on
  failis pakitud.
- **ANSI-kunst** (`.ans`) joonistatakse selle enda värvides, nagu DOS-i ekraan või BBS selle joonistas: koodilehe 437
  plokid ja jooned, kuusteist VGA värvi ja kursori liikumised. `Shift+F3` näitab selle asemel juhtkoode.
- **Pilt** joonistatakse pildina terminalis, mis seda suudab, kitty graafikaprotokolli või sixeli kaudu. Enamik
  pildiliike vajab Pythoni paketti Pillow (`pip install navigator-fm[images]`); ilma selleta joonistatakse ainult
  PNG kitty'l. Mujal näidatakse pildi baite. `--graphics` [käsureal](command-line.md#värvid-ja-märgid)
  ütleb, mida terminal suudab, kui selle küsimine läheb valesti.
- **JSON, YAML, TOML, XML ja atribuudiloendid** avanevad tekstina ning `Shift+F3` näitab neid
  [andmepuuna](#andmepuu).
- **dBase'i, SQLite'i ja CSV-failid** avanevad kirjete [tabelina](#tabelid) omaenda aknas.

Üle 4 MB faili või üle 64 MB pilti näidatakse tekstina. Seadete [Vaatetüübid](settings.md#vaatetüübid)
ütlevad, milliseid liike näidatakse eriliselt ja milliste failimaskide järgi.

## Kiirvaade

`Ctrl+Q` näitab kursori all olevat faili teise paneeli kohal ja järgib kursorit selle liikumisel. `Tab` viib
klaviatuuri vaatesse, kus vaaturi klahvid töötavad.

![Kiirvaade parema paneeli kohal: vasaku paneeli kursori all oleva faili LICENSE tekst](shots/quick-view.svg)

## Otsimine

`F7` otsib failist. `Shift+F7` otsib uuesti ja `Ctrl+F7` tagurpidi.

![Vaaturi otsinguaken: tekst, sama tekst hex-baitidena, valikud ja suund](shots/viewer-find.svg)

- *Otsi* on otsitav tekst. *Hex* on sama otsing, kirjutatud baitidena hex-numbritega; tippige sellesse
  reale, mis otsitavale paremini sobib.
- *Tõstutundlik* eristab suuri ja väikseid tähti.
- *Terved sõnad* jätab vahele teksti, mis on pikema sõna osa.
- *Suund*: *Edasi* faili lõpu poole või *Tagasi* selle alguse poole.

Suure faili otsimisel näidatakse selle edenemist ja *Peata*, `Esc` või `Enter` lõpetab selle.

## Aadressile minek

`F5` hex-režiimis küsib *Aadressi*, asukohta failis hex-kujul, ja näitab faili sealt alates.

## Ridade filtreerimine

`Ctrl+G` või *Vaata > Ridade filtreerimine* näitab ainult ridu, mis sisaldavad teksti.

![Ridade filtreerimise aken: tekst error ning valikud Regulaaravaldis, Tõstutundlik ja Pööra ümber](shots/filter-lines.svg)

- *Regulaaravaldis* võtab teksti regulaaravaldisena.
- *Tõstutundlik* eristab suuri ja väikseid tähti.
- *Pööra ümber (mittevastavad read)* näitab ridu, mis seda ei sisalda.

## Andmepuu

`Shift+F3` JSON-, YAML-, TOML-, XML- või atribuudiloendi failil näitab selle andmeid puuna ja uus `Shift+F3`
läheb tagasi tekstile. Alumine rida on kursori all oleva sõlme tee.

![JSON-faili andmepuu: selle võtmed ja väärtused, harud panels ja servers on avatud ning all on .panels, kursori all oleva sõlme tee](shots/data-tree.svg)

| Klahv | Mida see teeb |
|---|---|
| `F7` | Otsib võtmeid ja väärtusi; `Shift+F7` otsib uuesti |
| `Ctrl+S` | Leiab võtme selle tippimise ajal |
| `Ctrl+Ins` | Kopeerib sõlme tee lõikelauale |
| `Ctrl+Shift+C` | Kopeerib sõlme väärtuse lõikelauale |
| `Shift+F4` | Muudab faili |
| `Esc` | Sulgeb akna |

Menüüs *Andmed* on samad käsud ja *Laienda kõik*.

## Tabelist otsimine

`F7` tabelis otsib kirjetest teksti. `Shift+F7` kordab otsingut.

- *Otsitav tekst* on otsitav tekst.
- *Tõstutundlik* eristab suuri ja väikseid tähti.
- *Ulatus*: *Kursori väljal* otsib ainult veerust, kus kursor on, *Kõigil väljadel* igast veerust.
- *Suund*: *Edasi* kursorist viimase kirje poole, *Tagasi* esimese kirje poole või *Kogu ulatus* esimesest
  kirjest alates.

## Tabelid

dBase'i, SQLite'i või CSV-fail avaneb kirjete tabelina.

![CSV-fail tabelina: päisrida viie veeruga ja kaheksa kirjet, alumisel raamil 1/8](shots/table-view.svg)

- `F2` näitab tabeli struktuuri: selle välju ja nende tüüpe.
- `F3` memoväljal näitab memo teksti aknas, kus vaaturi klahvid töötavad.
- `F6` SQLite'i failil küsib päringut. Käivitatakse ainult lugev päring; faili ei muudeta kunagi.
- `Shift+F6` CSV- või TSV-failil määrab, kuidas see lahtriteks jaotatakse: *Eraldaja* (*Koma*, *Semikoolon*, *Tab*,
  *Püstkriips* või *Muu* kõrvale tipitud märgiga), kas *Esimene rida on päis*, ning *Kodeering*.
