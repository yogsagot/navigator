# Sefu

Programu-jalizi ya sefu hufungua sefu zilizosimbwa fiche kwenye paneli: unatoa nenosiri, na paneli huonyesha faili
zilizo ndani, zikiwa zimesimbuliwa, ili ufanye kazi nazo kama folda yoyote. Kufunga sefu huifunga tena.

| Aina | Sefu ni nini | Inahitaji |
|---|---|---|
| gocryptfs | Folda iliyo na `gocryptfs.conf` | `gocryptfs` na FUSE |
| CryFS | Folda iliyo na `cryfs.config` | `cryfs` na FUSE |
| VeraCrypt | Faili ya volyumu, `.hc` (au `.tc` ya TrueCrypt) | `veracrypt`, na ruhusa ya kupachika (huiomba kupitia sudo) |

Aina ambayo programu yake haijasakinishwa husema kinachopaswa kusakinishwa.

## Kufungua

- `Enter` kwenye `gocryptfs.conf` au `cryfs.config` ya sefu, au kwenye volyumu ya VeraCrypt.
- `Diski > Programu-jalizi > Sefu zilizosimbwa fiche > Fungua sefu...`: sefu iliyo chini ya kishale, au folda ya sefu ambayo paneli iko ndani yake.
- *Fungua sefu...* katika menyu ya kubofya kulia ya sefu (chini ya *Programu-jalizi*).

Nenosiri huulizwa kwenye kisanduku (tena, ikiwa lilikuwa si sahihi) na hukabidhiwa zana kwa faragha: halionekani
kamwe kwenye mstari wa amri ambao watumiaji wengine wangeweza kuuona. Sefu hufunguliwa katika folda ya faragha ya
Navigator, na paneli huenda huko. Sefu zilizo wazi huorodheshwa kwenye kisanduku cha `Alt+F1`/`Alt+F2`.

## Kufunga

`Diski > Programu-jalizi > Sefu zilizosimbwa fiche > Funga sefu` hufunga sefu ambayo paneli iko ndani yake (au huuliza ipi, zikiwa kadhaa zimefunguliwa), na
*Funga zote* hufunga kila moja. Kila paneli iliyo ndani yake kwanza hurudi kwenye folda ambamo sefu iko, ili kisiwepo
kitu kinachoishikilia wazi; sefu ambayo bado iko na shughuli kwa muda mfupi hujaribiwa tena.

Navigator inapofungwa, sefu ilizozifungua hufungwa. Sefu iliyoachwa wazi na kipindi ambacho hakikuisha kawaida
hupangwa upya wakati wa kuanza tena.

## Mipangilio

Katika `navigator.ini`, chini ya `[plugin_vaults]`:

| Mpangilio | Kinachofanya |
|---|---|
| `enter_opens_vault` | `Enter` kwenye faili ya usanidi au volyumu ya sefu hufungua sefu (imewashwa mwanzoni); ikizimwa, `Enter` huifungua kama faili yoyote |
| `lock_on_exit` | Funga sefu zilizo wazi Navigator inapofungwa (imewashwa mwanzoni) |
