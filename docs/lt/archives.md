# Archyvai

Navigator rodo archyvą kaip katalogą: `Enter` ant zip ar tar failo įeina į jį, o jame esančius failus galima peržiūrėti ir iš jo nukopijuoti kaip bet kuriuos kitus. Šis puslapis yra apie archyvų atvėrimą, kūrimą ir išskleidimą.

## Archyvo atvėrimas

![Zip failas, atvertas skydelyje išsamiame rodinyje: jo katalogai ir failai su dydžiu, supakuotu dydžiu, santykiu ir data, o failui po žymekliu supakuotas dydis ir santykis](shots/open-archive.svg)

`Enter` arba `Ctrl+PgDn` ant archyvo įeina į jį; `..` jo viršuje grąžina atgal. `Enter` archyvą atpažįsta pagal vardą: `.zip`, `.tar.gz`, `.7z`, `.deb` ir panašius. *Failas > Archyvas > Atverti archyvą* arba `Ctrl+PgDn` atveria failą po žymekliu kaip archyvą nepaisydami vardo, taip galima pažvelgti į statinę biblioteką (`.a`) arba AppImage, kurį `Enter` paleistų. Kai nustatymų puslapyje [Failų skydeliai](settings.md#failų-skydeliai) nepažymėta *ENTER atveria archyvą*, tai daro tik `Ctrl+PgDn`.

Viduje `F5` išskleidžia failus. Kai formatą galima keisti, `F8` šalina failus ir failus taip pat galima kopijuoti į vidų. Išsamus rodinys rodo kiekvieno failo supakuotą dydį ir kiek jis buvo supakuotas.

| Formatas | Ko reikia | Galima keisti |
|---|---|---|
| ZIP, TAR ir TAR, supakuotas gzip, bzip2 ar xz | Nieko | Taip |
| Vienas failas, supakuotas gzip, bzip2, xz ar lzma | Nieko | Tik tą vieną failą |
| TAR arba vienas failas, supakuotas zstd | Programos `zstd`, iki Python 3.14 | Taip; vienas failas tik tas failas |
| 7Z | 7-Zip (`7z`, `7zz` arba `7za`) | Taip |
| RAR | `unrar` arba 7-Zip `7z` ar `7zz` | Tik su RARLAB `rar` |
| Debian ir RPM paketai, CPIO, statinės bibliotekos (`.a`) | Nieko | Ne |
| SquashFS atvaizdai ir AppImage | `unsquashfs` iš squashfs-tools | Ne |

Kai programos trūksta, `Enter` pasako, kurią įdiegti, užuot paleidęs failą. Archyvo su slaptažodžiu paprašoma slaptažodžio.

## Archyvo tikrinimas

*Failas > Archyvas > Tikrinti archyvą* archyvo viduje perskaito pažymėtus failus ir patikrina kiekvieną arba visą archyvą, kai žymeklis yra ant `..` ir nieko nepažymėta. Failas, neišlaikęs patikros, įvardijamas. *Tik tikrinti* lange [Išskleidimas](#failų-išskleidimas) daro tą patį iš išorės.

## Archyvo kūrimas

`Shift+F1` arba *Failas > Archyvas > Archyvo kūrimas* supakuoja pažymėtus failus į naują archyvą.

![Archyvo kūrimo langas: archyvo vardas, tipas, glaudinimas ir trys parinktys](shots/create-archive.svg)

- *Archyvuoti į* yra archyvo vardas. Eilutė atsiveria kito skydelio kataloge; vardas be katalogo sukuria archyvą dabartiniame. *Medis* leidžia pasirinkti katalogą iš medžio. Jei archyvas jau yra, jūsų paklausiama, ar prie jo pridėti, ar jį pakeisti.
- *Archyvo tipas* parenka formatą. Vardo galūnė seka tipą, o įvedus galūnę parenkamas tipas. Tipas, kuriam reikia neįdiegtos programos, pilkinamas, o eilutė virš mygtukų pasako, kokios.
- *Glaudinimas* iškeičia laiką į dydį, nuo *Nėra* iki *Ultra*. Lygiai, kurių formatas neturi, pilkinami; paprastas TAR jų neturi.
- *Slaptažodis* užšifruoja archyvą. Jis galimas ZIP ir 7Z, kai įdiegtas 7-Zip, ir RAR. Jūsų paprašoma jį įvesti antrą kartą.

Parinktys:

- *Saugoti kelius* išsaugo kiekvieno failo katalogus archyve, o ne tik vardą.
- *Perkelti failus* pašalina failus, kai jie patenka į archyvą.
- *Sekti nuorodas* supakuoja tai, į ką rodo nuoroda, o ne pačią nuorodą.

## Failų išskleidimas

![Failų išskleidimo langas: kur išskleisti, pažymėta Išskleisti su keliais, Tik tikrinti ir mygtukai OK, Atšaukti, Medis ir Pagalba](shots/extract.svg)

`Shift+F2` ant archyvo arba *Failas > Archyvas > Išskleisti archyvą* išskleidžia jį į jūsų nurodytą katalogą. Archyvo viduje *Išskleisti į* išskleidžia pažymėtus failus.

- *Išskleisti su keliais* sukuria archyvo katalogus. Be jos kiekvienas failas dedamas tiesiai į paskirties katalogą.
- *Tik tikrinti* patikrina archyvą dėl klaidų ir nieko neįrašo.

*Medis* leidžia pasirinkti paskirties katalogą iš medžio.
