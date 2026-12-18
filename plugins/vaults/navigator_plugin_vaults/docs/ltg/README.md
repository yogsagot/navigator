# Seifi

Seifu spraudnis attaisa šifrātus seifus panelī: jius īvodit paroli, i paneļs ruoda īškā asūšūs failus, atšifrātus,
kab ar tim struoduotu kai ar jebkuru direktoreju. Seifa aizslēgšona jū otkon aiztaisa.

| Veids | Kas ir seifs | Vajag |
|---|---|---|
| gocryptfs | Direktoreja, kurā ir `gocryptfs.conf` | `gocryptfs` i FUSE |
| CryFS | Direktoreja, kurā ir `cryfs.config` | `cryfs` i FUSE |
| VeraCrypt | Sējuma fails, `.hc` (voi TrueCrypt `.tc`) | `veracrypt` i tīseibys montēt (tuos prosa cauri sudo) |

Veids, kura programa nav instalāta, pasoka, kū vajag instalēt.

## Attaiseišona

- `Enter` iz seifa `gocryptfs.conf` voi `cryfs.config` voi iz VeraCrypt sējuma.
- `Disks > Spraudni > Šifrātī seifi > Attaiseit seifu...`: seifs zam kursora voi seifa direktoreja, kurā ir paneļs.
- *Attaiseit seifu...* seifa konteksta izvieļnē (zam *Spraudni*).

Paroli prosa dialoga lūgā (vēļreiz, ka jei beja napareiza) i nūdūd reikam slepeni: jei nikod naruodās komandrindā, kū
varātu redzēt cyti lītuotuoji. Seifs tīk attaiseits Navigator privatā direktorejā, i paneļs puorīt tur. Attaiseitī
seifi ir uzskaiteiti `Alt+F1`/`Alt+F2` sarokstā.

## Aizslēgšona

`Disks > Spraudni > Šifrātī seifi > Aizslēgt seifu` aizslādz seifu, kurā ir paneļs (voi vaicoj, kuru, ka attaiseiti
vairuoki), a *Aizslēgt vysus* aizslādz vysus. Kotrs paneļs seifa īškā vyspyrms atsagrīž direktorejā, kurā ir seifs,
kab nikas jū naturātu attaiseitu; seifs, kas vēļ šaļti ir aizjimts, tīk raudzeits vēļreiz.

Kod Navigator beidz dorbu, juo attaiseitī seifi tīk aizslāgti. Seifs, kuru atstuojuse attaiseitu sesija, kas nabeidzās
normali, tīk sakuortuots nuokamajā startā.

## Īstatejumi

Failā `navigator.ini`, sadaļā `[plugin_vaults]`:

| Īstatejums | Kū tys dora |
|---|---|
| `enter_opens_vault` | `Enter` iz seifa konfiguracejis faila voi sējuma attaisa seifu (suokumā īslāgts); izslāgts — `Enter` jū attaisa kai jebkuru failu |
| `lock_on_exit` | Aizslēgt attaiseitūs seifus, kod Navigator beidz dorbu (suokumā īslāgts) |
