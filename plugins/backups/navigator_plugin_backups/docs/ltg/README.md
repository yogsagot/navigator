# Rezervis kopejis

Rezervis kopeju spraudnis attaisa panelī [restic](https://restic.net) i [BorgBackup](https://www.borgbackup.org)
repozitorejus. Repozitoreja momentuzjāmumi ir redzami kai direktorejis, i kotrā nu jūs ir tys, kū momentuzjāmums
saglobuoja. `F3` parōda failu taidu, kaids tys beja tūreiz, i `F5` kopej failus i direktorejis iz ūtru paneli: jius
varit atjaunuot tīši tū, kas vajadzeigs, naatjaunojūt vysa momentuzjāmuma. Repozitorejā itymā nikuo navar maineit.

Spraudnis pats palaiž `restic` voi `borg`, tod tam, kū jius lītojit, ir juobyun instalātam. Jo komandys nav, juos
izvieļnis īraksts ir pelēks i pasaka, kū vajag instalēt.

## Repozitoreja attaiseišona

- `Reiki > Savīnuojumi > restic repozitorejs...` voi `borg repozitorejs...`, voi tī poši īraksti daļā *Savīnuojumi*
  lūgā `Alt+F1`/`Alt+F2`. Īrokstit repozitoreju tai, kai jū nūruoditu reikam: direktoreju, pīvadumam, `/srv/backup`,
  voi attuolu repozitoreju, pīvadumam, `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` voi
  `ssh://ann@nas/./borg`.
- Iz repozitoreja direktorejis panelī lobuos pūgys izvieļnē *Spraudni > Attaiseit kai rezervis kopeju repozitoreju*.

`Alt+H` (Atvīnuot) jū aiztaisa, taipat kai jebkuru savīnuojumu.

## Kas teik ruodeits

| Kur | Kas |
|---|---|
| Saknē | restic: kotrs momentuzjāmums, nūsaukts piec tuo uzjimšonys laika i eisuo id (`2026-12-08_101500_ab12cd34`). borg: kotrs arhivs ar sovu nūsaukumu |
| Momentuzjāmumā | Juo saglobuotī faili i direktorejis ar izmārim, laikim i atļaujom; saitis ruoda, iz kurīni tuos nūruodeja |

restic saroksta vīnu direktoreju reizē, tod pat milzeigs momentuzjāmums attaisuos ātri. borg arhivu var nūlaseit tik
vysu reizē, tod pyrmais sūļs borg arhivā nūlosa vysus juo failu nūsaukumus (vīnreiz: sarokstu paturej). Lels arhivs
var prasēt kaidu laiku.

`F3` pyrma atnas vysu failu, deļtuo ka nivīns nu reiku navar nūlaseit faila daļu.

## Paroles

Jo repozitorejs ir šifrāts, Navigator vaicoj juo paroli (borg jū sauc par paroļu frazi), i *Saglobuot atslāgu saiškī*
jū paturej dorbavērsmys atslāgu saiškī. Reikam jei teik nūdūta caur vidi (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
nikod na komandrindā, kū varātu redzēt cytys programmys.

Jo jiusu vide jau dūd reikam paroli (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` i taidi),
nikas nateik vaicuots.

Spraudnis lasa restic repozitorejus, jūs nableķejūt (`--no-lock`), tod tys var puorlyukuot, kamer nūteik rezervis
kopiešona. borg gadīņā teik lītuota 1.x komandrinda.
