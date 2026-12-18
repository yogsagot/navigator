# Momentuzjāmumi

Momentuzjāmumu spraudnis ruoda direktorejis voi faila agruokys versejis nu momentuzjāmumim, kurus tova failu sistema
jau globuoj:

| Veids | Nu kurīnis tī nuok |
|---|---|
| snapper | Btrfs momentuzjāmumi, kurus taisa snapper (openSUSE, Fedora i cytuos), ar jūs datumim i aprakstim |
| Timeshift | Timeshift momentuzjāmumi Btrfs režimā i rsync režimā (ari cytā diskā) |
| ZFS | ZFS datu kūpys momentuzjāmumi |
| `.snapshot` | Momentuzjāmumi, kurus NetApp voi cyts failu servers pīduovoj caur NFS voi SMB |

Nikas natiek maineits: momentuzjāmumi teik tik laseiti, i kaut kuo atgyušona ir parosta kopiešona.

## Īprīkšejuos versejis

`Disks > Spraudni > Īprīkšejuos versejis...` uzskaita momentuzjāmumus, kuros ir aktivuo paneļa direktoreja, jaunuokūs
pyrmūs, ar datumu, veidu, nūsaukumu i aprakstu. Pī momentuzjāmuma, kas uzjimts, pyrma direktoreja beja, rakstīts
*(tūlaik nabeja)*. Izavielej vīnu: aktivais paneļs puorīt iz direktoreju taidu, kaida jei beja tymā momentuzjāmumā, a
ūtrs paneļs — iz direktoreju taidu, kaida jei ir niu. Kab atjaunuotu failu, puorkopej jū iz ūtru pusi ar `F5`.

Ka paneļs jau ir momentuzjāmumā, saroksts suocās ar *Teikušuo verseja*, kas jū atgrīž direktorejā taidā, kaida jei ir
niu.

## Saleidzynuot ar momentuzjāmumu

`Disks > Spraudni > Saleidzynuot ar momentuzjāmumu...` taipat līk izavieleit momentuzjāmumu, nūlīk paneļus blokus i
attaisa sinhronizacejis lūgu: kotru failu, kas atsaškir storp momentuzjāmumu i niu, obejūs kūkūs vysā dziļumā. Juo `F5`
puorkopej izavieleitū pusi iz ūtru, kai `Saleidzynuot direktorejis`.

## Faila versejis

*Ituo faila versejis* faila konteksta izvieļnē (zam *Spraudni*) uzskaita ituo faila kopeju kotrā momentuzjāmumā, kurā
jei ir, jaunuokuos pyrmuos. Piec lelumim i datumim var redzēt, kuruos atsaškir. `F3` vīnu skota, `F5` jū puorkopej
atpakaļ, i `..` atsagrīž direktorejā.

## Kod nikas natiek atrosts

- Direktoreja ir failu sistemā bez momentuzjāmumim (ext4, XFS bez LVM momentuzjāmumim): nav kuo ruodeit.
- Momentuzjāmumi pīdar root. openSUSE sistemā `/.snapshots` var laseit viņ root, i spraudnis tū pasoka, na vīnkuorši
  nikuo naatrūn. Palaid Navigator kai root voi ļaun sovam lītuotuojam laseit momentuzjāmumus, kab jūs redzātu.
- ZFS momentuzjāmumi teik uzskaiteiti piec nūsaukuma, tymūs naīskotūtīs, tuopēc momentuzjāmums, kas uzjimts, pyrma
  direktoreja beja, atsakluoj tik tod, kod jū attaisi.
