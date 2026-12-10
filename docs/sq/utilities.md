# Mjetet

## Redaktimi i mjedisit

*Mjetet > Redakto mjedisin* shfaq variablat e mjedisit që u jepen programeve të nisura nga Navigator-i, dhe
ju lejon t'i ndryshoni.

![Redaktuesi i variablave të mjedisit: variablat në një listë dhe vlera e atij nën kursor](shots/environment.svg)

- *Variablat* liston emrat. Vlera e atij nën kursor është te rreshti *Vlera*, ku mund ta redaktoni.
- *Riemërto* i jep variablës një emër tjetër.
- *Shtim* shton një variabël të re.
- *Fshi* heq variablën nën kursor.
- *OK* i ruan ndryshimet; *Anulo* i hedh të gjitha.

Ndryshimet u arrijnë programeve që nis Navigator-i që nga ai çast: shikuesit dhe redaktuesit të jashtëm, komandave të
menysë së përdoruesit, dhe guaskës në konsolë. Ato zgjasin derisa të largoheni nga Navigator-i.

## Informacioni i sistemit

*Mjetet > Informacion i sistemit* shfaq çfarë është makina: *Pllaka amë* dhe procesori, *Disqet*,
*Kujtesa*, dhe nën *Të tjera* sistemi, kerneli i tij, emri i hostit dhe sa kohë ka që punon.

![Kutia Informacion i sistemit: pllaka amë, disqet, kujtesa dhe sistemi](shots/system-information.svg)

## Kalendari

*Mjetet > Kalendari* shfaq një muaj, me ditën e sotme të shënuar. Nën javët, dita nën kursor shkruhet e plotë
në formatin e datës të cilësimeve [Vendi](settings.md#vendi).

![Dritarja Kalendari që shfaq janarin 2026](shots/calendar.svg)

| Tasti | Çfarë bën |
|---|---|
| Shigjetat | Lëvizin nga dita në ditë |
| `PgUp`, `PgDn` | Muaji i mëparshëm dhe i tjetri |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Viti i mëparshëm dhe i tjetri |
| `M`, `Y` | Zgjedh një muaj, ose një vit, nga një listë |
| `T` | Shkon te sot; edhe butoni *Shko te data e sotme* |
| `C` | Ndërron mes kalendarit tjetër dhe atij Gregorian |
| `Esc` | Mbyll kalendarin |

Menyja *Kalendari* ka të njëjtat komanda dhe dy të tjera. *Lloji i kalendarit* e shfaq muajin në një kalendar tjetër,
si ai hebraik, islamik ose persian. *Pamja e kalendarit* thotë çfarë shfaqet prej tij pranë muajit Gregorian:
vetëm muaji i tij, dita e shkruar e plotë në të nën muajin Gregorian, muaji i tij me ditën Gregoriane
të shkruar nën të, ose të dy muajt krah për krah.

## Tabela e simboleve

`Ctrl+B`, ose *Mjetet > Tabela e simboleve*, gjen një shenjë dhe e shkruan aty ku është kursori.

![Kutia Tabela e simboleve: blloqet në të majtë, shenjat e Basic Latin, dhe emri e kodet e shenjës së zgjedhur](shots/character-table.svg)

- *Kërko* gjen shenja sipas emrit, si `arrow` ose `euro`.
- Lista në të majtë zgjedh një grup shenjash, dhe rreshti nën të ngushton grupet sipas emrit.
- Rrjeta në të djathtë shfaq grupin. Shenja nën kursor përshkruhet poshtë.
- *Fut* e shkruan shenjën, dhe *Kopjo* e vendos në kujtesë.

Në një terminal të caktuar në shenja të thjeshta ASCII, tabela është *Tabela ASCII* e DOS Navigator-it: 256 shenja,
me kodin e atij nën kursor në decimal dhe hex.

## SmartPad

`Alt+Q`, ose *SmartPad* në menynë `≡`, hap një bllok shënimesh që ruhet nga një seancë te tjetra. Çdo herë që
hapet, shton në fund një rresht me datën dhe orën dhe e vendos kursorin nën të, kështu që blloku lexohet si ditar.
Është një dritare [redaktuesi](editor.md), dhe ruhet vetë kur e mbyllni.

## Menyja e sistemit

Menyja `≡`, në skajin e majtë të shiritit të menysë, ka çfarë i përket Navigator-it në tërësi.

| Zëri | Çfarë bën |
|---|---|
| *Rreth* | Shfaq versionin, licencën dhe autorin |
| *Paleta e komandave* | Gjen çdo [komandë](windows.md#paleta-e-komandave) me disa shkronja të saj |
| *Rivizato ekranin* | E vizaton gjithë ekranin përsëri, mbi atë që ka lënë një program tjetër |
| *Pushimi i ekranit* | Nis tani ruajtësin e ekranit |
| *Kapje ekrani*, `Shift+Alt+Ins` | Kopjon një drejtkëndësh të ekranit në kujtesë |
| *Ekrani i përdoruesit*, `Alt+F5` | Shfaq [konsolën](console.md#konsola) derisa të shtypet një tast |
| *Dritarja e daljes*, `Ctrl+O` | I heq dritaret për të shkruar në konsolë, dhe i kthen |
| *SmartPad*, `Alt+Q` | Hap [bllokun e shënimeve](#smartpad) |
| *Koshi po/jo* | Shfaq ose fsheh koshin ku hidhen skedarët për t'u fshirë |
| *Loja*, `Alt+F9` | Hap [lojën](game.md) |

`Alt+X` del nga Navigator-i. Pyet më parë; *Mos pyet më* në pyetje, ose *Konfirmo daljen* në faqen
[Konfirmimet](settings.md#konfirmimet), e çaktivizon pyetjen.
