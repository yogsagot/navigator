# Arhivi

Navigator ruoda arhivu kai direktoreju: `Enter` iz zip voi tar faila īt tymā īšā, i failus tymā var skotuot i kopēt ārā
kai jebkurus cytus. Itymā lopā ir par arhivu attaiseišonu, izveiduošonu i atpakuošonu.

## Arhiva attaiseišona

![Zip fails, attaiseits panelī detalajā skotā: juo direktorejis i faili ar lelumu, saspīsto lelumu, saspīšonys pakuopi i datumu, i faila zam kursora saspīstais lelums i pakuope](shots/open-archive.svg)

`Enter` voi `Ctrl+PgDn` iz arhiva īt tymā īšā; `..` juo augšā atgrīž ārā. `Enter` pazeist arhivu piec juo vuorda: `.zip`,
`.tar.gz`, `.7z`, `.deb` i tamlīdzeigi. *Fails > Arhivs > Attaiseit arhivu* voi `Ctrl+PgDn` attaisa failu zam kursora kai
arhivu, vīnolga kaids juo vuords, kas ir vaids, kai paskateit statiskajā bibliotekā (`.a`) voi AppImage, kuru `Enter`
paleistu. Ka lopā [Failu paneli](settings.md#failu-paneli) īstatejumūs ir nūjimta īzeime *ENTER attaisa arhivu*, tū dora
viņ `Ctrl+PgDn`.

Īškā `F5` kopej failus ārā. Kur formatu var mainēt, `F8` dzēš failus, i failus var kopēt arī īškā. Detalais skots ruoda
kotra faila saspīsto lelumu i cik tys ir saspīsts.

| Formats | Kū vajag | Var mainēt |
|---|---|---|
| ZIP, TAR i TAR, saspīsts ar gzip, bzip2 voi xz | Nikuo | Jā |
| Vīns fails, saspīsts ar gzip, bzip2, xz voi lzma | Nikuo | Viņ tū vīnu failu |
| TAR voi vīns fails, saspīsts ar zstd | Programa `zstd`, pyrms Python 3.14 | Jā; vīnam failam viņ tū failu |
| 7Z | 7-Zip (`7z`, `7zz` voi `7za`) | Jā |
| RAR | `unrar`, voi 7-Zip `7z` voi `7zz` | Viņ ar RARLAB `rar` |
| Debian i RPM pakatys, CPIO, statiskuos bibliotekys (`.a`) | Nikuo | Nā |
| SquashFS attāli i AppImage | `unsquashfs` nu squashfs-tools | Nā |

Kod programys trūkst, `Enter` pasoka, kura ir jāinstalej, a failu napalaiž. Arhivs ar paroli vaicoj paroli.

## Arhiva puorbaudeišona

*Fails > Arhivs > Puorbaudeit arhivu* arhivā izlasa atlaseitūs failus i puorbauda kotru, voi vysu arhivu, ka kursors ir
iz `..` i nikas nav atzeimōts. Fails, kas puorbaudi naizīt, tiek nūsaukts. *Viņ puorbaudeit* lūgā
[Atpakuot](#failu-atpakuošona) dora tū pašu nu ārpuses.

## Arhiva izveiduošona

`Shift+F1` voi *Fails > Arhivs > Izveiduot arhivu* sapakoj atlasi jaunā arhivā.

![Arhiva izveiduošonys lūgs: arhiva vuords, juo tips, saspīšona i treis īstatejumi](shots/create-archive.svg)

- *Arhivs* ir arhiva vuords. Rinda atveras ar ūtra paneļa direktoreju; vuords bez direktorejis izveidoj arhivu
  tagadejā. Ka arhivs jau ir, jius vaicoj, voi pīvīnuot lītoj voi aizvītuot.
- *Arhiva tips* izavielej formatu. Vuorda golotne seko tipam, a golotnis īrakstīšona izavielej tipu. Tips, kam vajag
  programu, kuras jiusim nav, ir pelēks, i rinda virs pogu pasoka, kuru.
- *Saspīšona* mainoj laiku pret lelumu, nu *Nav* da *Ultra*. Leimiņi, kuru formatam nav, ir pelēki; vīnkuoršam TAR
  to nav.
- *Parole* šifrej arhivu. Tā ir pīejama ZIP i 7Z, ka ir īinstaleits 7-Zip, i RAR. Jius vaicoj tū īrakstīt ūtru reizi.

Īstatejumi:

- *Saglobuot ceļus* patur kotra faila direktorejis arhivā, a na viņ vuordu.
- *Puorvītuot failus* dzēš failus, kod tī ir arhivā.
- *Sekuot saitem* sapakoj tū, iz kū saite nūruoda, a na pošu saiti.

## Failu atpakuošona

![Failu atpakuošonys lūgs: kur atpakuot, īzeimāts Izvilkt ar ceļim, Viņ puorbaudeit i pogys OK, Atceļt, Kūks i Paleigs](shots/extract.svg)

`Shift+F2` iz arhiva voi *Fails > Arhivs > Atpakuot arhivu* atpakoj jū direktorejā, kuru nūsaucit. Arhivā *Izvilkt iz*
atpakoj atlasi.

- *Izvilkt ar ceļim* izveidoj arhiva direktorejis. Bez tuo kotrs fails īt tīši mierķa direktorejā.
- *Viņ puorbaudeit* puorbauda, voi arhivā nav klaidu, i nikuo naraksta.

*Kūks* izavielej mierķa direktoreju nu kūka.
