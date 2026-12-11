# Bővítmények

A bővítmény olyan kód, amelyet nem a Navigator szerzői, hanem valaki más írt, és amelyet a Navigator induláskor
betölt. Egy bővítmény parancsokat, menüpontokat, ablakokat, beállításokat, paneloszlopokat, kapcsolatokat és
archívumformátumokat adhat hozzá, vagy megtagadhat egy műveletet (egy bővítmény például megakadályozhatja bizonyos
fájlok törlését). A bővítmények nem részei a DOS Navigatornak, amelyben nem voltak ilyenek.

**A bővítmény az Ön jogaival fut**: mindent olvashat és módosíthat, amit Ön is. Bővítményeket a katalógusból
telepítsen, amelynek bővítményeit valaki elolvasta, vagy olyanoktól, akikben megbízik.

A bővítményeken végzett minden változtatás a Navigator következő indításakor lép életbe. A Navigator futás közben
soha nem tölt be és nem távolít el bővítményt.

## Hová kerülnek a bővítmények a menükben

A bővítmények nem hosszabbítják meg a Navigator menüit. A játékok a `≡ > Játékok` alatt vannak, amely a *Játék*
helyére lép, amint egy játékbővítmény telepítve van, és a Navigator saját játéka az első. Amit egy bővítmény egy
másik menühöz ad, az annak a menünek a *Bővítmények* almenüjében van (`Eszközök > Bővítmények`, `Lemez >
Bővítmények`), ahogy az is, amit egy jobbklikkes menühöz ad, annak a menünek a *Bővítmények* almenüjében van.
Mindegyik csak akkor jelenik meg, ha valamelyik bővítmény tett bele valamit.

