# Nakala rudufu

Programu-jalizi ya backups hufungua hazina za [restic](https://restic.net) na [BorgBackup](https://www.borgbackup.org)
kwenye paneli. Snapshot za hazina huorodheshwa kama folda, na ndani ya kila moja kuna kile ilichohifadhi. `F3`
huonyesha faili kama ilivyokuwa wakati huo, na `F5` hunakili faili na folda kwenda kwenye paneli nyingine: unaweza
kurejesha kile tu unachohitaji bila kurejesha snapshot nzima. Hakuna kitu katika hazina kinachoweza kubadilishwa kutoka
hapa.

Programu-jalizi huendesha `restic` au `borg` yenyewe, kwa hivyo ile unayotumia lazima iwe imesakinishwa. Amri
inayokosekana hufanya kipengee chake cha menyu kiwe kijivu, nacho husema nini cha kusakinisha.

## Kufungua hazina

- `Vifaa > Kiungo > Hazina ya restic...` au `Hazina ya borg...`, au vipengee hivyo hivyo chini ya *Kiungo* katika
  orodha ya `Alt+F1`/`Alt+F2`. Andika hazina kama ungeipa zana yenyewe: folda kama `/srv/backup`, au hazina ya mbali
  kama `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` au `ssh://ann@nas/./borg`.
- Kwenye folda ya hazina katika paneli, *Programu-jalizi > Fungua kama hazina ya nakala rudufu* ya menyu ya kubofya
  kulia.

`Alt+H` (*Tenganisha*) huifunga, kama inavyofanya kwa kiungo chochote.

## Kinachoonyeshwa

| Wapi | Nini |
|---|---|
| Mzizi | restic: kila snapshot, iliyopewa jina kwa wakati ilipochukuliwa na kitambulisho chake kifupi (`2026-12-08_101500_ab12cd34`). borg: kila jalada kwa jina lake lenyewe |
| Ndani ya snapshot | Faili na folda ilizohifadhi, pamoja na ukubwa, nyakati na ruhusa zake; viungo huonyesha vilikoelekeza |

restic huorodhesha folda moja kwa wakati, kwa hivyo hata snapshot kubwa sana hufunguka haraka. borg inaweza tu
kuorodhesha jalada zima, kwa hivyo hatua ya kwanza ndani ya jalada la borg husoma majina yote ya faili zake (mara moja:
orodha huhifadhiwa). Jalada kubwa linaweza kuchukua muda.

`F3` huleta faili nzima kwanza, kwa sababu hakuna zana yoyote kati ya hizo inayoweza kusoma sehemu ya faili.

## Nenosiri

Hazina ikiwa imesimbwa, Navigator huuliza nenosiri lake (borg huliita kauli siri), na *Hifadhi kwenye keyring*
hulihifadhi kwenye keyring ya eneo-kazi. Hulifikia zana kupitia mazingira yake (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
kamwe si kwenye mstari wa amri ambao programu nyingine zingeweza kuuona.

Ikiwa mazingira yako tayari huipa zana nenosiri lake (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` na kadhalika), hakuna kinachoulizwa.

Programu-jalizi husoma hazina za restic bila kuzifunga (`--no-lock`), kwa hivyo inaweza kuvinjari wakati nakala rudufu
inaendelea kufanywa. Kwa borg, mstari wa amri wa 1.x hutumika.
