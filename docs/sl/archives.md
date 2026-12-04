# Arhivi

Navigator prikaže arhiv kot mapo: `Enter` na datoteki zip ali tar vstopi vanjo, datoteke v njej pa je mogoče
pregledovati in kopirati ven kot vse druge. Ta stran govori o odpiranju, ustvarjanju in razpakiranju arhivov.

## Odpiranje arhiva

![Datoteka zip, odprta v plošči s podrobnim prikazom: njene mape in datoteke z velikostjo, stisnjeno velikostjo, razmerjem in datumom ter stisnjena velikost in razmerje datoteke pod kazalcem](shots/open-archive.svg)

`Enter` ali `Ctrl+PgDn` na arhivu vstopi vanj; `..` na njegovem vrhu vrne ven. `Enter` prepozna arhiv po imenu:
`.zip`, `.tar.gz`, `.7z`, `.deb` in podobno. *Datoteka > Arhiv > Odpri arhiv* ali `Ctrl+PgDn` odpre datoteko pod
kazalcem kot arhiv ne glede na ime, s čimer je mogoče pogledati v statično knjižnico (`.a`) ali v AppImage, ki bi
ga `Enter` zagnal. Če je na strani [Plošči datotek](settings.md#plošči-datotek) v nastavitvah možnost *ENTER odpre arhiv*
izklopljena, to stori samo `Ctrl+PgDn`.

Znotraj `F5` kopira datoteke ven. Kjer je mogoče obliko spreminjati, `F8` briše datoteke, datoteke pa je mogoče tudi
kopirati noter. Podroben prikaz pokaže stisnjeno velikost vsake datoteke in koliko je bila stisnjena.

| Oblika | Kaj potrebuje | Je mogoče spreminjati |
|---|---|---|
| ZIP, TAR in TAR, stisnjen z gzip, bzip2 ali xz | Nič | Da |
| Posamezna datoteka, stisnjena z gzip, bzip2, xz ali lzma | Nič | Samo ta ena datoteka |
| TAR ali posamezna datoteka, stisnjena z zstd | Program `zstd`, pred Pythonom 3.14 | Da; posamezna datoteka samo ta datoteka |
| 7Z | 7-Zip (`7z`, `7zz` ali `7za`) | Da |
| RAR | `unrar` ali 7-Zipov `7z` ali `7zz` | Samo z RARLABovim `rar` |
| Paketi Debian in RPM, CPIO, statične knjižnice (`.a`) | Nič | Ne |
| Slike SquashFS in AppImage | `unsquashfs`, iz squashfs-tools | Ne |

Kadar programa ni, `Enter` pove, katerega namestiti, namesto da bi datoteko zagnal. Arhiv z geslom ga vpraša.

## Preizkus arhiva

*Datoteka > Arhiv > Preizkusi arhiv* znotraj arhiva prebere izbrane datoteke in preveri vsako, ali pa ves arhiv, kadar
je kazalec na `..` in nič ni označeno. Datoteka, ki ne prestane preverjanja, je poimenovana. *Samo preizkusi* v oknu
[Razpakiraj](#razpakiranje-datotek) stori isto od zunaj.

## Ustvarjanje arhiva

`Shift+F1` ali *Datoteka > Arhiv > Ustvari arhiv* zapakira izbor v nov arhiv.

![Pogovorno okno Ustvari arhiv: ime arhiva, njegova vrsta, stiskanje in tri možnosti](shots/create-archive.svg)

- *Arhiviraj v* je ime arhiva. Vrstica se odpre na mapi druge plošče; ime brez mape ustvari arhiv v trenutni. *Drevo*
  izbere mapo iz drevesa. Če arhiv že obstaja, vas vpraša, ali naj mu dodate ali ga zamenjate.
- *Vrsta arhiva* izbere obliko. Končnica imena sledi vrsti, vpis končnice pa izbere vrsto. Vrsta, ki potrebuje program,
  ki ga nimate nameščenega, je obarvana sivo, vrstica nad gumbi pa pove, kateri.
- *Stiskanje* zamenja čas za velikost, od *Brez* do *Ultra*. Ravni, ki jih oblika nima, so obarvane sivo; navaden TAR
  jih nima.
- *Geslo* šifrira arhiv. Na voljo je za ZIP in 7Z, kadar je nameščen 7-Zip, ter za RAR. Vpisati ga morate drugič.

Možnosti:

- *Shrani poti* ohrani mape vsake datoteke znotraj arhiva, ne samo njenega imena.
- *Premakni datoteke* izbriše datoteke, ko so v arhivu.
- *Sledi povezavam* zapakira, na kar kaže povezava, ne same povezave.

## Razpakiranje datotek

![Pogovorno okno Razpakiraj datoteke: kam razpakirati, odkljukano Razpakiraj s potmi, Samo preizkusi ter gumbi OK, Prekliči, Drevo in Pomoč](shots/extract.svg)

`Shift+F2` na arhivu ali *Datoteka > Arhiv > Razpakiraj arhiv* ga razpakira v mapo, ki jo poimenujete. Znotraj arhiva
*Razpakiraj v* razpakira izbor.

- *Razpakiraj s potmi* ustvari mape arhiva. Brez tega gre vsaka datoteka naravnost v ciljno mapo.
- *Samo preizkusi* preveri arhiv za napake in ne zapiše ničesar.

*Drevo* izbere ciljno mapo iz drevesa.