Az a funkció, amely a Navigator része volt, mielőtt [a Navigator saját bővítményeinek](#a-navigator-saját-bővítményei)
egyike lett, megtartja régi helyét: *Fájl > Projektek*, *Fájl > Kódolás > Titkosítás*, *Szerkesztés > Beállítások > Osztott előnézet*, *Szerkesztés > Nyelvi kiszolgáló*, *Lemez > Könyvtárméretek*,
valamint az *Eszközök > Kapcsolat* és az *Eszközök > Távoli héj* bejegyzései.

## A Navigator saját bővítményei

Ezeket a bővítményeket is a Navigator szerzői írják, de nem részei a Navigator csomagjainak: telepítse őket [a
katalógusból](#a-katalógus) vagy a `nav plugin install ID` paranccsal. Telepítés után a kézikönyve a súgó
tartalomjegyzékének végén, a *Bővítmények* alatt szerepel.

| Bővítmény | Mit ad hozzá |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- és FTPS-kiszolgálókat, Windows- és Samba-megosztásokat, az Amazon S3-at és a vele kompatibilis tárolókat, valamint az rclone minden távoli tárolóját |
| `containers`, `k8s` | Docker- és Podman-konténereket, Android-eszközöket adb-n keresztül, Kubernetes-podokat |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument és más fájlokat, amelyeket az `F3` oldalként jelenít meg |
| `encryption` | *Fájl > Kódolás > Titkosítás*, GnuPG-vel vagy age-dzsel |
| `dirsizes` | *Lemez > Könyvtárméretek*: mi foglalja a helyet egy könyvtár alatt |
| `preview` | *Szerkesztés > Beállítások > Osztott előnézet*: Markdown- vagy HTML-szöveg megjelenítve önmaga mellett |
| `lsp` | *Szerkesztés > Nyelvi kiszolgáló*: A szöveg megnyitása azon a nyelvi kiszolgálón, amelyet az lsp.ini megad hozzá |
| `api` | *Eszközök > Bővítmények > API-kliens*: HTTP-kérések küldése és tárolása a Bruno módján, környezetekkel és előzményekkel; Postman, OpenAPI és cURL importálása |
| `irc` | *Eszközök > Bővítmények > IRC-kliens*: IRC az mIRC módján, lap minden csatornának és privát beszélgetésnek, naplókkal és DCC-fájlátvitellel |
| `projects` | *Fájl > Projektek*: egy mappa fája a szerkesztő mellett, fájljai füleken |
| `processes`, `services` | A folyamatlistát és a rendszerfigyelőt; a rendszer szolgáltatásait |
| `git`, `vcs` | A git naplóját, commitjait és ágait; állapotbetűket a git, a Mercurial, a Subversion és a Jujutsu számára |

A többit a katalógus sorolja fel: biztonsági mentések, pillanatképek, széfek, címkék, fényképek, zene, PDF-eszközök,
zenelejátszó, cron-feladatok, webes megosztás, asszisztens és játékok.

## A Bővítmények ablak

A `Beállítások > Bővítmények` minden bővítményt felsorol, a verziójával és az állapotával együtt:

| Állapot | Mit jelent |
|---|---|
| Futnak | Betöltve, működik |
| Ki | Letiltva; a Navigator nem tölti be |
| Sikertelen | Betöltéskor vagy indításkor hibát okozott, és kimaradt. A lista alatti sorok először azt mondják el, miért; a [`Miért`](#ha-egy-bővítmény-hibát-okoz) a teljes jelentést mutatja |
| Más Navigatorhoz való | A Navigator vagy a bővítményfelülete egy másik verziójához írták, és nem töltődik be |
| Újraindításkor aktív, Újraindításkor inaktív, Újraindításkor törlődik, *verzió* újraindításkor | Egy változtatás, amely a Navigator következő indítására vár |

A lista alatti sorok a kurzor alatti bővítményről szólnak: miért hibázott vagy maradt ki, ha így történt, aztán a
leírása, kategóriája és címkéi, végül hogy honnan származik: a Navigator telepítette, pip-pel telepítették, vagy egy
könyvtár a `navigator.ini` melletti `plugins/` alatt.

| Gomb | Mit csinál |
|---|---|
| Engedélyez, Tilt | A következő indítástól be- vagy kikapcsolja a bővítményt. A `navigator.ini` fájlba kerül, a `[plugins]` alá |
| Törlés | Eltávolít egy, a Navigator által telepített bővítményt, és megkérdezi, hogy a beállításait, az adatbázisban lévő tábláit és a fájljait is eltávolítsa-e. A pip-pel telepített bővítményt pip-pel kell eltávolítani; a `plugins/` alattit a könyvtára törlésével |
| Telepítés | Bővítményt telepít egy fájlból vagy címről (lásd lent) |
| Katalógus | Megnyitja [a katalógust](#a-katalógus) |
| Beállítás | Megnyitja a bővítmény lapját a `Beállítások > Beállítások` alatt, ha a bővítmény fut, és van ilyen lapja |
| Miért | Hibát okozott vagy kimaradt bővítménynél: [hogy miért](#ha-egy-bővítmény-hibát-okoz), teljes egészében |
| Újraindítás | Újraindítja a Navigatort, megtartva az asztalon lévő ablakokat, hogy a változtatások életbe lépjenek. A mentetlen szövegekről és a háttérben folyó munkáról ugyanúgy kérdez, mint kilépéskor |
| Bezárás | Bezárja az ablakot. Amit a gombok tettek, megmarad |

## Ha egy bővítmény hibát okoz

A `Miért` egy ablakot nyit, benne az okkal, amiért a bővítmény hibát okozott, alatta pedig azzal a jelentéssel,
amelyet a Navigator az `errors.log` fájlba írt (az adatbázisa mellé), amikor a bővítmény importálás, regisztrálás
vagy indítás közben hibát okozott: a hibával és a kódsorokkal, ahonnan származik, az utolsó sor maga a hiba. A
`Másolás` a vágólapra teszi az okot és a jelentést, hogy elküldhesse annak, aki a bővítményt karbantartja. Annak a
bővítménynek, amely még azelőtt kimaradt, hogy bármely kódja lefutott volna (a `plugin.toml` fájlját nem lehetett
beolvasni, vagy másik Navigatorhoz való), nincs jelentése: csak az ok van.

Gyakori okok:

| Ok | Mi a teendő |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | A bővítménynek olyan könyvtárra van szüksége, amely nincs telepítve. Telepítse újra a katalógusból, amely telepíti, amire szüksége van, vagy telepítse a könyvtárat |
| `... is not an installed package` | Egy belépési pont olyan csomagot nevez meg, amelyet a Python nem talál: pip-pel eltávolított, de nem teljesen eltávolított bővítmény. Telepítse újra, vagy távolítsa el pip-pel |
| `... has the id` | Két bővítménynek ugyanaz az azonosítója (id); az elsőként talált töltődik be, a másik kimarad |

## A katalógus

A `Katalógus` beolvassa a bővítményindexet, azoknak a bővítményeknek a listáját, amelyeket a Navigator
karbantartói elolvastak, és akkora rácsban jeleníti meg őket, amekkorát a képernyő enged. Gépeljen a `Keresés`
mezőbe (vagy egyszerűen gépeljen a rácsban), hogy csak azok a bővítmények maradjanak, amelyek nevében, leírásában
vagy címkéiben minden begépelt szó szerepel. A `Kategória` egyfajtát hagy meg: fájlok és meghajtók, megjelenítők és
dokumentumok, fejlesztés, rendszer, multimédia, termelékenység, MI, játékok, vagy mindet. Minden sor mutatja:

| Oszlop | Mit mutat |
|---|---|
| Állapot | *Telepítve*, *Frissítés* (az Önénél újabb kiadás jelent meg), *Nem elérhető* (egyik kiadás sem illik ehhez a Navigatorhoz, Pythonhoz vagy géphez), vagy semmi: nincs telepítve |
| Bővítmény, Név | A bővítmény azonosítója és neve |
| Kategória | Milyen fajta bővítmény (elég széles képernyőn; különben a rács alatt látható) |
| Legújabb | A legújabb kiadása, amely illik ehhez a Navigatorhoz, Pythonhoz és géphez |
| Telepítve | Az Ön verziója, ha van |
| Leírás | Mit csinál (elég széles képernyőn; különben a rács alatt látható) |

A telepített bővítmények a lista kiemelőszínével, a frissítések félkövéren, az elérhetetlenek halványan
jelennek meg. Egy oszlop címére kattintva aszerint rendez, újabb kattintásra fordított sorrendben. A rács feletti sor
megszámolja a felsorolt bővítményeket, hogy hány van telepítve, és hánynak van frissítése. A rács alatt a kurzornál
lévő bővítmény leírása, kategóriája és címkéi, valamint az látható, hogy mi van telepítve belőle.

A mellette lévő gomb megmondja, mit fog tenni: a `Telepítés` a legújabb megfelelő kiadást telepíti, a `Frissítés`
erre cseréli az Ön verzióját, és `Telepítve` olvasható rajta (és nem tesz semmit), ha a legújabb van meg. Egy sorra
duplán kattintva vagy rajta Entert nyomva ugyanez történik. A katalógus nyitva marad, a sora *Telepítve* lesz, így
folytathatja a következő bővítménnyel. A felül lévő `Mindet frissíti` minden frissíthető bővítményt frissít, egymás
után, egy folyamatjelző alatt; a `Mégse` megáll, amint az éppen települő bővítmény elkészül, a hibát okozó
bővítményt pedig a végén jelzi, miközben a többi frissül tovább. A telepítettek a Navigator következő indításától
futnak: a katalógus bezárása visszavisz a Bővítmények ablakba, ahol ezt az `Újraindítás` végzi el.

Minden bővítményt és minden könyvtárat, amelyre szüksége van, letölt és ellenőriz az index által megadott
ellenőrzőösszeg alapján; az eltérő fájlt elutasítja. Az index alá van írva, és a Navigator ellenőrzi az aláírást, ha
a `gpg` telepítve van. Ha a katalógus alján lévő sor azt mondja, hogy az index nincs ellenőrizve, akkor a Navigator
nem tudta ellenőrizni, és a biztonságos kapcsolatra és az ellenőrzőösszegekre hagyatkozik.

## Telepítés fájlból

A `Telepítés` egy bővítmény wheel-jét (`.whl` fájlt), a csomagjának `.zip` fájlját vagy bármelyikük `https://`
címét kéri. Az így telepített bővítményt senki sem vizsgálta át, ezért a Navigator telepítés előtt rákérdez.

## A parancssorból

A `nav plugin` parancs ugyanezt végzi a Navigator megnyitása nélkül:

```
nav plugin list                    minden bővítmény és az állapota
nav plugin search WORDS            a katalógus bővítményei ezekkel a szavakkal (--category ID: egy fajtából)
nav plugin install NAME            bővítmény a katalógusból (NAME==VERSION egy adott kiadáshoz)
nav plugin install FILE.whl        bővítmény fájlból vagy https:// címről, rákérdezés után
nav plugin update                  a katalógusból telepítettek újabb kiadásai
nav plugin disable NAME            és enable
nav plugin remove NAME             a --purge a beállításait, tábláit és fájljait is eltávolítja
nav plugin info NAME               amit a bővítmény magáról mond, és hogy hol van
```

A `nav --no-plugins` bővítmények nélkül indítja a Navigatort, ami akkor segít, ha egy bővítmény megakadályozza a
Navigator működését.

## Hol tárolódnak a bővítmények

A Navigator az általa telepített bővítményeket a `~/.local/share/navigator/plugins/` könyvtárban tartja (a
`$XDG_DATA_HOME` alatt, ha az be van állítva), egy bővítmény saját fájljait pedig a
`~/.local/share/navigator/plugin-data/` alatt. A Navigator nem tölt be bővítményt olyan könyvtárból, amelyet más
felhasználó módosíthat. Egy bővítmény súgóoldalai ennek a súgónak a tartalomjegyzékében, a *Bővítmények* alatt
szerepelnek.
