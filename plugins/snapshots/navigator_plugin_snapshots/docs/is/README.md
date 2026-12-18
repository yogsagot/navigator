# Skyndimyndir

Skyndimyndaviðbótin sýnir eldri útgáfur möppu eða skrár, úr skyndimyndunum sem skráakerfið þitt geymir nú þegar:

| Tegund | Hvaðan þær koma |
|---|---|
| snapper | Btrfs-skyndimyndir sem snapper gerir (openSUSE, Fedora og fleiri), með dagsetningum sínum og lýsingum |
| Timeshift | Skyndimyndir Timeshift, í Btrfs-ham og í rsync-ham (líka á öðrum diski) |
| ZFS | Skyndimyndir ZFS-gagnasafns |
| `.snapshot` | Skyndimyndirnar sem NetApp eða annar skráaþjónn býður um NFS eða SMB |

Engu er breytt: skyndimyndirnar eru aðeins lesnar, og að endurheimta eitthvað er venjuleg afritun.

## Fyrri útgáfur

`Diskur > Viðbætur > Fyrri útgáfur...` telur upp skyndimyndirnar sem geyma möppu virka spjaldsins, nýjustu fyrst,
eftir dagsetningu, tegund, nafni og lýsingu. Við skyndimynd sem var tekin áður en mappan varð til stendur
*(var ekki til þá)*. Veldu eina: virka spjaldið fer í möppuna eins og hún var í þeirri skyndimynd, og hitt spjaldið í
möppuna eins og hún er núna. Til að endurheimta skrá skaltu afrita hana yfir með `F5`.

Þegar spjaldið er þegar inni í skyndimynd byrjar listinn á *Núverandi útgáfa*, sem fer með það aftur í möppuna eins og
hún er núna.

## Bera saman við skyndimynd

`Diskur > Viðbætur > Bera saman við skyndimynd...` biður um skyndimynd á sama hátt, setur spjöldin hlið við hlið og
opnar *Samstilla*-gluggann: hverja skrá sem er ólík milli skyndimyndarinnar og núsins, niður bæði trén. `F5` í honum
afritar valda hliðina yfir, eins og í `Bera saman möppur`.

## Útgáfur skrár

*Útgáfur þessarar skrár*, í hægrismellivalmynd skrár (undir *Viðbætur*), telur upp afrit skrárinnar í hverri
skyndimynd sem hefur það, nýjustu fyrst. Stærðir þeirra og dagsetningar sýna hver þeirra eru ólík. `F3` skoðar eitt,
`F5` afritar það til baka, og `..` fer aftur í möppuna.

## Þegar ekkert finnst

- Mappan er á skráakerfi án skyndimynda (ext4, XFS án LVM-skyndimynda): það er ekkert að sýna.
- Skyndimyndirnar tilheyra root. Á openSUSE getur aðeins root lesið `/.snapshots`, og viðbótin segir það frekar en að
  finna ekkert. Keyrðu Navigator sem root, eða leyfðu notandanum þínum að lesa skyndimyndirnar, til að sjá þær.
- ZFS-skyndimyndir eru taldar upp eftir nafni án þess að litið sé inn í þær, svo skyndimynd sem var tekin áður en
  mappan varð til kemur ekki í ljós fyrr en þú opnar hana.
